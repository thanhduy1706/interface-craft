# Demo layout checks

Hand-built examples, not automatic agent outputs or a test on production apps. Chromium 160, scale 1. First button top relative to the example panel, rounded CSS px, Before → After. A smaller offset is not a measure of visual quality or task completion time.

Width | Landing: routes | Dashboard: review | Settings: save
---|---|---|---
320 | 466 → 245 | 251 → 157 | 408 → 211
375 | 401 → 221 | 222 → 157 | 366 → 211
768 | 387 → 243 | 214 → 144 | 387 → 228
1440 | 468 → 315 | 264 → 189 | 437 → 273

No document overflow in 24 layouts. The script clicks the first action and checks for route expansion or an output message. Reproduce from the repo root on Linux with Python, requests, websockets and `CHROME=/path/to/chrome-headless-shell python3 scripts/demo-checks.py` as an unprivileged user. No external resources or form submissions.
The After examples also run at 320, 375, 390, 619, 620, 621, 844 and 1440 CSS px wide. Checks cover expanded routes, reviewing each row with a long unbroken first title, and saving both preferences. They inspect review-button alignment, bounds, center hit tests and a 44px minimum button/label height within the examples. This is not physical-device testing, visual review or a WCAG verdict.
