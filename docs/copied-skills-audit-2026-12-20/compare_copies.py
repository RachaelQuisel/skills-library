#!/usr/bin/env python3
"""Sort the copied skills on the Plug-ins & Skills page into "mine" and "recommended".

A copied skill counts as "mine" only when the copy has an edit beyond the batch
block. The batch block is what the commit "Unify skill sources, plain-English
guides, and release versions" (November 2, 2026) added to each skill: three
sections right after the first heading, a version line and tags lines in the
frontmatter, and the README.md and TECHNICAL-GUIDE.md guide files.

For each credit this script:

1. Reads the copy and removes the batch block, the version line, and the tags lines.
2. Compares the rest with each past version of each SKILL.md in the maker's repo.
3. Compares the other files in the folder with the maker's files at the matching commit.
4. For a credit that points to a fork, lists the commits that exist only in
   the fork and the files those commits changed in the skill folder.

The script decides the clear cases alone: a copy that equals a maker version is
"recommended". Each other case needs a person to read the saved diff. That
answer is kept in decisions.json next to this file. A rerun stops with an error
when the evidence behind a recorded answer has changed.

Usage:
  python3 compare_copies.py --credits path/to/plug-ins-skills/index.html --work ~/copied-skills-work

Output: results.json and the two generated parts of README.md in this folder,
and one diff per differing copy in the "diffs" folder inside --work.

Uses only Python's standard library and git. Clones are read from the --work
folder, and a missing clone is made there. Add --refresh to fetch new commits
into the clones from an earlier run. Nothing else is written outside --work
and the folder this script is in. Use a --work folder that only you can write
to, because git reads the settings of each clone there.
"""
import argparse
import difflib
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BATCH_SUBJECT = 'Unify skill sources, plain-English guides, and release versions'
BATCH_HEADINGS = ('## Purpose in plain English', '## How to explain the result', '## Following the process')
GUIDE_FILES = {'README.md', 'TECHNICAL-GUIDE.md'}
BATCH_FILES = GUIDE_FILES | {'SKILL.md', 'SKILL.md.tmpl'}
# The copy keeps a maker README under this name when the maker folder had one.
KEPT_MAKER_README = 'UPSTREAM-README.md'
IGNORED_FRONTMATTER = {'version', 'tags'}
LIBRARY = 'RachaelQuisel/skills-library'
# Forks: the credit points at the fork, and the maker repo is the fork's parent.
FORKS = {'RachaelQuisel/gstack': 'garrytan/gstack', 'RachaelQuisel/OpenBrain': 'NateBJones-Projects/OB1'}
# Repos that are too large to clone whole. Only the listed paths are downloaded.
LARGE = {
    'affaan-m/ECC': [':(glob)**/continuous-learning*/**'],
    'teng-lin/notebooklm-py': ['SKILL.md', ':(glob)**/SKILL.md'],
    'cursor/plugins': [':(glob)**/thermo*/**'],
}
VERDICTS = ('mine', 'recommended', "recommended (needs Rachael's call)")
ENV = dict(os.environ, GIT_LFS_SKIP_SMUDGE='1', GIT_TERMINAL_PROMPT='0')
LOCAL_ONLY = dict(ENV, GIT_NO_LAZY_FETCH='1')
NETWORK_TIMEOUT = 900  # seconds for one clone or one download


def git(repo, *args, env=LOCAL_ONLY, data=None, check=True, text=True, timeout=None):
    """Run one git command in a clone. The arguments go to git as a list, so no shell reads them."""
    try:
        done = subprocess.run(['git', '-C', str(repo), *args], capture_output=True, input=data, env=env, text=text,
                              timeout=timeout)
    except subprocess.TimeoutExpired:
        raise SystemExit(f'Stopped after {timeout} seconds without an answer: git {" ".join(args[:4])} in {repo}')
    if check and done.returncode:
        raise SystemExit(f'git {" ".join(args[:4])} failed in {repo}: {done.stderr.strip()[:400]}')
    return done.stdout


# ---------- text handling ----------

def split_frontmatter(text):
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    found = re.match(r'^---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)(.*)$', text, re.S)
    return (found.group(1), found.group(2)) if found else (None, text)


def frontmatter_fields(frontmatter):
    """Top-level keys with their raw value text. Enough to compare two files; not a YAML parser."""
    fields, key = {}, None
    for line in (frontmatter or '').split('\n'):
        start = re.match(r'^([A-Za-z_][\w.-]*):(.*)$', line)
        if start:
            key = start.group(1)
            fields[key] = [start.group(2)]
        elif key is not None:
            fields[key].append(line)
    return {k: '\n'.join(v) for k, v in fields.items()}


def scalar(raw):
    """A frontmatter value as plain text: quotes and block-scalar marks removed, whitespace folded."""
    value = raw.strip()
    value = re.sub(r'^[|>][+-]?\d*[ \t]*\n?', '', value)
    value = re.sub(r'\s+', ' ', value).strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in '"\'':
        quote = value[0]
        value = value[1:-1]
        value = value.replace('\\"', '"').replace('\\\\', '\\') if quote == '"' else value.replace("''", "'")
    return value


