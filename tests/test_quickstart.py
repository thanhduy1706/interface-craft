"""Quick-start link contract; not an agent execution test."""
from pathlib import Path
import subprocess
import sys
import unittest
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


class QuickstartTests(unittest.TestCase):
    def test_cursor_prompt_round_trip(self):
        self.assertTrue((ROOT / "scripts/build_quickstart.py").is_file(),
                        "Missing quick-start link builder")
        from build_quickstart import prompt_url
        prompt = "Fix UI & preserve brand.\nGiữ nội dung + chức năng? #scope"
        url = prompt_url(prompt)
        parsed = urlparse(url)
        self.assertEqual((parsed.scheme, parsed.netloc, parsed.path),
                         ("https", "cursor.com", "/link/prompt"))
        self.assertEqual(parse_qs(parsed.query), {"text": [prompt]})

    def test_rejects_oversize_link(self):
        from build_quickstart import prompt_url
        with self.assertRaises(ValueError):
            prompt_url("x" * 10000)

    def test_readme_button_matches_canonical_prompt(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/build_quickstart.py"), "--check"],
            cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
