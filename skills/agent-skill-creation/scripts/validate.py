"""Read-only house checks for trusted local drafts. Requires PyYAML."""
import argparse
import json
from pathlib import Path
import re

import yaml


ROUTES = re.compile(r'`((?:references|scripts|templates|assets)/[^`\n]+)`')


def issues(root):
    if root.is_symlink() or not root.is_dir():
        return ['expected a real directory, not a symlink']
    errors = []
    files = set()
    for item in root.rglob('*'):
        rel = item.relative_to(root).as_posix()
        if item.is_symlink():
            errors.append('symlink: ' + rel)
        elif item.is_dir():
            if not any(item.iterdir()):
                errors.append('empty directory: ' + rel)
        elif item.is_file():
            files.add(rel)
        else:
            errors.append('unexpected entry: ' + rel)
    if 'SKILL.md' not in files:
        return errors + ['missing regular SKILL.md']
    text = (root / 'SKILL.md').read_text(encoding='utf-8')
    block = re.match(r'\A---\n(.*?)\n---(?:\n|$)', text, re.S)
    meta = yaml.safe_load(block[1]) if block else None
    if not isinstance(meta, dict):
        return errors + ['expected YAML mapping']
    if meta.get('name') != root.name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', root.name):
        errors.append('name must match kebab-case directory')
    desc = meta.get('description')
    if not isinstance(desc, str) or not 1 <= len(desc.strip()) <= 60:
        errors.append('description must be 1-60 characters')
    if not re.fullmatch(r'(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}', str(meta.get('version', ''))):
        errors.append('use a numeric major.minor.patch version')
    metadata = meta.get('metadata')
    hermes = metadata.get('hermes') if isinstance(metadata, dict) else None
    tags = hermes.get('tags') if isinstance(hermes, dict) else None
    if not isinstance(tags, list) or not tags or 'draft' in tags:
        errors.append('missing tags or unresolved draft metadata')
    for key in ('author', 'license'):
        if not isinstance(meta.get(key), str) or not meta[key].strip():
            errors.append('missing ' + key)
    if re.search(r'__NAME__|\[specific observable request\]|^\[(?:Positive example|Near miss|Smallest safe|Observable success)', text, re.M):
        errors.append('unfinished scaffold placeholder')
    prose = re.sub(r'^```.*?^```[^\n]*', '', text[block.end():], flags=re.S | re.M)
    for title in ('When to Use', 'When Not to Use'):
        if not re.search(r'^## ' + title + r'[ \t]*\n\s*[^#\s]', prose, re.M):
            errors.append('missing section: ' + title)
    routes = set(ROUTES.findall(prose))
    errors.extend('broken route: ' + s for s in sorted(routes - files))
    errors.extend('unrouted resource: ' + s for s in sorted(files - routes - {'SKILL.md'}))
    return sorted(errors)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    try:
        problems = issues(parser.parse_args().root)
    except (OSError, UnicodeError, yaml.YAMLError, RecursionError) as exc:
        problems = [type(exc).__name__]
    print(json.dumps({'issues': problems}))
    raise SystemExit(int(bool(problems)))
