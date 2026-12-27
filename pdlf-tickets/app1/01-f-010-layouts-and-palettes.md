---
title: "01: Layouts and colour palettes"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-d38f9653"
updated: "2026-12-27"
---

## Description

The four layouts every page sits on, the theme dependency `m3`, the eight colour palettes and light and dark, and applying the saved palette. Shared display pieces that no other feature describes belong here. App 1's starter theme files are removed or emptied so that the `m3` theme applies; on the running app the chosen palette, `theme:status-success`, `theme:status-pending` and the `width-` roles take effect.

- **Feature:** f-010; folder `shared-features\shared-f-010\`
- **Forms:** layouts.AdminLayout, layouts.CustomerLayout, layouts.BlankLayout, layouts.ErrorLayout. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** get_palette, get_public_header
- **Tables:** business_profile
- **Depends on:** none

### Acceptance tests

f-010-AT-01, f-010-AT-02, f-010-AT-03, f-010-AT-06, f-010-AT-07, f-010-AT-08, f-010-AT-09, f-010-AT-11, f-010-AT-12

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. Security decisions: none. No personal data.

## Comments