def strip_batch(body):
    """Remove the three batch sections. Returns the body, whether the block was there, and the added title.

    Where the maker's file had no first heading, the batch commit wrote one from its own purpose sentence
    ("This skill helps you create a poster." became "# Create a poster"). That title is part of the batch.
    """
    pattern = re.compile(
        r'^' + re.escape(BATCH_HEADINGS[0]) + r'[ \t]*\n(.*?)^' + re.escape(BATCH_HEADINGS[1]) + r'[ \t]*\n.*?^'
        + re.escape(BATCH_HEADINGS[2]) + r'[ \t]*\n\s*[^\n]*\n?', re.S | re.M)
    found = pattern.search(body)
    if not found:
        return body, False, None
    before, after = body[:found.start()], body[found.end():]
    title = None
    purpose = re.match(r'This skill helps you (.*?)\.?$', found.group(1).strip())
    heading = re.search(r'(^|\n)# ([^\n]*)\n\s*$', before)
    if purpose and heading and purpose.group(1):
        expected = purpose.group(1)[0].upper() + purpose.group(1)[1:]
        if heading.group(2).strip() == expected:
            title = expected
            before = before[:heading.start()] + heading.group(1)
    return before + after, True, title


def same_text(text):
    """Line endings, trailing spaces, and runs of blank lines do not count as a difference."""
    out = []
    for line in text.replace('\r\n', '\n').replace('\r', '\n').split('\n'):
        line = line.rstrip()
        if line == '' and (not out or out[-1] == ''):
            continue
        out.append(line)
    while out and out[-1] == '':
        out.pop()
    return '\n'.join(out)


def no_whitespace(text):
    return re.sub(r'\s+', ' ', text).strip()


class Skill:
    """One SKILL.md, split so that two copies can be compared without the batch additions."""

    def __init__(self, text):
        frontmatter, body = split_frontmatter(text)
        self.fields = frontmatter_fields(frontmatter)
        self.name = scalar(self.fields.get('name', ''))
        self.description = scalar(self.fields.get('description', ''))
        self.other = {}
        for key, raw in self.fields.items():
            if key in IGNORED_FRONTMATTER or key in ('name', 'description'):
                continue
            if key == 'metadata':  # some makers keep the version inside metadata
                raw = '\n'.join(line for line in raw.split('\n') if not re.match(r'^\s+version:', line))
            self.other[key] = no_whitespace(raw).strip('"\'')
        body, self.had_batch, self.batch_title = strip_batch(body)
        self.body = same_text(body)
        self.body_loose = no_whitespace(body)
        self.lines = {line.strip() for line in self.body.split('\n') if line.strip()}

    def compare(self, maker):
        if self.body == maker.body:
            body = 'same'
        elif self.body_loose == maker.body_loose:
            body = 'whitespace only'
        else:
            body = 'different'
        keys = sorted(set(self.other) | set(maker.other))
        return {'body': body, 'name_same': self.name == maker.name,
                'description_same': self.description == maker.description,
                'other_frontmatter_differs': [k for k in keys if self.other.get(k) != maker.other.get(k)]}


def blob_id(data):
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()


def decode(data):
    try:
        return data.decode('utf-8')
    except UnicodeDecodeError:
        return None


# ---------- clones ----------

def clone_name(kind, repo):
    return f'{kind}-{repo.replace("/", "_")}'


def find_clone(work, repo, kinds, refresh=False):
    """A clone from an earlier run. The clone is used only when its origin is the expected GitHub repo."""
    for kind in kinds:
        path = work / clone_name(kind, repo)
        if (path / '.git').exists():
            origin = git(path, 'config', '--get', 'remote.origin.url', check=False).strip()
            if origin.rstrip('/').removesuffix('.git') != f'https://github.com/{repo}':
                raise SystemExit(f'Stop: {path} is not a clone of https://github.com/{repo}. Remove the folder and run again.')
            if refresh:
                print(f'refreshing {path.name}', file=sys.stderr)
                git(path, 'fetch', '--quiet', '--tags', 'origin', env=ENV, timeout=NETWORK_TIMEOUT)
            return path
    return None


def guard(work):
    odd = [p.name for p in work.iterdir() if ':' in p.name]
    if odd:
        raise SystemExit(f'Stop: {work} holds a name with a colon ({odd[0]}). Remove the entry before cloning.')


def clone(work, repo, kind, extra=()):
    guard(work)
    path = work / clone_name(kind, repo)
    print(f'cloning {repo} into {path.name}', file=sys.stderr)
    try:
        done = subprocess.run(['git', 'clone', '--quiet', *extra, f'https://github.com/{repo}', str(path)],
                              capture_output=True, text=True, env=ENV, timeout=NETWORK_TIMEOUT)
    except subprocess.TimeoutExpired:
        raise SystemExit(f'Stopped after {NETWORK_TIMEOUT} seconds without an answer: clone of {repo}')
    if done.returncode:
        raise SystemExit(f'clone of {repo} failed: {done.stderr.strip()[:400]}')
    return path


