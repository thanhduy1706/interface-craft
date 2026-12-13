# Quick start

## 1. Install once in your UI project

You need Node.js/npm and a coding agent with access to your frontend source. Open a terminal in the project root. These commands use a pinned installer and published skill tag, install project-locally, and copy the whole skill bundle. They do not start an AI model or fix the UI themselves. Review existing skill files before replacing an installation; commit/back up local customizations first.

**Cursor**

```bash
npx --yes skills@1.10.1 add thanhduy1706/interface-craft@v2.2.0 --skill interface-craft --agent cursor --yes --copy
```

**Claude Code**

```bash
npx --yes skills@1.10.1 add thanhduy1706/interface-craft@v2.2.0 --skill interface-craft --agent claude-code --yes --copy
```

**Codex**

```bash
npx --yes skills@1.10.1 add thanhduy1706/interface-craft@v2.2.0 --skill interface-craft --agent codex --yes --copy
```

**Another agent:** use the interactive selector:

```bash
npx --yes skills@1.10.1 add thanhduy1706/interface-craft@v2.2.0 --skill interface-craft
```

Do not use `--global` unless you intend to install outside this project. Installer network access is required; the skill itself has no runtime dependencies or credentials. Your agent may still need its own account/model setup.

## 2. Start a fix

**Cursor:** open the correct project first, then click **Fix AI slop in Cursor** in the [README](../README.md#start-here). The HTTPS link opens Cursor's official prompt landing page, which can offer browser/app handling depending on your setup. Review the prefilled text and confirm/send it in the intended project. The link neither selects a local repository nor executes automatically. A browser hand-off, OS confirmation, workspace choice or agent permission prompt may still be required.

**Any other agent, or if the button cannot open your editor:** paste the [full fix prompt](prompts/fix-ai-slop.txt) into its chat. For a shorter start:

```text
Use interface-craft to fix the three highest-impact UI issues on the main screen.
If interface-craft is unavailable, stop and ask me to install it.
Preserve brand, content and behavior. Make scoped local changes, then report actual checks and anything blocked.
```

A click prepares the task; the coding agent performs the edits after your confirmation. This is not a hosted UI transformer, credential-free model service or automatic deploy button. The prompt stops if the skill is unavailable instead of pretending it was loaded.

## Troubleshooting

| Problem | Next step |
| --- | --- |
| `npx` not found | Install Node.js/npm using its official instructions, then reopen the terminal. No `curl \| sh` is required here. |
| Agent cannot find the skill | Confirm you installed in this project's root, selected the right agent, and copied all references/templates. Refresh or reopen the agent session if necessary. |
| CLI says success but skill files are missing | Check the agent's configured project skills directory. Create the parent directory if absent, then retry; inspect the files rather than relying only on the CLI exit code. |
| Browser button opens a web page, not the project | Use the page's supported app hand-off if available, or paste the prompt manually in your open project. |
| Several screens look equally likely | Name the route/component to fix before sending. The prompt asks instead of choosing a broad redesign. |
| No browser/test access | The agent should report static edits separately from unexecuted visual/runtime checks. |

## Maintainer checks

```bash
python3 scripts/build_quickstart.py --check
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 scripts/validate.py
```

The canonical button prompt is `docs/prompts/fix-ai-slop.txt`. To regenerate its URL, run `python3 scripts/build_quickstart.py` and replace the README reference target. URL encoding, maximum URL length and prompt parity have offline tests. The desktop/app hand-off and a real agent's fix still require an end-to-end test in a configured client; installer checks are not that test.

Official link specification: <https://cursor.com/docs/reference/deeplinks>. The documentation states prompts are prefilled and require review/confirmation; deeplinks never trigger automatic execution. No undocumented provider link or registered slash command is claimed.
