---
title: "12: Contacts and timeline"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-e197bf48"
updated: "2026-12-28"
type: ticket
tags: ["contacts"]
aliases: ["mb-e197bf48"]
---

## Description

Contacts and their timeline, do-not-contact, notes, delete and export to CSV. Builds `find_or_create_contact`, `add_contact_event` and `register_contact_link`.

- **Feature:** f-016 (adapted by `features\mb-1-fda-f-016-a\`); folder `shared-features\shared-f-016\` and `features\mb-1-fda-f-016-a\`
- **Forms:** crm.ContactListForm, crm.ContactForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** list_contacts, get_contact, save_contact, set_do_not_contact, get_timeline, add_note, delete_contact, export_contacts, find_or_create_contact (server only)
- **Tables:** contacts, contact_counter, contact_events
- **Depends on:** 07

### Acceptance tests

f-016-AT-01, f-016-AT-02, f-016-AT-03, f-016-AT-05, f-016-AT-08, f-016-AT-09, f-016-AT-13, f-016-AT-14, f-016-AT-20, f-016-a-AT-01, f-016-a-AT-07, f-016-a-AT-08, f-016-a-AT-10

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. Data: Personal, kept until erased (ticket 37) or the instance is removed; Staff see their own only. Export duty: CSV here and in the full export (ticket 36).

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/07-f-004-settings-and-business-profile]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/07-f-004-settings-and-business-profile.md) (must be finished first); [[[mb-1-fda-project-library:features/mb-1-fda-f-016-a/scope]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/features/mb-1-fda-f-016-a/scope.md) (the Front Desk adaptation); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-016/specification]]](C:/dev/project-library-global/shared-features/shared-f-016/specification.md) (how it works); [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md); [[[default:shared-features/shared-f-016/shared-f-016-schema]]](C:/dev/project-library-global/shared-features/shared-f-016/shared-f-016-schema.md).
- **Tested by:** [[[mb-1-fda-project-library:features/mb-1-fda-f-016-a/tests]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/features/mb-1-fda-f-016-a/tests.md); [[[default:shared-features/shared-f-016/tests]]](C:/dev/project-library-global/shared-features/shared-f-016/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** contacts.

## Comments