def raw_records(repo_path, pathspecs):
    """Each change to the given paths in each commit on each branch: (commit, new blob id, path)."""
    out = git(repo_path, 'log', '--all', '--full-history', '-m', '--raw', '--no-abbrev', '--no-renames',
              '--format=commit %H', '--', *pathspecs)
    records, commit = [], None
    for line in out.split('\n'):
        if line.startswith('commit '):
            commit = line.split()[1]
        elif line.startswith(':'):
            meta, path = line.split('\t', 1)
            new = meta.split()[3]
            if set(new) != {'0'}:
                records.append((commit, new, path))
    return records


def fetch_missing(repo_path, blob_ids):
    """Download the listed file versions in one request. Used only for the large repos."""
    have = set(git(repo_path, 'cat-file', '--batch-check=%(objectname)', '--batch-all-objects').split())
    want = sorted(set(blob_ids) - have)
    if not want:
        return
    guard(repo_path.parent)
    print(f'downloading {len(want)} file versions into {repo_path.name}', file=sys.stderr)
    git(repo_path, '-c', 'fetch.negotiationAlgorithm=noop', 'fetch', 'origin', '--quiet', '--no-tags',
        '--no-write-fetch-head', '--recurse-submodules=no', '--filter=blob:none', '--stdin',
        env=ENV, data='\n'.join(want) + '\n', timeout=NETWORK_TIMEOUT)


def maker_clone(work, repo, allow_clone, refresh=False):
    if repo in LARGE:
        path = find_clone(work, repo, ('up', 'full'), refresh)
        if not path:
            if not allow_clone:
                raise SystemExit(f'missing clone of {repo} in {work}')
            path = clone(work, repo, 'up', ('--filter=blob:none', '--no-checkout'))
        if git(path, 'config', '--get', 'remote.origin.partialclonefilter', check=False).strip():
            fetch_missing(path, [new for _, new, _ in raw_records(path, LARGE[repo])])
        return path
    path = find_clone(work, repo, ('full',), refresh)
    if not path:
        if not allow_clone:
            raise SystemExit(f'missing clone of {repo} in {work}')
        path = clone(work, repo, 'full')
    return path


