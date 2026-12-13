# README onboarding benchmark

Task: find the first install command or reopen the Cursor prompt. Baseline: `8d021f6` (the pending Vietnamese summary edit below these controls does not affect their position). Candidate: the README in this commit.

Top edge in CSS pixels from the start of the local document, rounded to the nearest pixel. Lower positions in the table mean less scrolling to reach the control, not faster human task completion.

| Viewport | Install heading, before → after | First command block | First Cursor prompt link |
|---|---:|---:|---:|
| 320 × 640 | 1520 → 368 | 1855 → 583 | 429 → 298 |
| 375 × 812 | 1324 → 319 | 1636 → 510 | 376 → 249 |
| 768 × 1024 | 1019 → 359 | 1234 → 526 | 394 → 313 |
| 1440 × 900 | 1019 → 379 | 1211 → 522 | 418 → 333 |

Method: render both Markdown files with markdown-it-py (tables enabled), using the same GitHub light/dark, Primer, global and GitHub stylesheets and inline SVG assets. Use an `article.markdown-body` with 16px padding, 900px max width and auto margins. In headless Chromium 160 at device scale 1, scroll to the top with all disclosures closed. In light mode, measure `getBoundingClientRect().top` for the Install h2, first `pre:has(code.language-bash)` and first `a[href^="https://cursor.com/link"]`. Capture both themes. Focus the Claude Code and Codex summaries separately, press Enter and check for the matching agent command.

Both versions passed the disclosure checks and had no page-level horizontal overflow or broken images. Long shell commands scroll within their code blocks. This local comparison excludes GitHub navigation and repository chrome, native app hand-off and installer execution. It does not measure agent performance with versus without the skill.
