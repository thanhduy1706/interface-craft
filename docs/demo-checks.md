# Demo layout checks

Hand-built examples, not automatic agent outputs or a test on production apps. Chromium 160, scale 1. First button top relative to the example panel, rounded CSS px, Before → After. A smaller offset is not a measure of visual quality or task completion time.

Width | Landing: routes | Dashboard: review | Settings: save
---|---|---|---
320 | 466 → 241 | 251 → 186 | 408 → 209
375 | 401 → 217 | 222 → 186 | 366 → 209
768 | 387 → 255 | 214 → 152 | 387 → 164
1440 | 468 → 315 | 264 → 191 | 437 → 183

No document overflow in 24 layouts. The script clicks the first action and checks for route expansion or an output message. Reproduce from the repo root on Linux with Python, requests, websockets and `CHROME=/path/to/chrome-headless-shell python3 scripts/demo-checks.py` as an unprivileged user. No external resources or form submissions.
The After examples also run at 320, 375, 390, 619, 620, 621, 844 and 1440 CSS px wide. Checks cover expanded routes, reviewing each row with a long unbroken first title, and saving both preferences. They inspect review-button alignment, bounds, center hit tests and a 44 × 44 CSS px minimum button/label target within the examples. With the viewport held at 1440px the script also resizes the content area from 240 to 960px (43 widths, 129 After layouts), including ±1px at 360, 500 and 560px. It checks panel bounds, illustration position, stacked vs adjacent review controls and the preferences group relative to its heading. These are demo-specific choices, not breakpoints prescribed for other products.

This is not physical-device testing, visual review or a WCAG verdict.
