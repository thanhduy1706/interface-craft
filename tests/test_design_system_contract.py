"""Structural regressions only: these checks do not execute a UI or agent."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/interface-craft'


class DesignSystemContractTests(unittest.TestCase):
    def test_workflow_routes_to_bundled_reference(self):
        core = (SKILL / 'SKILL.md').read_text()
        ref = 'references/design-system-standardization.md'
        self.assertIn(ref, core)
        self.assertTrue((SKILL / ref).is_file())
        self.assertIn('shared-token edit requires an authorized scope', core)

    def test_official_provenance_and_scope_guards(self):
        text = (SKILL / 'references/design-system-standardization.md').read_text()
        for url in (
            'https://ant.design/docs/react/customize-theme/',
            'https://ant.design/docs/spec/values/',
            'https://mui.com/material-ui/customization/theming/',
            'https://mui.com/material-ui/customization/theme-components/',
            'https://mui.com/material-ui/customization/breakpoints/',
            'https://carbondesignsystem.com/guidelines/accessibility/overview/',
        ):
            self.assertIn(url, text)
        for phrase in ('installed library version', 'blast radius', 'focus-visible',
                       'both sides', 'read-only', 'not observed rendering'):
            self.assertIn(phrase, text)

    def test_template_and_scenarios_cover_added_contract(self):
        template = (SKILL / 'templates/design-contract.md').read_text()
        for phrase in ('owner files', 'variants', 'states', 'Breakpoint', 'blast radius'):
            self.assertIn(phrase, template)
        scenarios = (SKILL / 'references/smoke-tests.md').read_text()
        section = scenarios.split('## Design-system regression scenarios\n')[1].split('\n## ')[0]
        self.assertEqual(len(re.findall(r'^- \*\*', section, re.M)), 5)


if __name__ == '__main__':
    unittest.main()
