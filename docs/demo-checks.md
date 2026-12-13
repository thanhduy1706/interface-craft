# Demo layout checks

Hand-built examples, not automatic agent outputs or a test on production apps. Chromium 160, scale 1. First button top relative to the example panel, rounded CSS px, Before → After. A smaller offset is not a measure of visual quality or task completion time.

Width | Landing: routes | Dashboard: review | Settings: save
---|---|---|---
320 | 466 → 245 | 251 → 156 | 408 → 195
375 | 401 → 221 | 222 → 156 | 366 → 195
768 | 387 → 243 | 214 → 144 | 387 → 212
1440 | 468 → 315 | 264 → 189 | 437 → 257

No document overflow in 24 layouts. The script clicks the first action and checks for route expansion or an output message. Reproduce from the repo root on Linux with Python, requests, websockets and `CHROME=/path/to/chrome-headless-shell python3 scripts/demo-checks.py` as an unprivileged user. No external resources or form submissions.
