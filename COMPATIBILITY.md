# Compatibility evidence — 3.1.0

## What passed
- Offline repository checks: metadata regression, linked files, length, size and GitHub-token pattern checks. Not a comprehensive secret scan.
- `skills@1.10.1`: isolated local-source project copy installation to 79 adapter targets across 53 distinct paths, eleven bundled files each. Agent directories were pre-created; this does not mean those agents were installed.
- 78 adapter targets byte-identical to source. EVE reserialized YAML: parsed frontmatter and trimmed Markdown body equivalent, every other file byte-identical.

**Not tested:** model behavior inside each agent, native host loading/reloading, production UI improvement, accessibility conformance, or support for every AI product. The 79 targets are the pinned CLI's adapter set, not all existing AI agents. Several adapters share the same canonical directory.

## Reproduce
Prerequisites: Python, Node/npm, uv and network access for validation tools. These are contributor test dependencies, not dependencies of the skill.

From the repository root, choose a NEW isolated sandbox (replace `<sandbox>` with its absolute path). Create its project target parents from the checked-in matrix:

```bash
python -c 'import json,pathlib,sys; b=pathlib.Path(sys.argv[1]); [(b/r["project_path"]).parent.mkdir(parents=True,exist_ok=True) for r in json.load(open("tests/install-matrix.json"))["adapters"]]' <sandbox>
```

Run installation with the sandbox as the current directory; replace `<repo>` with the absolute repository path:

```bash
DISABLE_TELEMETRY=1 npx --yes skills@1.10.1 add <repo> --skill tidyglyph --agent '*' --yes --copy
```

Return to the repository root:

```bash
uv run --with pyyaml scripts/check-install.py <sandbox>
python scripts/validate.py
uv tool run --from 'git+https://github.com/agentskills/agentskills.git@83021e2be457a9b6679148719c1f6074f0ad975e#subdirectory=skills-ref' skills-ref validate skills/tidyglyph
```

The checker verifies source hashes against `tests/install-matrix.json`, all target file sets/content, and EVE's parsed metadata/body. CLI exit 0 is insufficient: it skips unavailable project directories. Do not create these directories in a real project merely to test compatibility.

