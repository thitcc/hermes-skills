from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2] / 'skills' / 'agent-skill-evaluation'


class Contract(unittest.TestCase):
    def test_unverified_legacy_leads(self):
        guide = (ROOT / 'references/ci-cd-skills.md').read_text().lower()
        self.assertIn('unverified leads', guide[:300])

    def test_discovery_consent(self):
        body = (ROOT / 'SKILL.md').read_text()
        self.assertIn('before any external search', body)


if __name__ == '__main__':
    unittest.main()
