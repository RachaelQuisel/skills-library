"""Rebuild the skill list in README.md so the list matches the skills in this repo.

Run these commands from the main folder of this repo:
  python3 scripts/update_readme_skills.py          rewrite the list
  python3 scripts/update_readme_skills.py --check  report problems without changing README.md

README.md holds the description of each skill. Write descriptions with the voice-align skill. The script finds the SKILL.md files,
corrects the links, removes rows for skills that no longer exist, sorts the rows,
and updates the count. The script stops when a skill has no description.
A plugin copy of a top-level skill is not listed twice. The script prints a note when
two skills share a folder name but have different SKILL.md files.
The script also stops when the plugin list differs from .claude-plugin/marketplace.json.
"""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
START, END = '<!-- skill-list:start -->', '<!-- skill-list:end -->'
ROW = re.compile(r'^\| \[`([^`]+)`\]\(([^)]*)\) \| (.*) \|$')


def find_skills(root):
    """Return the path of each skill's SKILL.md file and notes about shared names."""
    skills = {f.parent.name: f.relative_to(root).as_posix()
              for f in root.glob('*/SKILL.md') if not f.parent.is_symlink()}
    notes = []
    for f in sorted(root.glob('plugins/*/skills/*/SKILL.md')):
        path = f.relative_to(root).as_posix()
        listed = skills.setdefault(f.parent.name, path)
        if listed != path and (root / listed).read_bytes() != f.read_bytes():
            notes.append(f'{listed} and {path} share a name but have different instructions. '
                         f'README.md lists only {listed}. Rename one skill if both need a row.')
    return skills, notes


def save(readme, old, new):
    """Replace README.md in one step, or return False when README.md changed during the run."""
    handle, temp = tempfile.mkstemp(dir=readme.parent, prefix='.README.')
    try:
        with os.fdopen(handle, 'w', encoding='utf-8', newline='') as f:
            f.write(new)
        shutil.copymode(readme, temp)
        if read(readme) != old:
            return False
        os.replace(temp, readme)
        return True
    finally:
        Path(temp).unlink(missing_ok=True)


def read(path):
    with open(path, encoding='utf-8', newline='') as f:
        return f.read()


def build(text, skills):
    """Return the updated README text, the problems found, and the removed rows."""
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        return text, [f'README.md needs one {START} line followed by one {END} line. '
                      'Restore both lines in that order.'], []
    before, rest = text.split(START)
    listing, after = rest.split(END)
    problems, removed, sections, seen = [], [], [], set()
    for line in listing.splitlines():
        if line.startswith('### '):
            sections.append((line[4:], {}))
        elif line.startswith('| [') or line.startswith('| **'):
            row = ROW.match(line)
            if not row or not sections:
                problems.append(f'README.md has a row the script cannot read: {line}. '
                                'Copy the layout of a nearby row.')
                continue
            name, _, sentence = row.groups()
            if name not in skills:
                removed.append(name)
            elif name in seen:
                problems.append(f'README.md lists {name} twice. Delete one row.')
            else:
                seen.add(name)
                sections[-1][1][name] = sentence
                if not re.match(r'"?[A-Z].* .*\."?$', sentence):
                    problems.append(f'The description of {name} is not written in full sentences. '
                                    'Start with a capital letter and end with a period.')
    for name in sorted(set(skills) - seen):
        problems.append(f'README.md has no description for {name}. Add this row under a heading: '
                        f'| [`{name}`]({skills[name]}) | Two to four sentences in the voice-align style. |')
    top = sum('/' not in p.removesuffix('/SKILL.md') for p in skills.values())
    out = ['', f'This repo has {top} skills in top-level folders and {len(skills) - top} more inside '
           '`plugins`. Select a name to open the skill\'s `SKILL.md` file.', '']
    for title, rows in sections:
        if rows:
            out += [f'### {title}', '', '| Skill | What the skill does |', '|---|---|']
            out += [f'| [`{n}`]({skills[n]}) | {rows[n]} |' for n in sorted(rows)] + ['']
    return before + START + '\n'.join(out) + '\n' + END + after, problems, removed


def plugin_problems(text, root):
    """Compare the plugin rows in README.md with the plugins people can install."""
    names = {p['name'] for p in json.loads(read(root / '.claude-plugin/marketplace.json'))['plugins']}
    listing = text.partition('<!-- plugin-list:start -->')[2].partition('<!-- plugin-list:end -->')[0]
    rows = set(re.findall(r'(?m)^\| \[`([^`]+)`\]', listing))
    return ([f'The plugin list in README.md has no row for {n}. Add a row between the plugin-list lines.'
             for n in sorted(names - rows)] +
            [f'The plugin list in README.md has a row for {n}, but marketplace.json does not list {n}. '
             'Delete the row.' for n in sorted(rows - names)])


def main():
    parser = argparse.ArgumentParser(description='Rebuild the skill list in README.md.')
    parser.add_argument('--check', action='store_true', help='report problems without changing README.md')
    args = parser.parse_args()
    readme = ROOT / 'README.md'
    old = read(readme)
    skills, notes = find_skills(ROOT)
    new, problems, removed = build(old, skills)
    problems += plugin_problems(old, ROOT)
    for note in notes:
        print('Note: ' + note)
    if problems:
        print('README.md was not changed. Fix these problems and run the script again:')
        print('\n'.join('- ' + p for p in problems))
        return 1
    if args.check and new != old:
        print('The skill list in README.md is out of date. Run: python3 scripts/update_readme_skills.py')
        return 1
    if not args.check and new != old and not save(readme, old, new):
        print('README.md was not changed because someone edited README.md during the run. '
              'Run the script again.')
        return 1
    for name in removed:
        print(f'Removed the row for {name} because the repo has no SKILL.md file for {name}.')
    print(f'README.md lists {len(skills)} skills and matches the repo.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
