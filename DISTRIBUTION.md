# Distribution

## GitHub
Source: https://github.com/thanhduy1706/interface-craft
Release: v2.0.0

## skills.sh ecosystem
Install through `npx skills add thanhduy1706/interface-craft --skill interface-craft`.
Verified: CLI discovery and isolated installation both succeeded; all six installed skill files match the local source. The live listing returned HTTP 200 and rendered the skill content:
https://skills.sh/thanhduy1706/interface-craft/interface-craft

## SkillsMP
The repository is public and uses standard SKILL.md metadata. Indexing and eligibility are controlled by SkillsMP. No indexed listing is asserted until verified.

## ClawHub
A separate authenticated ClawHub session is required. After signing in, use the current CLI's publish command from this repository:

```bash
clawhub skill publish ./skills/interface-craft --slug interface-craft --name "Interface Craft" --version 2.0.0 --categories creative,development --topics ui,design,frontend,accessibility
```

Older CLI versions may use `clawhub publish`; inspect `--help`. A publish receipt or pending scan is not public availability. Read back the resulting release before declaring success. Never commit registry credentials.
