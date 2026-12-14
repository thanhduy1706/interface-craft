# Enterprise typography

Keep the product’s type tokens unless a change is authorized. For a new or unbranded surface, choose one route based on the product and available assets, not a stack of famous names. These are implementation recommendations, not official CSS or licenses.

| Context | UI family token | Reference |
|---|---|---|
| Cross-platform admin, no provided fonts | `system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif` | [Ant Design](https://ant.design/docs/spec/font/) |
| Windows-first business app | `"Segoe UI", system-ui, sans-serif` on Windows; prefer native UI elsewhere | [Microsoft Fluent](https://fluent2.microsoft.design/typography) |
| Carbon, technical operations or analytics | `"IBM Plex Sans", system-ui, sans-serif` if supplied | [IBM Carbon](https://carbondesignsystem.com/elements/typography/overview/) |
| Material or Android-first workflows | `Roboto, system-ui, sans-serif` if available | [Material UI](https://mui.com/material-ui/react-typography/) |

Apply the route to the existing theme owner and inherit in controls, dialogs and menus. Preserve icon fonts and wordmarks. Use only licensed local assets or OS faces. Never download, bundle proprietary fonts or add remote imports for this pass. If a family is unavailable, use the native route and report fallback rather than claiming it rendered.

When no scale exists, start with 16/24 px body, 14/20 px dense rows and 20/28 px section titles, expressed in relative units. Use real regular and medium or semibold faces. Prefer space and alignment over extra weights. Use `font-variant-numeric: tabular-nums` for comparable values where supported; right-align amounts. Reserve monospace for code or identifiers where it helps.

In authorized verification, inspect rendered fonts per glyph in browser tools, not just computed CSS. Check “Điều chỉnh quyền truy cập”, “Nguyễn Thị Ánh”, “1.234.567 ₫” and times at narrow widths and 200% zoom. Check accents, currency, baseline, wrapped buttons and column alignment with the actual face and fallback. Correct line height or layout rather than clipping marks or shrinking text. Report untested OS/font combinations.
