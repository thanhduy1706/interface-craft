"""Content regressions only; not agent behavior or rendered UI evaluation."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/tidyglyph'


class ResearchGuidanceTests(unittest.TestCase):
    def test_optional_companions(self):
        core = (SKILL / 'SKILL.md').read_text()
        routes = (SKILL / 'references/source-and-routing.md').read_text()
        for name in ('ui-ux-pro-max', 'design-taste-frontend', 'claude-design'):
            self.assertIn(name, core)
            self.assertIn(name, routes)
        for guard in ('guide-only', 'No companion', 'Audit stays read-only'):
            self.assertIn(guard, routes)

    def test_reference_pair_is_actionable_and_optional(self):
        core = (SKILL / 'SKILL.md').read_text()
        detail = (SKILL / 'references/deliberate-design.md').read_text()
        contract = (SKILL / 'templates/design-contract.md').read_text()
        self.assertIn('positive reference and an optional anti-reference', core)
        for phrase in ('keep / adapt / avoid', 'not a permanent ban list',
                       'reasoning level', 'does not authorize copying'):
            self.assertIn(phrase, detail)
        self.assertIn('Reference principles and contextual anti-targets (or N/A)', contract)


if __name__ == '__main__':
    unittest.main()