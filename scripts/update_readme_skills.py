"""Rebuild the skill list in README.md so the list matches the skills in this repo.

Run from any folder:
  python3 scripts/update_readme_skills.py          rewrite the list
  python3 scripts/update_readme_skills.py --check  report problems without changing README.md

README.md holds the one sentence for each skill. The script finds the SKILL.md files,
corrects the links, removes rows for skills that no longer exist, sorts the rows,
and updates the count. The script stops when a skill has no sentence.
"""
import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
START, END = '<!-- skill-list:start -->', '<!-- skill-list:end -->'
ROW = re.compile(r'^\| \[`([^`]+)`\]\(([^)]*)\) \| (.*) \|$')


def find_skills(root):
    """Return each skill name and the path of its SKILL.md file."""
    skills = {f.parent.name: f.relative_to(root).as_posix()
              for f in root.glob('*/SKILL.md') if not f.parent.is_symlink()}
    for f in sorted(root.glob('plugins/*/skills/*/SKILL.md')):
        skills.setdefault(f.parent.name, f.relative_to(root).as_posix())
    return skills


def build(text, skills):
    """Return the updated README text, the problems found, and the removed rows."""
    if text.count(START) != 1 or text.count(END) != 1:
        return text, [f'README.md needs one {START} line and one {END} line. Restore both lines.'], []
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
                if not re.match(r'[A-Z].* .*\.$', sentence):
                    problems.append(f'The description of {name} is not a full sentence. '
                                    'Start with a capital letter and end with a period.')
    for name in sorted(set(skills) - seen):
        problems.append(f'README.md has no description for {name}. Add this row under a heading: '
                        f'| [`{name}`]({skills[name]}) | Claude does one clear thing. |')
    top = sum('/' not in p.removesuffix('/SKILL.md') for p in skills.values())
    out = ['', f'This repo has {top} skills in top-level folders and {len(skills) - top} more inside '
           '`plugins`. Select a name to open the skill\'s `SKILL.md` file.', '']
    for title, rows in sections:
        if rows:
            out += [f'### {title}', '', '| Skill | What the skill does |', '|---|---|']
            out += [f'| [`{n}`]({skills[n]}) | {rows[n]} |' for n in sorted(rows)] + ['']
    return before + START + '\n'.join(out) + '\n' + END + after, problems, removed


def main():
    parser = argparse.ArgumentParser(description='Rebuild the skill list in README.md.')
    parser.add_argument('--check', action='store_true', help='report problems without changing README.md')
    args = parser.parse_args()
    readme = ROOT / 'README.md'
    old = readme.read_text(encoding='utf-8')
    skills = find_skills(ROOT)
    new, problems, removed = build(old, skills)
    if problems:
        print('README.md was not changed. Fix these problems and run the script again:')
        print('\n'.join('- ' + p for p in problems))
        return 1
    if args.check and new != old:
        print('The skill list in README.md is out of date. Run: python3 scripts/update_readme_skills.py')
        return 1
    if not args.check and new != old:
        readme.write_text(new, encoding='utf-8')
    for name in removed:
        print(f'Removed the row for {name} because the repo has no SKILL.md file for {name}.')
    print(f'README.md lists {len(skills)} skills and matches the repo.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