class Repo:
    """A clone, read through two long-running git processes so that thousands of lookups stay fast."""

    def __init__(self, path):
        self.path = Path(path)
        self._blobs, self._ids, self._procs, self._dates = {}, {}, {}, None

    def _ask(self, kind, line):
        if kind not in self._procs:
            flag = '--batch' if kind == 'contents' else '--batch-check=%(objectname) %(objecttype)'
            self._procs[kind] = subprocess.Popen(['git', '-C', str(self.path), 'cat-file', flag], env=LOCAL_ONLY,
                                                 stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        proc = self._procs[kind]
        proc.stdin.write(line.encode() + b'\n')
        proc.stdin.flush()
        head = proc.stdout.readline().decode().rstrip('\n')
        if not head:
            raise SystemExit(f'git cat-file stopped in {self.path} while reading {line}')
        return head, proc

    def blob(self, oid):
        if oid not in self._blobs:
            head, proc = self._ask('contents', oid)
            if head.endswith(' missing'):
                raise SystemExit(f'{self.path}: file version {oid} is not in the clone')
            self._blobs[oid] = proc.stdout.read(int(head.split()[2]))
            proc.stdout.read(1)
        return self._blobs[oid]

    def file_id(self, commit, path):
        """Blob id of a path at a commit, or None when the path is not a file there."""
        key = (commit, path)
        if key not in self._ids:
            parts = self._ask('names', f'{commit}:{path}')[0].split()
            self._ids[key] = parts[0] if len(parts) == 2 and parts[1] == 'blob' else None
        return self._ids[key]

    def text(self, commit, path):
        oid = self.file_id(commit, path)
        return decode(self.blob(oid)) if oid else None

    def date(self, commit):
        if self._dates is None:
            self._dates = dict(line.split(' ', 1) for line in
                               git(self.path, 'log', '--all', '--format=%H %cs').split('\n') if line)
        return self._dates.get(commit) or git(self.path, 'log', '-1', '--format=%cs', commit).strip()

    def tree(self, commit, folder):
        """Each file under a folder at a commit, with its git file mode."""
        out = git(self.path, 'ls-tree', '-r', '-z', commit, '--', folder + '/' if folder else '.')
        files = {}
        for entry in out.split('\0'):
            if entry:
                meta, path = entry.split('\t', 1)
                if meta.split()[1] == 'blob':
                    files[path[len(folder) + 1:] if folder else path] = meta.split()[0]
        return files

    def commits_touching(self, pathspecs):
        return [c for c in git(self.path, 'log', '--all', '--full-history', '--format=%H', '--', *pathspecs).split('\n') if c]

    def close(self):
        for proc in self._procs.values():
            proc.stdin.close()
            proc.wait()


# ---------- copies ----------

def read_copy(folder):
    """Each file of the copy with its git file mode. A symlink is read as git stores one: as the text of its target."""
    files, modes = {}, {}
    for root, dirs, names in os.walk(folder):
        links = [d for d in dirs if (Path(root) / d).is_symlink()]
        dirs[:] = sorted(d for d in dirs if d != '.git' and d not in links)
        for name in sorted(names + links):
            path = Path(root) / name
            relative = path.relative_to(folder).as_posix()
            if path.is_symlink():
                files[relative], modes[relative] = os.readlink(path).encode(), '120000'
            else:
                files[relative] = path.read_bytes()
                modes[relative] = '100755' if path.stat().st_mode & 0o111 else '100644'
    return files, modes


def maker_name_of(name):
    return 'README.md' if name == KEPT_MAKER_README else name


def compare_files(copy_files, maker, commit, folder):
    """Compare each file of the copy, apart from SKILL.md and the guide files, with the maker's folder."""
    result = {'identical': 0, 'whitespace_only': [], 'different': [], 'only_in_copy': 0}
    prefix = folder + '/' if folder else ''
    for name, data in copy_files.items():
        if name == 'SKILL.md' or name in GUIDE_FILES:
            continue
        oid = maker.file_id(commit, prefix + maker_name_of(name))
        if oid is None:
            result['only_in_copy'] += 1  # a count, so that this public file does not point at single files
        elif blob_id(data) == oid:
            result['identical'] += 1
        else:
            mine, theirs = decode(data), decode(maker.blob(oid))
            # Indentation can change what a script does, so only line endings, trailing spaces, and blank lines pass.
            if mine is not None and theirs is not None and same_text(mine) == same_text(theirs):
                result['whitespace_only'].append(name)
            else:
                result['different'].append(name)
    return result


def folder_extras(copy_files, copy_modes, maker, commit, folder):
    """Two things that are listed for the record and not counted as an edit.

    Returns the files in the maker's folder that the copy does not have, and the files whose mode differs
    (for example a script that is not marked executable in the copy).
    """
    maker_modes = maker.tree(commit, folder)
    modes = sorted(name for name in copy_files if name not in GUIDE_FILES
                   and maker_modes.get(maker_name_of(name), copy_modes[name]) != copy_modes[name])
    if not folder and len(maker_modes) > 60:
        return None, modes  # a SKILL.md at the top of a large repo sits beside files that are not part of the skill
    have = {maker_name_of(name) for name in copy_files}
    return sorted(name for name in maker_modes if name not in have), modes


def score(skill_md, files):
    frontmatter = (not skill_md['name_same']) + (not skill_md['description_same']) + len(skill_md['other_frontmatter_differs'])
    return (len(files['different']), files['only_in_copy'], frontmatter, len(files['whitespace_only']))


class MakerSkills:
    """Each version of each SKILL.md in a maker repo, read once."""

    def __init__(self, repo, pathspecs):
        self.repo = repo
        self.where = {}   # blob id -> folders that held the blob
        self.skills = {}  # blob id -> Skill
        self.lines = set()
        for commit, oid, path in raw_records(repo.path, pathspecs):
            if not (path == 'SKILL.md' or path.endswith('/SKILL.md')):
                continue
            self.where.setdefault(oid, set()).add(path[:-len('SKILL.md')].rstrip('/'))
            if oid not in self.skills:
                text = decode(repo.blob(oid))
                if text is not None:
                    self.skills[oid] = Skill(text)
                    self.lines |= self.skills[oid].lines

    def closest(self, mine, names):
        """Blob ids of the version or versions nearest to the copy, with how near they are."""
        same = [oid for oid, other in self.skills.items() if other.body == mine.body]
        if same:
            return same, 'same', 1.0
        loose = [oid for oid, other in self.skills.items() if other.body_loose == mine.body_loose]
        if loose:
            return loose, 'whitespace only', 1.0

        def overlap(oid):
            return len(mine.lines & self.skills[oid].lines) / max(1, len(mine.lines | self.skills[oid].lines))

        def best_of(oids):
            best, best_ratio = None, -1.0
            for oid in sorted(oids, key=overlap, reverse=True)[:12]:
                ratio = difflib.SequenceMatcher(None, mine.body.split('\n'), self.skills[oid].body.split('\n'),
                                                autojunk=False).ratio()
                if ratio > best_ratio:
                    best, best_ratio = oid, ratio
            return best, best_ratio

        best, ratio = best_of(self.skills)
        # A heavily rewritten copy can sit nearer to an unrelated skill. Prefer the folder with the skill's own name.
        named = [oid for oid in self.skills if any(f.rsplit('/', 1)[-1] in names for f in self.where[oid])]
        if named and ratio < 0.9:
            best, ratio = best_of(named)
        if best is None:
            return [], 'different', 0.0
        return [oid for oid, other in self.skills.items() if other.body == self.skills[best].body], 'different', ratio


def in_no_version(copy_text, maker_line_sets):
    """How many lines of the copy are in no version from the maker."""
    known = set().union(*maker_line_sets) if maker_line_sets else set()
    return sum(1 for line in copy_text.split('\n') if line.strip() and line.strip() not in known)


def audit_copy(root, relative_folder, maker_skills, names):
    maker = maker_skills.repo
    copy_folder = Path(root) / relative_folder
    if Path(root).resolve() not in copy_folder.resolve().parents:
        raise SystemExit(f'Stop: {copy_folder} leads outside {root}')
    copy_files, copy_modes = read_copy(copy_folder)
    mine = Skill(copy_files['SKILL.md'].decode('utf-8'))
    base = {'had_batch_block': mine.had_batch, 'batch_added_title': mine.batch_title,
            'maker_skill_versions_compared': len(maker_skills.skills)}
    nearest, body, ratio = maker_skills.closest(mine, names | {mine.name})
    candidates = []
    for folder in sorted({f for oid in nearest for f in maker_skills.where[oid]}):
        prefix = folder + '/' if folder else ''
        own = ['SKILL.md'] + [maker_name_of(n) for n in copy_files if n != 'SKILL.md' and n not in GUIDE_FILES]
        for commit in maker.commits_touching([prefix] if folder else own):
            oid = maker.file_id(commit, prefix + 'SKILL.md')
            if oid in nearest:
                skill_md = mine.compare(maker_skills.skills[oid])
                files = compare_files(copy_files, maker, commit, folder)
                candidates.append((score(skill_md, files), maker.date(commit), commit, folder, oid, skill_md, files))
    if not candidates:
        return dict(base, maker_commit=None, note='no version of this skill was found in the maker repo'), ''
    low = min(c[0] for c in candidates)
    extras = {}

    def tie_break(candidate):  # fewest files that only the maker has, then the earliest commit
        key = candidate[2:4]
        if key not in extras:
            extras[key] = folder_extras(copy_files, copy_modes, maker, candidate[2], candidate[3])
        return (len(extras[key][0] or []), candidate[1])

    _, date, commit, folder, oid, skill_md, files = min((c for c in candidates if c[0] == low), key=tie_break)
    files['only_in_maker'], files['mode_differs'] = extras[(commit, folder)]
    prefix = folder + '/' if folder else ''
    other = maker_skills.skills[oid]
    comparison = dict(base, maker_commit=commit[:7], maker_commit_date=date, maker_path=prefix + 'SKILL.md',
                      skill_md=skill_md, files=files, name={'copy': mine.name, 'maker': other.name})
    if not skill_md['description_same']:
        comparison['description'] = {'copy': mine.description, 'maker': other.description}
    if skill_md['other_frontmatter_differs']:
        comparison['other_frontmatter'] = {k: {'copy': mine.other.get(k), 'maker': other.other.get(k)}
                                           for k in skill_md['other_frontmatter_differs']}
    diffs, unknown = [], {}
    if body == 'different':
        comparison['body_similarity'] = round(ratio, 4)
        diffs.append(('SKILL.md', other.body, mine.body))
        unknown['SKILL.md'] = in_no_version(mine.body, [maker_skills.lines])
    for name in files['different']:
        theirs, ours = maker.text(commit, prefix + maker_name_of(name)), decode(copy_files[name])
        if theirs is None or ours is None:
            continue
        diffs.append((name, same_text(theirs), same_text(ours)))
        versions = {new for _, new, _ in raw_records(maker.path, [prefix + maker_name_of(name)])}
        unknown[name] = in_no_version(same_text(ours), [{line.strip() for line in (decode(maker.blob(v)) or '').split('\n')}
                                                         for v in versions])
    text, changed = '', {}
    for name, theirs, ours in diffs:
        lines = list(difflib.unified_diff(theirs.split('\n'), ours.split('\n'), f'maker/{name} at {commit[:7]}',
                                          f'copy/{name}', lineterm=''))
        changed[name] = {'added': sum(1 for l in lines if l.startswith('+') and not l.startswith('+++')),
                         'removed': sum(1 for l in lines if l.startswith('-') and not l.startswith('---')),
                         'in_no_maker_version': unknown[name]}
        text += ''.join(line + '\n' for line in lines)
    if changed:
        comparison['changed_lines'] = changed
    return comparison, text


# ---------- forks ----------

def audit_fork(fork, upstream, credits):
    if git(upstream.path, 'rev-parse', '--is-shallow-repository').strip() == 'true':
        raise SystemExit(f'{upstream.path} is a shallow clone. Fetch the full commit history first.')
    in_upstream = set(git(upstream.path, 'rev-list', '--all').split())
    fork_only = [c for c in git(fork.path, 'rev-list', 'HEAD').split() if c not in in_upstream]
    fork_point = next(c for c in git(fork.path, 'rev-list', '--first-parent', 'HEAD').split() if c in in_upstream)
    touched = {}
    for commit in fork_only:
        subject, parents = git(fork.path, 'log', '-1', '--format=%s%n%P', commit).split('\n')[:2]
        if parents:
            names = git(fork.path, 'diff', '--name-only', parents.split()[0], commit).split('\n')
            touched[commit] = (subject, parents.split()[0], [n for n in names if n])
    since_fork_point = [n for n in git(fork.path, 'diff', '--name-only', fork_point, 'HEAD').split('\n') if n]
    results = {}
    for credit in credits:
        path = credit['sourceId'].split(':', 1)[1]
        folder = path[:-len('SKILL.md')].rstrip('/')

        def inside(names):  # a skill at the top of a repo owns only its own two files
            if folder:
                return [n[len(folder) + 1:] for n in names if n.startswith(folder + '/')]
            return [n for n in names if n in ('SKILL.md', 'SKILL.md.tmpl')]

        comparison = {'fork_point': fork_point[:7], 'fork_only_commits': len(fork_only), 'batch_commit': None,
                      'batch_commit_changed_only_the_batch_block': None, 'other_fork_commits': [],
                      'files_changed_since_fork_point': sorted(inside(since_fork_point))}
        for commit, (subject, parent, names) in touched.items():
            hits = inside(names)
            if not hits:
                continue
            if subject != BATCH_SUBJECT:
                comparison['other_fork_commits'].append(
                    {'commit': commit[:7], 'date': fork.date(commit), 'subject': subject, 'files': sorted(hits)})
                continue
            only_batch = True
            for hit in hits:
                base = hit.rsplit('/', 1)[-1]
                if base in GUIDE_FILES:
                    continue
                full = (folder + '/' if folder else '') + hit
                before, after = fork.text(parent, full), fork.text(commit, full)
                same = Skill(after).compare(Skill(before)) if before and after and base in BATCH_FILES else None
                if not (same and same['body'] == 'same' and same['name_same'] and same['description_same']
                        and not same['other_frontmatter_differs']):
                    only_batch = False
            comparison['batch_commit'] = commit[:7]
            comparison['batch_commit_changed_only_the_batch_block'] = only_batch
        comparison['other_fork_commits'].sort(key=lambda c: c['date'])
        results[credit['id']] = comparison
    return results


def fork_is_clear(comparison):
    return (not comparison['other_fork_commits']
            and comparison['batch_commit_changed_only_the_batch_block'] in (True, None)
            and all(name.rsplit('/', 1)[-1] in BATCH_FILES for name in comparison['files_changed_since_fork_point']))


def copy_is_clear(comparison):
    skill_md, files = comparison.get('skill_md'), comparison.get('files')
    return bool(skill_md) and skill_md['body'] == 'same' and skill_md['name_same'] and skill_md['description_same'] \
        and not skill_md['other_frontmatter_differs'] and not files['different'] and not files['only_in_copy']


# ---------- report ----------

def commit_link(repo, sha):
    return f'[`{sha}`](https://github.com/{repo}/commit/{sha})'


def long_date(iso):
    months = ('January February March April May June July August September October November December').split()
    year, month, day = iso.split('-')
    return f'{months[int(month) - 1]} {int(day)}, {year}'


def clear_evidence(row):
    comparison, maker = row['comparison'], row['maker']['repo']
    if row['kind'] == 'fork':
        fork = row['source'].split(':', 1)[0]
        if comparison['batch_commit']:
            return (f'In the fork, the batch commit {commit_link(fork, comparison["batch_commit"])} is the one fork-only '
                    f'commit that changed this skill\'s files. The batch commit added the batch block and changed no other text.')
        return (f'No fork-only commit changed this skill\'s files. The files are the same as at the fork point '
                f'{commit_link(maker, comparison["fork_point"])}.')
    files, body = comparison['files'], comparison['skill_md']['body']
    start = 'Same text as' if body == 'same' else 'Same text, apart from whitespace, as'
    parts = [f'{start} the maker\'s `{comparison["maker_path"]}` at commit '
             f'{commit_link(maker, comparison["maker_commit"])} ({long_date(comparison["maker_commit_date"])}).']
    if files['identical']:
        parts.append(f'{files["identical"]} other {"file is" if files["identical"] == 1 else "files are"} identical.')
    if files['whitespace_only']:
        parts.append(f'{len(files["whitespace_only"])} other files differ in whitespace.')
    if comparison['batch_added_title']:
        parts.append('The batch commit also added the first heading, because the maker\'s file has no heading.')
    if files.get('only_in_maker'):
        count = len(files['only_in_maker'])
        parts.append(f'The copy lacks {count} {"file" if count == 1 else "files"} that the maker\'s folder has, '
                     'which does not count as an edit.')
    if files.get('mode_differs'):
        count = len(files['mode_differs'])
        parts.append(f'{count} {"file has" if count == 1 else "files have"} another file mode than the maker\'s, '
                     'which does not count as an edit.')
    return ' '.join(parts)


def code(text):
    """Text from a credit as inline code. A backtick would end the code span, so it is dropped."""
    return '`' + text.replace('`', '').replace('\n', ' ') + '`'


def plain(text):
    """Text from a credit with the characters that Markdown reads as markup escaped."""
    return re.sub(r'([\\`*_\[\]()<>#!|])', r'\\\1', text.replace('\n', ' '))


def github_url(url):
    return url if re.fullmatch(r'https://github\.com/[\w.-]+/[\w.-]+(?:/[\w./%-]*)?', url) else None


def copy_link(row):
    repo, path = row['source'].split(':', 1)
    folder = path[:-len('SKILL.md')].rstrip('/').rsplit('/', 1)[-1]
    if not folder:
        label = f'{code(repo.split("/")[1])} (the `SKILL.md` at the top of the repo)'
    elif folder == row['skill'].split(':')[-1]:
        label = code(row['skill'])
    else:
        label = f'{code(row["skill"])} (folder {code(folder)})'
    url = github_url(f'https://github.com/{repo}/blob/main/{path}')
    return f'[{label}]({url})' if url else label


def cell(text):
    return text.replace('|', '\\|').replace('\n', ' ')


def results_table(rows):
    lines = ['| Skill | Maker | Result | Evidence |', '|---|---|---|---|']
    order = {VERDICTS[0]: 0, VERDICTS[2]: 1, VERDICTS[1]: 2}
    for row in sorted(rows, key=lambda r: (order.get(r['verdict'], 3), r['skill'].lower())):
        url, name = github_url(row['maker']['url']), plain(row['maker']['name'])
        maker = f'[{name}]({url})' if url else name
        lines.append(f'| {cell(copy_link(row))} | {maker} | {row["verdict"]} | {cell(row["evidence"])} |')
    return '\n'.join(lines)


def summary(rows, counts):
    def names(test):
        return ', '.join(code(r['skill']) for r in rows if test(r)) or 'no skill'

    return '\n'.join([
        f'- Credits checked: {len(rows)}',
        f'- "mine": {counts.get(VERDICTS[0], 0)}. {names(lambda r: r["verdict"] == VERDICTS[0])}',
        f'- "recommended": {counts.get(VERDICTS[1], 0)}',
        f'- "{VERDICTS[2]}": {counts.get(VERDICTS[2], 0)}. {names(lambda r: r["verdict"] == VERDICTS[2])}',
        f'- Renamed only, and still "recommended": {names(lambda r: r.get("renamed_or_reworded_only"))}',
        '- First heading added by the batch commit: '
        + names(lambda r: r["comparison"].get("batch_added_title")),
    ])


def one_run_at_a_time():
    """Hold a lock while this run reads and writes the report files. Returns the open lock file."""
    try:
        import fcntl
    except ImportError:  # no file locks on this system
        return None
    lock = open(Path(tempfile.gettempdir()) / ('copied-skills-audit-' + hashlib.sha256(str(HERE).encode()).hexdigest()[:12]), 'w')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        raise SystemExit('Stop: another run of this script is writing to the same folder. Wait for that run to end.')
    return lock


def write_reports(reports):
    """Write each new file beside the old one first, then swap them in, so a stopped run leaves whole files."""
    staged = []
    for path, text in reports.items():
        part = path.with_name(path.name + '.part')
        part.write_text(text)
        staged.append((part, path))
    for part, path in staged:
        os.replace(part, path)


def readme_text(rows, counts):
    """The README with its two generated parts filled in, or None when there is no README."""
    readme = HERE / 'README.md'
    if not readme.exists():
        return None
    text = readme.read_text()
    for name, body in (('summary', summary(rows, counts)), ('results-table', results_table(rows))):
        start, end = f'<!-- {name}:start -->', f'<!-- {name}:end -->'
        if start in text and end in text:
            text = text[:text.index(start) + len(start)] + '\n' + body + '\n' + text[text.index(end):]
    return text


# ---------- main ----------

def load_credits(path):
    text = Path(path).read_text()
    if path.endswith('.html'):
        found = re.search(r'<script[^>]*id="recommended-skill-credits"[^>]*>(.*?)</script>', text, re.S)
        if not found:
            raise SystemExit('no recommended-skill-credits block in ' + path)
        text = found.group(1)
    credits = json.loads(text)
    for credit in credits:  # the path is joined to a folder on disk, so the path has to stay inside its repo
        repo, _, inside = str(credit.get('sourceId')).partition(':')
        parts = inside.split('/')
        if (not re.fullmatch(r'[\w.-]+/[\w.-]+', repo) or parts[-1] != 'SKILL.md'
                or any(part in ('', '.', '..') or '\\' in part for part in parts)):
            raise SystemExit(f'Stop: credit {credit.get("id")!r} needs a sourceId written as owner/repo:path/SKILL.md')
    return credits


def maker_repo(credit):
    return re.match(r'https://github\.com/([^/]+/[^/#?]+)', credit['creators'][0]['url']).group(1)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--credits', required=True, help='the page plug-ins-skills/index.html, or a JSON file with the credits')
    parser.add_argument('--work', required=True, help='folder that holds the clones and receives the diffs')
    parser.add_argument('--library', default=str(HERE.parents[1]), help='checkout of RachaelQuisel/skills-library')
    parser.add_argument('--no-clone', action='store_true', help='stop when a clone is missing')
    parser.add_argument('--refresh', action='store_true', help='fetch new commits into the clones that already exist')
    args = parser.parse_args()
    lock = one_run_at_a_time()  # kept open until the script ends
    work = Path(args.work).expanduser()
    work.mkdir(parents=True, exist_ok=True)
    diff_folder = work / 'diffs'
    diff_folder.mkdir(exist_ok=True)
    credits = load_credits(args.credits)
    decisions = json.loads((HERE / 'decisions.json').read_text()) if (HERE / 'decisions.json').exists() else {}
    rows, repos, stale, maker_skills = [], {}, [], {}

    def repo(name, kinds, extra=()):
        if name not in repos:
            path = find_clone(work, name, kinds, args.refresh)
            if not path and args.no_clone:
                raise SystemExit(f'missing clone of {name} in {work}')
            repos[name] = Repo(path or clone(work, name, kinds[0], extra))
        return repos[name]

    fork_results = {}
    for fork_name, upstream_name in FORKS.items():
        fork_credits = [c for c in credits if c['sourceId'].startswith(fork_name + ':')]
        if fork_credits:
            upstream = repo(upstream_name, ('up', 'full'), ('--filter=blob:none', '--no-checkout'))
            fork_results.update(audit_fork(repo(fork_name, ('fork',)), upstream, fork_credits))

    for credit in credits:
        source_repo, path = credit['sourceId'].split(':', 1)
        name = credit['id'].split(':', 1)[1]
        maker_name = maker_repo(credit)
        row = {'id': credit['id'], 'skill': name, 'source': credit['sourceId'],
               'maker': {'name': credit['creators'][0]['name'], 'repo': maker_name, 'url': credit['creators'][0]['url']}}
        diff_text = ''
        if credit['id'] in fork_results:
            row['kind'], comparison = 'fork', fork_results[credit['id']]
            clear = fork_is_clear(comparison)
        else:
            row['kind'] = 'copy'
            base = Path(args.library) if source_repo == LIBRARY else repo(source_repo, ('fork',)).path
            if maker_name not in maker_skills:
                if maker_name not in repos:
                    repos[maker_name] = Repo(maker_clone(work, maker_name, not args.no_clone, args.refresh))
                maker_skills[maker_name] = MakerSkills(repos[maker_name], LARGE.get(maker_name, ['SKILL.md', ':(glob)**/SKILL.md']))
            comparison, diff_text = audit_copy(base, Path(path).parent, maker_skills[maker_name],
                                               {name, Path(path).parent.name})
            clear = copy_is_clear(comparison)
        row['comparison'] = comparison
        diff_file = diff_folder / ((re.sub(r'[^A-Za-z0-9._-]+', '-', name).strip('.-') or 'skill') + '.diff')
        if diff_text:
            diff_file.write_text(diff_text)
        elif diff_file.exists():
            diff_file.unlink()
        # A short fingerprint of the evidence. A recorded decision holds the fingerprint that the decision was made on.
        row['basis'] = hashlib.sha256(json.dumps(comparison, sort_keys=True).encode() + diff_text.encode()).hexdigest()[:16]
        decision = decisions.get(credit['id'])
        if decision and decision.get('basis') == row['basis'] and decision.get('verdict') in VERDICTS:
            row.update(verdict=decision['verdict'], decided_by='decisions.json', evidence=decision['evidence'])
            if decision.get('renamed_or_reworded_only'):
                row['renamed_or_reworded_only'] = decision['renamed_or_reworded_only']
        elif decision:  # a decision made on other evidence is not shown as the current result
            stale.append(f'{credit["id"]}: recorded verdict {decision.get("verdict")!r} on basis {decision.get("basis")}, '
                         f'computed basis {row["basis"]}')
            row.update(verdict='undecided', decided_by='decisions.json, out of date', recorded_verdict=decision.get('verdict'),
                       evidence='The evidence changed after the decision was recorded. Read the diff again.')
        elif clear:
            row.update(verdict='recommended', decided_by='comparison', evidence=clear_evidence(row))
        else:
            row.update(verdict='undecided', decided_by='nobody yet',
                       evidence=f'Read {diff_file.name} in {diff_folder} and add a decision.' if diff_text else 'Add a decision.')
        rows.append(row)
    for opened in repos.values():
        opened.close()

    counts = {}
    for row in rows:
        counts[row['verdict']] = counts.get(row['verdict'], 0) + 1
    reports = {HERE / 'results.json': json.dumps({'credits': len(rows), 'counts': counts, 'rows': rows}, indent=2,
                                                 ensure_ascii=False) + '\n'}
    print(json.dumps(counts, sort_keys=True))
    readme = None if counts.get('undecided') else readme_text(rows, counts)
    if counts.get('undecided'):
        print('README.md was left as it was, because at least one row has no current decision.')
    elif readme is not None:
        reports[HERE / 'README.md'] = readme
    write_reports(reports)
    for row in rows:
        if row['verdict'] == 'undecided':
            print(f'undecided: {row["id"]} (basis {row["basis"]})')
    unused = sorted(set(decisions) - {row['id'] for row in rows})
    if unused:
        print('decisions.json holds entries for credits that are not on the page: ' + ', '.join(unused))
    # The page marks an edited copy with "edited": true. Say where the page and this audit disagree.
    edited_on_page = {credit['id'] for credit in credits if credit.get('edited') is True}
    differs = [row['id'] for row in rows if (row['verdict'] == 'mine') != (row['id'] in edited_on_page)]
    if differs:
        print(f'Note: the page and this audit disagree on {len(differs)} {"credit" if len(differs) == 1 else "credits"}: '
              + ', '.join(differs))
    if stale:
        print('These recorded decisions are out of date. Read the diff again and update decisions.json:')
        for line in stale:
            print('  ' + line)
    if stale or counts.get('undecided'):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
