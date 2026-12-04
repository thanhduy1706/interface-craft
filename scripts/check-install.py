"""Check actual installer output, not CLI success text.
Run: uv run --with pyyaml scripts/check-install.py /path/to/isolated-project
Install with skills@1.10.1 after creating adapter project directories there.
This is an installer/content check, not an agent runtime test.
"""
import hashlib
import json
from pathlib import Path
import sys
import yaml

root = Path(__file__).resolve().parents[1]
source = root / "skills/interface-craft"
sandbox = Path(sys.argv[1]).resolve()
matrix = json.loads((root / "tests/install-matrix.json").read_text())

def hashes(directory):
    return {str(p.relative_to(directory)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in directory.rglob("*") if p.is_file()}

def parts(path):
    _, front, body = path.read_text().split("---", 2)
    return yaml.safe_load(front), body.strip()

expected = hashes(source)
assert expected == matrix["files"], "Matrix source hashes are stale"
exact = equivalent = 0
for row in matrix["adapters"]:
    target = sandbox / row["project_path"]
    actual = hashes(target)
    same = actual == expected
    semantic = same or (
        row["agent"] == "eve" and set(actual) == set(expected)
        and parts(source / "SKILL.md") == parts(target / "SKILL.md")
        and all(actual[f] == expected[f] for f in expected if f != "SKILL.md")
    )
    assert semantic, f"Missing or changed installer output: {row['agent']} ({target})"
    exact += same
    equivalent += semantic
assert equivalent == len(matrix["adapters"]) == 79
print(f"PASS: {equivalent}/79 content-equivalent; {exact} byte-identical; "
      f"{equivalent-exact} equivalent EVE YAML rewrite; {len(expected)} files per target. "
      "No agent runtime tested.")
