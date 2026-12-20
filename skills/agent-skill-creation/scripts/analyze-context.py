"""Measure selected text only. Estimates are not provider telemetry."""
import argparse
import json
from pathlib import Path
import re


def measure(root, selected):
    if root.is_symlink() or not root.is_dir():
        raise ValueError('expected a real directory')
    base = root.resolve(strict=True)
    loaded = ['SKILL.md', *dict.fromkeys(selected)]
    allowed = {'SKILL.md'}
    sizes = {}
    for rel in loaded:
        if rel not in allowed or '..' in Path(rel).parts or Path(rel).is_absolute():
            raise ValueError('expected a directly routed text file')
        file = base / rel
        if file.resolve(strict=True) != file or not file.is_file():
            raise ValueError('refusing symlinks and special files')
        text = file.read_text(encoding='utf-8')
        if rel == 'SKILL.md':
            prose = re.sub(r'^```.*?^```[^\n]*', '', text, flags=re.S | re.M)
            allowed = set(re.findall(r'`((?:references|templates)/[^`\n]+)`', prose))
        sizes[rel] = len(text)
    total = sum(sizes.values())
    return dict(loaded=loaded, chars=sizes, selected_chars=total,
                rough_tokens_at_four_chars_per_token=(total + 3) // 4)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('selected', nargs='*')
    args = parser.parse_args()
    try:
        print(json.dumps(measure(args.root, args.selected)))
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))
