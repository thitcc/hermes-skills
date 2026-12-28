"""Check public packages against their versioned evidence before running helpers."""
import hashlib
import json
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'skills'
REVIEWS = ROOT / 'evaluations'
PACKAGES = ('agent-skill-creation', 'agent-skill-evaluation', 'code-documentation')


def manifest(name, version):
    # The original review mixed two packages and used repository-relative paths.
    if (name, version) == ('agent-skill-creation', '1.0.0'):
        review = json.loads((REVIEWS / 'final-review.json').read_text(encoding='utf-8'))
        prefix = f'skills/{name}/'
        return {path.removeprefix(prefix): digest
                for path, digest in review['reviewed_files'].items() if path.startswith(prefix)}
    return json.loads((REVIEWS / name / f'{version}.json').read_text(encoding='utf-8'))


class Packages(unittest.TestCase):
    def test_inventory(self):
        self.assertFalse(SKILLS.is_symlink())
        self.assertCountEqual([path.name for path in SKILLS.iterdir()], PACKAGES)

    def test_reviewed_files(self):
        for name in PACKAGES:
            with self.subTest(package=name):
                package = SKILLS / name
                self.assertFalse(package.is_symlink(), name)
                actual = {}
                for path in package.rglob('*'):
                    self.assertFalse(path.is_symlink(), str(path))
                    if path.is_file():
                        actual[path.relative_to(package).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
                version = self.package_version(name)
                expected = manifest(name, version)
                self.assertCountEqual(actual, expected)
                for path, digest in expected.items():
                    self.assertEqual(actual[path], digest, f'{name}/{path}')

    def package_version(self, name):
        entry = SKILLS / name / 'SKILL.md'
        self.assertFalse(entry.is_symlink() or entry.parent.is_symlink() or SKILLS.is_symlink(), name)
        text = entry.read_text(encoding='utf-8')
        header = re.match(r'\A---\n(.*?)\n---(?:\n|$)', text, re.S)
        self.assertIsNotNone(header, name)
        meta = yaml.safe_load(header[1])
        self.assertEqual(meta['name'], name)
        self.assertRegex(meta['version'], r'^[0-9]+\.[0-9]+\.[0-9]+$')
        return meta['version']

    def test_local_readme_links(self):
        text = (ROOT / 'README.md').read_text(encoding='utf-8')
        for link in re.findall(r'\]\(([^)]+)\)', text):
            if link.startswith(('#', 'https://', 'http://', 'mailto:')):
                continue
            target = (ROOT / link.partition('#')[0]).resolve()
            self.assertTrue(target.is_relative_to(ROOT) and target.exists(), link)

    def test_readme_reviews(self):
        lines = (ROOT / 'README.md').read_text(encoding='utf-8').splitlines()
        for name in PACKAGES:
            with self.subTest(package=name):
                version = self.package_version(name)
                review = f'evaluations/{name}/{version}.md'
                self.assertTrue((ROOT / review).is_file(), review)
                identifier = f'`thitcc/hermes-skills/skills/{name}`'
                rows = [line for line in lines if line.startswith('|') and identifier in line]
                self.assertEqual(len(rows), 1, name)
                self.assertIn(f'](skills/{name}/)', rows[0])
                self.assertIn(f']({review})', rows[0])


if __name__ == '__main__':
    unittest.main()