For a new source revision, regenerate the source hashes deliberately, reinstall into a fresh sandbox, and repeat; do not reuse a passing report from different content. The adapter inventory is based on [the Skills CLI agent documentation](https://github.com/vercel-labs/skills/blob/main/docs/agents.md), captured with the pinned CLI check.

## Adapter matrix
Status below means content-preserving installation only. `exact` means all files byte-identical; `YAML equivalent` is the EVE exception above.

| CLI adapter ID | Project skill path | Content check |
| --- | --- | --- |
| `aider-desk` | `.aider-desk/skills/tidyglyph` | exact |
| `amp` | `.agents/skills/tidyglyph` | exact |
| `replit` | `.agents/skills/tidyglyph` | exact |
| `universal` | `.agents/skills/tidyglyph` | exact |
| `antigravity` | `.agents/skills/tidyglyph` | exact |
| `antigravity-cli` | `.agents/skills/tidyglyph` | exact |
| `astrbot` | `data/skills/tidyglyph` | exact |
| `autohand-code` | `.autohand/skills/tidyglyph` | exact |
| `augment` | `.augment/skills/tidyglyph` | exact |
| `bob` | `.bob/skills/tidyglyph` | exact |
| `claude-code` | `.claude/skills/tidyglyph` | exact |
| `openclaw` | `skills/tidyglyph` | exact |
| `cline` | `.agents/skills/tidyglyph` | exact |
| `codex` | `.agents/skills/tidyglyph` | exact |
| `dexto` | `.agents/skills/tidyglyph` | exact |
| `fx` | `.agents/skills/tidyglyph` | exact |
| `kimi-code-cli` | `.agents/skills/tidyglyph` | exact |
| `loaf` | `.agents/skills/tidyglyph` | exact |
| `pi` | `.agents/skills/tidyglyph` | exact |
| `sarvam-code` | `.agents/skills/tidyglyph` | exact |
| `warp` | `.agents/skills/tidyglyph` | exact |
| `zed` | `.agents/skills/tidyglyph` | exact |
| `codearts-agent` | `.codeartsdoer/skills/tidyglyph` | exact |
| `codebuddy` | `.codebuddy/skills/tidyglyph` | exact |
| `codemaker` | `.codemaker/skills/tidyglyph` | exact |
| `codestudio` | `.codestudio/skills/tidyglyph` | exact |
| `command-code` | `.commandcode/skills/tidyglyph` | exact |
| `continue` | `.continue/skills/tidyglyph` | exact |
| `cortex` | `.cortex/skills/tidyglyph` | exact |
| `crush` | `.crush/skills/tidyglyph` | exact |
| `cursor` | `.agents/skills/tidyglyph` | exact |
| `deepagents` | `.agents/skills/tidyglyph` | exact |
| `devin` | `.devin/skills/tidyglyph` | exact |
| `droid` | `.agents/skills/tidyglyph` | exact |
| `eve` | `agent/skills/tidyglyph` | YAML equivalent |
| `firebender` | `.agents/skills/tidyglyph` | exact |
| `forgecode` | `.forge/skills/tidyglyph` | exact |
| `gemini-cli` | `.agents/skills/tidyglyph` | exact |
| `github-copilot` | `.agents/skills/tidyglyph` | exact |
| `goose` | `.goose/skills/tidyglyph` | exact |
| `grok` | `.grok/skills/tidyglyph` | exact |
| `hermes-agent` | `.hermes/skills/tidyglyph` | exact |
| `inference-sh` | `.inferencesh/skills/tidyglyph` | exact |
| `jazz` | `.jazz/skills/tidyglyph` | exact |
| `junie` | `.junie/skills/tidyglyph` | exact |
| `iflow-cli` | `.iflow/skills/tidyglyph` | exact |
| `kilo` | `.agents/skills/tidyglyph` | exact |
| `kimchi` | `.kimchi/skills/tidyglyph` | exact |
| `kiro-cli` | `.kiro/skills/tidyglyph` | exact |
| `kode` | `.kode/skills/tidyglyph` | exact |
| `lingma` | `.lingma/skills/tidyglyph` | exact |
| `mcpjam` | `.mcpjam/skills/tidyglyph` | exact |
| `minimax-code` | `.minimax/skills/tidyglyph` | exact |
| `mistral-vibe` | `.vibe/skills/tidyglyph` | exact |
| `moxby` | `.moxby/skills/tidyglyph` | exact |
| `mux` | `.mux/skills/tidyglyph` | exact |
| `opencode` | `.agents/skills/tidyglyph` | exact |
| `openhands` | `.openhands/skills/tidyglyph` | exact |
| `ona` | `.ona/skills/tidyglyph` | exact |
| `posit-assistant` | `.posit/assistant/skills/tidyglyph` | exact |
| `qoder` | `.qoder/skills/tidyglyph` | exact |
| `qoder-cn` | `.qoder/skills/tidyglyph` | exact |
| `qwen-code` | `.qwen/skills/tidyglyph` | exact |
| `reasonix` | `.reasonix/skills/tidyglyph` | exact |
| `rovodev` | `.rovodev/skills/tidyglyph` | exact |
| `roo` | `.roo/skills/tidyglyph` | exact |
| `tabnine-cli` | `.tabnine/agent/skills/tidyglyph` | exact |
| `terramind` | `.terramind/skills/tidyglyph` | exact |
| `tinycloud` | `.tinycloud/skills/tidyglyph` | exact |
| `trae` | `.trae/skills/tidyglyph` | exact |
| `trae-cn` | `.trae/skills/tidyglyph` | exact |
| `windsurf` | `.windsurf/skills/tidyglyph` | exact |
| `zcode` | `.zcode/skills/tidyglyph` | exact |
| `zencoder` | `.zencoder/skills/tidyglyph` | exact |
| `zenflow` | `.zencoder/skills/tidyglyph` | exact |
| `neovate` | `.neovate/skills/tidyglyph` | exact |
| `pochi` | `.pochi/skills/tidyglyph` | exact |
| `promptscript` | `.agents/skills/tidyglyph` | exact |
| `adal` | `.adal/skills/tidyglyph` | exact |