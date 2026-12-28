from pathlib import Path
import unittest
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2] / 'skills' / 'agent-skill-evaluation'


class Contract(unittest.TestCase):
    def test_reviewed_files(self):
        version = next(line.split(':', 1)[1].strip() for line in
                       (ROOT / 'SKILL.md').read_text().splitlines() if line.startswith('version:'))
        manifest = ROOT.parents[1] / 'evaluations' / ROOT.name / f'{version}.json'
        self.assertTrue(manifest.is_file(), 'Missing release manifest')
        actual = {}
        for path in ROOT.rglob('*'):
            self.assertFalse(path.is_symlink(), str(path))
            if path.is_file():
                actual[path.relative_to(ROOT).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
        self.assertEqual(actual, json.loads(manifest.read_text()))

    def test_unverified_legacy_leads(self):
        guide = (ROOT / 'references/ci-cd-skills.md').read_text().lower()
        self.assertIn('unverified leads', guide[:300])

    def test_guide_matches_supported_search(self):
        guide = (ROOT / 'references/discovery.md').read_text().lower()
        for retired in ('skills-sh', 'skills.sh', 'clawhub'):
            self.assertNotIn(retired, guide)
        self.assertIn('--source github', guide)
        self.assertIn('owner/repo/skills/slug', guide)

    def test_discovery_consent(self):
        body = (ROOT / 'SKILL.md').read_text()
        self.assertIn('before any external search', body)


if __name__ == '__main__':
    unittest.main()
