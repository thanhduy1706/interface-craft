# Interface Craft

An evidence-first agent skill for fixing generic, AI-generated interfaces without replacing them with another template. Formerly **fix-ai-slop**, version **2.2.0**.

Audit hierarchy, task clarity, density, tokens, interaction states and accessibility. Choose a context-specific direction, make scoped changes, and verify real rendered results. Preserve working routes, authentication, analytics, real content and established brand identity.

## Install

```bash
npx skills add thanhduy1706/interface-craft --skill interface-craft
```

For Hermes or another SKILL.md-compatible agent, copy `skills/interface-craft/` into its configured skills directory. No dependencies, runtime scripts or credentials are required by this skill. Browser/test tooling belongs to the project being improved.

## Use

- “Use interface-craft to fix this landing page; preserve our brand and form behavior.”
- “Audit this dashboard only. Prioritize task friction; do not edit files.”
- “Dùng interface-craft sửa giao diện này cho bớt mùi AI, giữ brand và ít animation.”

Audit mode is read-only. Fix mode requires access to code. Screenshot-only reviews must not claim code changes or runtime verification. Conversational aliases are not registered slash commands.

## Contents

The skill bundles an audit rubric, context-sensitive repair patterns, a design contract template, source attribution and behavioral smoke-test scenarios. Version 2.1 adds intervention sizing, wireframes before styling, meaningful alternatives for major redesigns, design memory and content-evidence safeguards. It does not install third-party skill packages.

## Agent compatibility

Version 2.2.0 uses standard Agent Skills frontmatter and avoids provider-specific tools, hooks and runtime dependencies. It respects host instructions and permissions, resolves bundled files relative to the installed skill, and discloses missing capabilities instead of inventing verification.

Verified with `skills@1.10.1`: **79/79 CLI adapter targets** received equivalent skill content across 53 distinct project paths, with agent directories pre-created in an isolated sandbox. 78 targets were byte-identical; EVE reserialized YAML with equivalent parsed metadata and Markdown. These are installer/content checks, **not runtime certification of 79 agents**. Hosts without skill support can use the Markdown as manual task context; that is not native integration.

See [compatibility evidence and reproduction](COMPATIBILITY.md) and the [bundled capability guide](skills/interface-craft/references/agent-compatibility.md).

## Validation and limits

```bash
python scripts/validate.py
```

Structural validation is not a design benchmark. No claim is made that this release improves model performance by a measured amount or guarantees WCAG conformance. Validate the actual UI in its project environment.

## Distribution

The public GitHub repository is the source of truth. The standard layout supports skills CLI discovery. Directory indexing, ranking and moderation are controlled by each store; GitHub publication does not prove a store listing exists. See [distribution notes](DISTRIBUTION.md).

## Hallmark integration

Version 2.2 selectively adapts brand-source checks, redesign preservation inventories and contextual critique from [Nutlope/Hallmark](https://github.com/Nutlope/hallmark) at revision `04977e15f3dfd6ee4b74c887dac3eb52665d6c92`. The [bundled adaptation](skills/interface-craft/references/hallmark-informed.md) retains its MIT notice. No upstream scripts, hooks, theme catalog or runtime dependencies are included; Interface Craft keeps its scope gates and does not impose aesthetic ban lists.

## Attribution

Inspired by [Tony Lee’s article](https://tonylee.im/en/blog/12-free-skills-escape-ai-slop-design/), with additional accessible research from Creator Economy, TrilogyAI and an archived UX Collective article. The Medium and Reddit sources requested for 2.1 could not be substantively retrieved; no advice is attributed to them. This is an original workflow synthesis, not a mirror or endorsement of referenced packages. [Source routing and access limits](skills/interface-craft/references/source-and-routing.md) are bundled with the skill. MIT licensed.
