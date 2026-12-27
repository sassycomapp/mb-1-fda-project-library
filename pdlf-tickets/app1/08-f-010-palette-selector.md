---
title: "08: Palette selector"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-7a684f17"
updated: "2026-12-27"
---

## Description

The palette selector in Settings and the public and admin pages following the saved palette.

- **Feature:** f-010; folder `shared-features\shared-f-010\`
- **Forms:** settings.ThemeTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** set_palette
- **Tables:** business_profile
- **Depends on:** 01, 07

### Acceptance tests

f-010-AT-04, f-010-AT-05, f-010-AT-10, f-010-AT-13

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. No new data.

## Comments
