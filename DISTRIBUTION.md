# Distribution

## GitHub
Source: https://github.com/thanhduy1706/tidyglyph
Release: v3.0.0 (see GitHub Releases for publication status).

## skills.sh ecosystem
Install through `npx skills add thanhduy1706/tidyglyph --skill tidyglyph`.
Historical listing under the former name, checked on 2026-12-05: the [listing](https://skills.sh/thanhduy1706/interface-craft/interface-craft) returned HTTP 200 with the skill name, installation command and skill content. Its displayed content still contained an older audit-mode sentence, so this does not establish that it has indexed v2.2.0 in full. For v3.0.0's ten-file adapter content checks, see [COMPATIBILITY.md](COMPATIBILITY.md).

The listing displayed 1 install at that check; this is a directory counter, not a verified count of active users. The [official directory documentation](https://skills.sh/docs) says ranking uses aggregated CLI install telemetry. Do not manufacture installs or repeatedly reinstall to inflate ranking.

The listing also showed a [Snyk warning](https://skills.sh/thanhduy1706/interface-craft/interface-craft/security/snyk) dated 2026-12-04: W011, third-party content exposure / indirect prompt-injection risk while inspecting a user's interface. The audit labels its overall risk MEDIUM while its analysis describes the exposure as low risk (0.10). The skill instructs agents to treat external references as data and obey host permissions; that does not make the scanner warning resolved or guarantee immunity. Do not advertise an all-clear security badge.

## SkillsMP
The repository is public and uses standard SKILL.md metadata. Indexing and eligibility are controlled by SkillsMP. No indexed listing is asserted until verified.

## ClawHub
A separate authenticated ClawHub session is required. After signing in, use the current CLI's publish command from this repository:

```bash
clawhub skill publish ./skills/tidyglyph --slug tidyglyph --name "TidyGlyph" --version 3.0.0 --categories creative,development --topics ui,design,frontend,accessibility
```

Older CLI versions may use `clawhub publish`; inspect `--help`. A publish receipt or pending scan is not public availability. Read back the resulting release before declaring success. Never commit registry credentials.