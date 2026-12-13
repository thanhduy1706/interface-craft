"""Build documented Cursor prompt links; never invoke an agent or installer."""
from pathlib import Path
import argparse
import re
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parents[1]


def prompt_url(prompt):
    url = "https://cursor.com/link/prompt?" + urlencode({"text": prompt})
    if len(url) > 10000:
        raise ValueError("Cursor deeplink exceeds the documented 10,000-character limit")
    return url


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    url = prompt_url((ROOT / "docs/prompts/fix-ai-slop.txt").read_text().strip())
    if args.check:
        readme = (ROOT / "README.md").read_text()
        targets = re.findall(r"^\[cursor-fix\]: (\S+)$", readme, re.M)
        if targets != [url]:
            raise SystemExit("README cursor-fix target differs from canonical prompt; regenerate it")
        print("PASS: README Cursor link matches the canonical prompt and length limit")
    else:
        print(url)
