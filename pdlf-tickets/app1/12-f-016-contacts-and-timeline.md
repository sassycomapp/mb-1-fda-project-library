---
title: "12: Contacts and timeline"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-e197bf48"
updated: "2026-12-27"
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

## Comments
