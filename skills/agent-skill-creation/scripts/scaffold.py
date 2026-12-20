"""Create only a new private draft within a caller-selected workspace."""
import argparse
from pathlib import Path
import re


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path)
    dest = parser.parse_args().destination
    name = dest.name
    if (not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64
            or re.fullmatch(r'con|aux|prn|nul|(?:com|lpt)[1-9]', name)
            or '..' in dest.parts):
        parser.error('Choose a portable lowercase kebab-case name, without traversal.')
    try:
        template = Path(__file__).resolve().parents[1] / 'templates' / 'skill.md'
        body = template.read_text(encoding='utf-8').replace('__NAME__', name)
        if dest.parent.resolve(strict=True) != dest.parent.absolute():
            parser.error('Use the physical staging path, not a symbolic link.')
        dest.mkdir(mode=0o700, exist_ok=False)
        with (dest / 'SKILL.md').open('x', encoding='utf-8') as output:
            output.write(body)
    except OSError as exc:
        parser.error(str(exc))
    print(dest / 'SKILL.md')


if __name__ == '__main__':
    main()
