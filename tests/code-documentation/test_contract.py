from pathlib import Path
import hashlib
import json
import unittest

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / 'skills' / 'code-documentation'


class SourceDocumentation(unittest.TestCase):
    def test_reviewed_files(self):
        manifest = ROOT / 'evaluations/code-documentation/0.3.1.json'
        self.assertTrue(manifest.is_file(), 'missing public pilot manifest')
        expected = json.loads(manifest.read_text(encoding='utf-8'))
        actual = {p.relative_to(PACKAGE).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in PACKAGE.rglob('*') if p.is_file()}
        self.assertEqual(actual, expected)

    def test_shared_decision(self):
        example = ROOT / 'examples' / 'project-knowledge'
        note = 'docs/decisions/return-window.md'
        self.assertTrue((example / 'AGENTS.md').is_file(), 'missing local index')
        index = (example / 'AGENTS.md').read_text(encoding='utf-8')
        self.assertIn(f'({note})', index)
        self.assertIn('retry', index)
        body = (example / note).read_text(encoding='utf-8')
        for marker in ('DEV-07', 'DEV-11', 'DEV-15', '2026-06-01'):
            self.assertIn(marker, body)
            self.assertNotIn(marker, index)

    def test_optional_source_only(self):
        entry = PACKAGE / 'SKILL.md'
        self.assertTrue(entry.is_file(), 'missing source documentation pilot')
        text = entry.read_text(encoding='utf-8')
        for rule in ('only on request or under an applicable project rule',
                     'README files', 'Review:** no edits', 'Change documentation only',
                     'do not implement unrelated behavior', 'Proposals are not approvals'):
            self.assertIn(rule, text)


if __name__ == '__main__':
    unittest.main()
