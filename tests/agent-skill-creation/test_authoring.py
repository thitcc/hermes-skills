"""Black-box checks for the approved local authoring helpers."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2] / 'skills' / 'agent-skill-creation'


class Authoring(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)

    def cli(self, name, *args):
        return subprocess.run([sys.executable, '-B', ROOT / 'scripts' / (name + '.py'), *args],
                              text=True, capture_output=True, cwd=self.work, timeout=10)

    def test_minimal_draft_and_exclusive_destination(self):
        dest = self.work / 'example-skill'
        result = self.cli('scaffold', dest)
        self.assertTrue(dest.is_dir(), 'Missing draft')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([f.name for f in dest.iterdir()], ['SKILL.md'])
        f = dest / 'SKILL.md'
        self.assertIn('## When Not to Use', f.read_text())
        f.write_text('existing')
        self.assertNotEqual(self.cli('scaffold', dest).returncode, 0)
        self.assertEqual(f.read_text(), 'existing')
        for name in ('Bad Name', 'foo_bar', 'con', 'foo--bar'):
            self.assertNotEqual(self.cli('scaffold', self.work / name).returncode, 0)

    def test_validation(self):
        dest = self.work / 'short-skill'
        self.assertEqual(self.cli('scaffold', dest).returncode, 0)
        self.assertIn('placeholder', self.cli('validate', dest).stdout)
        entry = dest / 'SKILL.md'
        valid = """---
name: short-skill
description: Use when drafting a note.
version: 1.0.0
author: Test
license: MIT
metadata:
  hermes:
    tags: [notes]
---
## When to Use
Draft a note.
## When Not to Use
Not for note translation.
## Workflow
Draft one sentence. Verify the length.
"""
        entry.write_text(valid)
        self.assertEqual(self.cli('validate', dest).returncode, 0)
        for bad in [valid.replace('short-skill','other'),valid.replace('## When Not to Use','Avoid'),
                    valid + '`references/missing.md`',valid + '`scripts/../bad.py`',
                    valid.replace('1.0.0','next'),valid.replace('Use when','X' * 61), '---\n[]\n---\n']:
            entry.write_text(bad)
            self.assertEqual(self.cli('validate', dest).returncode, 1, bad)
        entry.write_text(valid)
        (dest / 'references').mkdir()
        self.assertNotEqual(self.cli('validate', dest).returncode, 0)
        (dest / 'references' / 'secret.md').symlink_to(entry)
        self.assertIn('symlink', self.cli('validate', dest).stdout)

    def test_selected_context_only(self):
        dest = self.work / 'sample'
        (dest / 'references').mkdir(parents=True)
        (dest / 'SKILL.md').write_text('Use `references/a.md` for A.')
        (dest / 'references/a.md').write_text('abcd')
        (dest / 'references/b.md').write_text('never read')
        first = self.cli('analyze-context', dest, 'references/a.md', 'references/a.md')
        self.assertEqual(first.returncode, 0, first.stderr)
        report = json.loads(first.stdout)
        self.assertEqual(report['selected_chars'], len('Use `references/a.md` for A.') + 4)
        self.assertEqual(report['loaded'], ['SKILL.md','references/a.md'])
        for unsafe in ['../secret','references/b.md', '/etc/hosts']:
            self.assertNotEqual(self.cli('analyze-context', dest, unsafe).returncode, 0)
        (dest / 'references/a.md').unlink()
        (dest / 'references/a.md').symlink_to(dest / 'SKILL.md')
        self.assertNotEqual(self.cli('analyze-context', dest, 'references/a.md').returncode, 0)

    def test_safety_before_build(self):
        text = (ROOT / 'SKILL.md').read_text()
        self.assertLess(text.index('`references/security.md`'), text.index('1. **Need.**'))

    def test_draft_metadata_and_fenced_examples(self):
        dest = self.work / 'example-skill'
        self.cli('scaffold', dest)
        self.assertIn('draft metadata', self.cli('validate', dest).stdout)
        original = (ROOT / 'SKILL.md').read_text()
        (dest / 'SKILL.md').write_text('---\ninvalid: [\n---\n')
        self.assertIn('issues', json.loads(self.cli('validate', dest).stdout))
        (dest / 'SKILL.md').write_text(original + '\n```text\n`references/example-only.md`\n```\n')
        self.assertNotIn('example-only', self.cli('validate', dest).stdout)


if __name__ == '__main__':
    unittest.main()
