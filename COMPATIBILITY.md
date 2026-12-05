# Compatibility evidence — 2.1.2

## What passed
- Official Agent Skills `skills-ref validate`: package format accepted.
- Offline repository checks: metadata regression, linked files, length, size and GitHub-token pattern checks. Not a comprehensive secret scan.
- `skills@1.10.1`: isolated local-source project copy installation to 79 adapter targets across 53 distinct paths, eight bundled files each. Agent directories were pre-created; this does not mean those agents were installed.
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
DISABLE_TELEMETRY=1 npx --yes skills@1.10.1 add <repo> --skill interface-craft --agent '*' --yes --copy
```

Return to the repository root:

```bash
uv run --with pyyaml scripts/check-install.py <sandbox>
python scripts/validate.py
uv tool run --from 'git+https://github.com/agentskills/agentskills.git@83021e2be457a9b6679148719c1f6074f0ad975e#subdirectory=skills-ref' skills-ref validate skills/interface-craft
```

The checker verifies source hashes against `tests/install-matrix.json`, all target file sets/content, and EVE's parsed metadata/body. CLI exit 0 is insufficient: it skips unavailable project directories. Do not create these directories in a real project merely to test compatibility.

For a new source revision, regenerate the source hashes deliberately, reinstall into a fresh sandbox, and repeat; do not reuse a passing report from different content. The adapter inventory is based on [the Skills CLI agent documentation](https://github.com/vercel-labs/skills/blob/main/docs/agents.md), captured with the pinned CLI check.

## Adapter matrix
Status below means content-preserving installation only. `exact` means all files byte-identical; `YAML equivalent` is the EVE exception above.

| CLI adapter ID | Project skill path | Content check |
| --- | --- | --- |
| `aider-desk` | `.aider-desk/skills/interface-craft` | exact |
| `amp` | `.agents/skills/interface-craft` | exact |
| `replit` | `.agents/skills/interface-craft` | exact |
| `universal` | `.agents/skills/interface-craft` | exact |
| `antigravity` | `.agents/skills/interface-craft` | exact |
| `antigravity-cli` | `.agents/skills/interface-craft` | exact |
| `astrbot` | `data/skills/interface-craft` | exact |
| `autohand-code` | `.autohand/skills/interface-craft` | exact |
| `augment` | `.augment/skills/interface-craft` | exact |
| `bob` | `.bob/skills/interface-craft` | exact |
| `claude-code` | `.claude/skills/interface-craft` | exact |
| `openclaw` | `skills/interface-craft` | exact |
| `cline` | `.agents/skills/interface-craft` | exact |
| `codex` | `.agents/skills/interface-craft` | exact |
| `dexto` | `.agents/skills/interface-craft` | exact |
| `fx` | `.agents/skills/interface-craft` | exact |
| `kimi-code-cli` | `.agents/skills/interface-craft` | exact |
| `loaf` | `.agents/skills/interface-craft` | exact |
| `pi` | `.agents/skills/interface-craft` | exact |
| `sarvam-code` | `.agents/skills/interface-craft` | exact |
| `warp` | `.agents/skills/interface-craft` | exact |
| `zed` | `.agents/skills/interface-craft` | exact |
| `codearts-agent` | `.codeartsdoer/skills/interface-craft` | exact |
| `codebuddy` | `.codebuddy/skills/interface-craft` | exact |
| `codemaker` | `.codemaker/skills/interface-craft` | exact |
| `codestudio` | `.codestudio/skills/interface-craft` | exact |
| `command-code` | `.commandcode/skills/interface-craft` | exact |
| `continue` | `.continue/skills/interface-craft` | exact |
| `cortex` | `.cortex/skills/interface-craft` | exact |
| `crush` | `.crush/skills/interface-craft` | exact |
| `cursor` | `.agents/skills/interface-craft` | exact |
| `deepagents` | `.agents/skills/interface-craft` | exact |
| `devin` | `.devin/skills/interface-craft` | exact |
| `droid` | `.agents/skills/interface-craft` | exact |
| `eve` | `agent/skills/interface-craft` | YAML equivalent |
| `firebender` | `.agents/skills/interface-craft` | exact |
| `forgecode` | `.forge/skills/interface-craft` | exact |
| `gemini-cli` | `.agents/skills/interface-craft` | exact |
| `github-copilot` | `.agents/skills/interface-craft` | exact |
| `goose` | `.goose/skills/interface-craft` | exact |
| `grok` | `.grok/skills/interface-craft` | exact |
| `hermes-agent` | `.hermes/skills/interface-craft` | exact |
| `inference-sh` | `.inferencesh/skills/interface-craft` | exact |
| `jazz` | `.jazz/skills/interface-craft` | exact |
| `junie` | `.junie/skills/interface-craft` | exact |
| `iflow-cli` | `.iflow/skills/interface-craft` | exact |
| `kilo` | `.agents/skills/interface-craft` | exact |
| `kimchi` | `.kimchi/skills/interface-craft` | exact |
| `kiro-cli` | `.kiro/skills/interface-craft` | exact |
| `kode` | `.kode/skills/interface-craft` | exact |
| `lingma` | `.lingma/skills/interface-craft` | exact |
| `mcpjam` | `.mcpjam/skills/interface-craft` | exact |
| `minimax-code` | `.minimax/skills/interface-craft` | exact |
| `mistral-vibe` | `.vibe/skills/interface-craft` | exact |
| `moxby` | `.moxby/skills/interface-craft` | exact |
| `mux` | `.mux/skills/interface-craft` | exact |
| `opencode` | `.agents/skills/interface-craft` | exact |
| `openhands` | `.openhands/skills/interface-craft` | exact |
| `ona` | `.ona/skills/interface-craft` | exact |
| `posit-assistant` | `.posit/assistant/skills/interface-craft` | exact |
| `qoder` | `.qoder/skills/interface-craft` | exact |
| `qoder-cn` | `.qoder/skills/interface-craft` | exact |
| `qwen-code` | `.qwen/skills/interface-craft` | exact |
| `reasonix` | `.reasonix/skills/interface-craft` | exact |
| `rovodev` | `.rovodev/skills/interface-craft` | exact |
| `roo` | `.roo/skills/interface-craft` | exact |
| `tabnine-cli` | `.tabnine/agent/skills/interface-craft` | exact |
| `terramind` | `.terramind/skills/interface-craft` | exact |
| `tinycloud` | `.tinycloud/skills/interface-craft` | exact |
| `trae` | `.trae/skills/interface-craft` | exact |
| `trae-cn` | `.trae/skills/interface-craft` | exact |
| `windsurf` | `.windsurf/skills/interface-craft` | exact |
| `zcode` | `.zcode/skills/interface-craft` | exact |
| `zencoder` | `.zencoder/skills/interface-craft` | exact |
| `zenflow` | `.zencoder/skills/interface-craft` | exact |
| `neovate` | `.neovate/skills/interface-craft` | exact |
| `pochi` | `.pochi/skills/interface-craft` | exact |
| `promptscript` | `.agents/skills/interface-craft` | exact |
| `adal` | `.adal/skills/interface-craft` | exact |
