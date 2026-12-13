"""Offline structural checks; not a behavioral or visual benchmark."""
from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
skill = root / "skills/interface-craft"
text = (skill / "SKILL.md").read_text()
assert text.startswith("---\n")
front = text.split("---", 2)[1]
assert re.search(r"^name: interface-craft$", front, re.M)
assert re.search(r"^description: .+", front, re.M)
assert re.search(r"^license: MIT$", front, re.M)
assert re.search(r"^metadata:$", front, re.M)
assert re.search(r'^  version: "2\.3\.0"$', front, re.M)
assert re.search(r"^  author: thanhduy1706$", front, re.M)
assert not re.search(r"^(version|author):", front, re.M)
assert len(text.splitlines()) < 500
for target in set(re.findall(r"(?:references|templates)/[a-zA-Z0-9_.-]+\.md", text)):
    assert (skill / target).is_file(), target
for path in root.rglob("*"):
    if path.is_file() and ".git" not in path.parts:
        assert path.stat().st_size < 256 * 1024, path
        assert not re.search(rb"gh[pousr]_[A-Za-z0-9]{30,}", path.read_bytes()), path
print("PASS: metadata, naming, referenced files, length, file sizes, GitHub-token pattern check")
