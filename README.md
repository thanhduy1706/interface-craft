# Interface Craft

**Fix generic AI-generated UI. Keep the brand, content and behavior that already work.**

An evidence-first design skill for coding agents: diagnose the screen, choose the smallest useful intervention, make scoped changes, and check the result. For landing pages, dashboards and product interfaces—not another mandatory visual style.

[![Release](https://img.shields.io/github/v/release/thanhduy1706/interface-craft?label=release)](https://github.com/thanhduy1706/interface-craft/releases/latest) [![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

[Install](#install) · [Try it](#try-it) · [How it works](#how-it-works) · [Compatibility](#agent-compatibility) · [Sources](#sources-and-license)

## Install

With Node.js/npm available, run:

```bash
npx skills add thanhduy1706/interface-craft --skill interface-craft
```

Select your agent in the installer. To pin the tested skill release:

```bash
npx skills add thanhduy1706/interface-craft@v2.2.0 --skill interface-craft
```

[View on skills.sh](https://skills.sh/thanhduy1706/interface-craft/interface-craft) · [Release notes](CHANGELOG.md)

**Manual install:** copy [`skills/interface-craft/`](skills/interface-craft/) into your agent's configured skills directory, including its references and template. Hosts without skill support can use the Markdown as manual task context; that is not native integration.

The skill itself needs no credentials, runtime scripts or dependencies. The CLI installer needs Node.js/npm; browser and test tools belong to the project being improved.

## Try it

Open your UI project in a skill-capable coding agent, then use a prompt like these:

### Fix a screen

```text
Use interface-craft to improve this landing page.
Preserve our brand, copy, routes and form behavior.
Fix the three highest-impact issues, then report what you actually checked.
```

### Review without edits

```text
Use interface-craft to audit this dashboard. Do not edit or create files.
Prioritize task clarity, hierarchy and accessibility.
For each finding, give the evidence, user impact and acceptance check.
```

### Polish in Vietnamese

```text
Dùng interface-craft sửa giao diện này cho bớt mùi AI.
Giữ brand, nội dung và chức năng; ưu tiên bố cục rõ, ít animation.
Chỉ sửa trong scope đã nêu và báo rõ những gì chưa kiểm tra được.
```

These are natural-language prompts, not registered slash commands. Fixes need code access; a screenshot alone supports visible observations, not runtime claims.

## How it works

**Observe → prioritize → set direction → repair → verify**

| Step | What the skill asks the agent to do |
| --- | --- |
| Observe | Inspect project guidance, components, tokens and available rendered evidence. Label source-only findings. |
| Prioritize | Select up to five concrete issues by user impact, rather than restyling everything. |
| Set direction | Reuse the brand and design system. Explore alternatives only when a major redesign needs them. |
| Repair | Fix hierarchy, grouping, typography, states and responsive details within the authorized scope. |
| Verify | Run available project checks and inspect affected screens. Name blocked checks instead of claiming they passed. |

### Practical choices, not aesthetic bans

| Situation | Intended response |
| --- | --- |
| Every section looks like the same card | Reconsider grouping and information order before changing colors. |
| A dashboard is dense but useful | Improve scanning and hierarchy; do not remove essential information just to add whitespace. |
| An established brand uses purple or Inter | Preserve justified brand choices. Neither is automatically a defect. |
| The user asks for polish | Tighten existing components, not an unsolicited full redesign. |
| The browser or test runner is unavailable | Separate static findings from unexecuted visual and interaction checks. |

Audit mode is read-only. Styling work does not authorize deployment, service restarts, dependency installation or changes to authentication, data contracts or analytics. Existing claims and real content are preserved; new testimonials, metrics and customer logos must not be invented.

## What's included

- **[Audit rubric](skills/interface-craft/references/audit-rubric.md)** — evidence, impact and acceptance checks.
- **[Repair patterns](skills/interface-craft/references/repair-patterns.md)** — context-sensitive corrections, not a theme preset.
- **[Deliberate design](skills/interface-craft/references/deliberate-design.md)** — intervention sizing, flow-first thinking and meaningful alternatives.
- **[Hallmark-informed checks](skills/interface-craft/references/hallmark-informed.md)** — brand-source verification and redesign preservation.
- **[Design contract](skills/interface-craft/templates/design-contract.md)** — a compact template for nontrivial changes.
- **[Scenario expectations](skills/interface-craft/references/smoke-tests.md)** — reusable behavioral review cases, not benchmark results.

## Agent compatibility

Plain Agent Skills instructions, with no provider-specific hooks or required plugins. The skill follows host permissions and describes fallbacks for missing capabilities.

**v2.2.0 verification:** `skills@1.10.1` installed equivalent content for **79/79 CLI adapter targets**, across 53 distinct project paths in an isolated sandbox with parent directories pre-created. Each target received nine files; 78 targets were byte-identical, while EVE reserialized equivalent YAML. Installation from the published tag was also checked for Claude Code.

These are **installer/content checks—not runtime certification of 79 agents**. See [reproduction and evidence](COMPATIBILITY.md) and the [capability guide](skills/interface-craft/references/agent-compatibility.md).

## Validation

```bash
python3 scripts/validate.py
```

Structural checks are not a UI quality benchmark or proof of WCAG conformance. Verify the actual interface in its project environment. No measured performance improvement is claimed.

## Share a result or contribute

Useful reports include the screen's purpose, relevant code or permitted screenshots, the prompt used, the agent/model, and what changed—or failed to change. Remove secrets and private user data before sharing.

[Report an issue or share a result](https://github.com/thanhduy1706/interface-craft/issues) · [Distribution status](DISTRIBUTION.md)

## Sources and license

Created by **[thanhduy1706](https://github.com/thanhduy1706)**. Formerly `fix-ai-slop`. Original material is [MIT licensed](LICENSE).

Inspired by [Tony Lee's article](https://tonylee.im/en/blog/12-free-skills-escape-ai-slop-design/), with accessible research from Creator Economy, TrilogyAI and an archived UX Collective article. This is a workflow synthesis, not a mirror or endorsement of those packages. See [source routing and access limits](skills/interface-craft/references/source-and-routing.md); no advice is attributed to unavailable Medium or Reddit sources.

v2.2 selectively adapts brand-evidence, redesign-preservation and contextual-critique guidance from [Nutlope/Hallmark](https://github.com/Nutlope/hallmark), pinned at `04977e15f3dfd6ee4b74c887dac3eb52665d6c92`. The [bundled adaptation](skills/interface-craft/references/hallmark-informed.md) retains its MIT notice. No Hallmark scripts, hooks, theme catalog or runtime dependencies are included.
