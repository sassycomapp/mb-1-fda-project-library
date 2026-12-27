---
title: "13: Leads and lead stages"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-7963483a"
updated: "2026-12-27"
---

## Description

Leads and their stages, assignment, next action and archive, with the Mybizz-FDA stages of the adaptation. `leads` holds the service as `service_key`, a string with no link (D37).

- **Feature:** f-016 (adapted by `features\mb-1-fda-f-016-a\`); folder `shared-features\shared-f-016\` and `features\mb-1-fda-f-016-a\`
- **Forms:** crm.LeadsForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** list_leads, move_lead_stage, assign_lead, set_next_action, archive_lead
- **Tables:** leads
- **Depends on:** 12

### Acceptance tests

f-016-AT-17, f-016-a-AT-05

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. Data: Personal, contact life. Staff move, assign, set the next action (with `next_action_at`) of and archive their own leads.

## Comments
