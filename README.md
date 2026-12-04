# Interface Craft

An evidence-first agent skill for fixing generic, AI-generated interfaces without replacing them with another template. Formerly **fix-ai-slop**, version **2.0.0**.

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

The skill bundles an audit rubric, context-sensitive repair patterns, a design contract template, source attribution and behavioral smoke-test scenarios. It does not install the twelve packages discussed in the source article.

## Validation and limits

```bash
python scripts/validate.py
```

Structural validation is not a design benchmark. No claim is made that this release improves model performance by a measured amount or guarantees WCAG conformance. Validate the actual UI in its project environment.

## Distribution

The public GitHub repository is the source of truth. The standard layout supports skills CLI discovery. Directory indexing, ranking and moderation are controlled by each store; GitHub publication does not prove a store listing exists. See [distribution notes](DISTRIBUTION.md).

## Attribution

Inspired by [Tony Lee’s article](https://tonylee.im/en/blog/12-free-skills-escape-ai-slop-design/). This is an original workflow synthesis, not a mirror or endorsement of its referenced packages. Full source routing is bundled with the skill. MIT licensed.
