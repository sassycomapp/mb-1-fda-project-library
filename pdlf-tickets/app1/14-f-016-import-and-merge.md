---
title: "14: Import and merge"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-359505ad"
updated: "2026-12-27"
---

## Description

CSV import with matching against existing contacts, and merging two records of one person.

- **Feature:** f-016; folder `shared-features\shared-f-016\` and `features\mb-1-fda-f-016-a\`
- **Forms:** crm.ImportForm, crm.MergeForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** import_contacts, merge_contacts
- **Tables:** contacts, contact_events, leads
- **Depends on:** 12, 13

### Acceptance tests

f-016-AT-10, f-016-AT-12, f-016-AT-15, f-016-AT-16

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. Data: Personal. Imported files are checked by size and content and not kept.

## Comments
