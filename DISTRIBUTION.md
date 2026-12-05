# Distribution

## GitHub
Source: https://github.com/thanhduy1706/interface-craft
Release: v2.1.2 (see GitHub Releases for publication status).

## skills.sh ecosystem
Install through `npx skills add thanhduy1706/interface-craft --skill interface-craft`.
Historical v2.0.0 check: CLI discovery and isolated installation succeeded; all six then-bundled files matched the source. The listing returned HTTP 200 and rendered the skill content at that time. For v2.1.2's eight-file adapter content checks, see [COMPATIBILITY.md](COMPATIBILITY.md). Index freshness is not guaranteed:
https://skills.sh/thanhduy1706/interface-craft/interface-craft

## SkillsMP
The repository is public and uses standard SKILL.md metadata. Indexing and eligibility are controlled by SkillsMP. No indexed listing is asserted until verified.

## ClawHub
A separate authenticated ClawHub session is required. After signing in, use the current CLI's publish command from this repository:

```bash
clawhub skill publish ./skills/interface-craft --slug interface-craft --name "Interface Craft" --version 2.1.2 --categories creative,development --topics ui,design,frontend,accessibility
```

Older CLI versions may use `clawhub publish`; inspect `--help`. A publish receipt or pending scan is not public availability. Read back the resulting release before declaring success. Never commit registry credentials.
