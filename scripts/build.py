#!/usr/bin/env python3
"""Build per-platform packages from SKILL.md and CORE.md into dist/.

SKILL.md is the single source for the full instructions and CORE.md for the
short always-on rules. Fails if a platform's character limit is exceeded.
"""
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
NAME = 'intellectual-integrity'
LIMITS = {
    'description': 1024,          # Agent Skills frontmatter
    'chatgpt_gpt': 8000,          # Custom GPT / Project instructions
    'chatgpt_custom': 1500,       # ChatGPT "Custom instructions" field
}
SKILL_ONLY = re.compile(r'<!-- skill-only:start -->.*?<!-- skill-only:end -->\n?', re.S)


def fail(message):
    sys.exit(f'build failed: {message}')


def parse_skill():
    text = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
    match = re.match(r'---\n(.*?)\n---\n(.*)', text, re.S)
    if not match:
        fail('SKILL.md has no frontmatter')
    front, body = match.groups()
    meta = dict(re.findall(r'^(name|description):\s*(.+)$', front, re.M))
    version = re.search(r'version:\s*"?([\d.]+)"?', front)
    if meta.get('name') != NAME or 'description' not in meta or not version:
        fail('frontmatter needs name, description and metadata.version')
    return meta['description'].strip(), version.group(1), body.strip()


def check(label, text, limit):
    size = len(text)
    print(f'  {label}: {size}/{limit} chars')
    if size > limit:
        fail(f'{label} is {size} chars, limit {limit}')


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + '\n', encoding='utf-8')


def main():
    description, version, body = parse_skill()
    core = (ROOT / 'CORE.md').read_text(encoding='utf-8').strip()
    plain = SKILL_ONLY.sub('', body).strip()      # for platforms without skill files
    skill_body = body.replace('<!-- skill-only:start -->\n', '').replace('<!-- skill-only:end -->', '').strip()
    if 'skill-only' in plain or 'references/' in plain:
        fail('plain body still links to skill files')

    print(f'{NAME} v{version}')
    check('description', description, LIMITS['description'])
    check('chatgpt gpt instructions', plain, LIMITS['chatgpt_gpt'])
    check('chatgpt custom instructions', core, LIMITS['chatgpt_custom'])

    if DIST.exists():
        shutil.rmtree(DIST)

    # Agent Skills folder: Claude Code, Claude.ai, any runtime that reads SKILL.md
    skill_dir = DIST / 'skill' / NAME
    front = f'---\nname: {NAME}\ndescription: {description}\nmetadata:\n  version: "{version}"\n---\n\n'
    write(skill_dir / 'SKILL.md', front + skill_body)
    for ref in sorted((ROOT / 'references').glob('*.md')):
        write(skill_dir / 'references' / ref.name, ref.read_text(encoding='utf-8'))
    archive = DIST / 'claude-ai' / f'{NAME}.zip'
    archive.parent.mkdir(parents=True)
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as bundle:
        for file in sorted(skill_dir.rglob('*')):
            if file.is_file():
                bundle.write(file, file.relative_to(skill_dir.parent))

    marker = f'<!-- {NAME} v{version} -->'
    block = f'{marker}\n## Intellectual integrity\n\n{core}\n<!-- /{NAME} -->'
    write(DIST / 'claude-code' / 'CLAUDE.md-block.md', block)
    write(DIST / 'codex' / 'AGENTS.md-block.md', block)
    write(DIST / 'chatgpt' / 'gpt-instructions.md', plain)
    write(DIST / 'chatgpt' / 'custom-instructions.txt', core)
    write(DIST / 'gemini' / 'gem-instructions.md', plain)
    write(DIST / 'api' / 'system-prompt.md', plain)
    cursor = f'---\ndescription: {description}\nalwaysApply: false\n---\n\n{plain}'
    write(DIST / 'cursor' / f'{NAME}.mdc', cursor)
    print(f'built {DIST.relative_to(ROOT)}/')


if __name__ == '__main__':
    main()
