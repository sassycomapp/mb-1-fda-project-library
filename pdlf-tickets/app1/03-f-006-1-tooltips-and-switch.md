---
title: "03: Tooltips and their switch"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-4dcf96a9"
updated: "2026-12-27"
---

## Description

Tooltips on every actionable component, their text and Watch link, and each user's own on/off switch.

- **Feature:** f-006.1, f-006.2; folder `shared-features\shared-f-006\`
- **Forms:** components.TooltipSwitch. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** update_my_account (tooltips_on)
- **Tables:** users
- **Depends on:** 01, 02

### Acceptance tests

f-006-AT-07, f-006-AT-09, f-006-AT-10, f-006-AT-11, f-006-AT-18

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. No new data.

## Comments
