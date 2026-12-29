---
title: "13: Leads and lead stages"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-7963483a"
updated: "2026-12-28"
type: ticket
tags: ["contacts"]
aliases: ["mb-7963483a"]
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

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/12-f-016-contacts-and-timeline]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/12-f-016-contacts-and-timeline.md) (must be finished first); [[[mb-1-fda-project-library:features/mb-1-fda-f-016-a/scope]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/features/mb-1-fda-f-016-a/scope.md) (the lead stages); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-016/specification]]](C:/dev/project-library-global/shared-features/shared-f-016/specification.md) (how it works); [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md); [[[default:shared-features/shared-f-016/shared-f-016-schema]]](C:/dev/project-library-global/shared-features/shared-f-016/shared-f-016-schema.md).
- **Tested by:** [[[mb-1-fda-project-library:features/mb-1-fda-f-016-a/tests]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/features/mb-1-fda-f-016-a/tests.md); [[[default:shared-features/shared-f-016/tests]]](C:/dev/project-library-global/shared-features/shared-f-016/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** contacts.

## Comments
