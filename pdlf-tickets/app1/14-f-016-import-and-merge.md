---
title: "14: Import and merge"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-359505ad"
updated: "2026-12-28"
type: ticket
tags: ["contacts", "database"]
aliases: ["mb-359505ad"]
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

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/12-f-016-contacts-and-timeline]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/12-f-016-contacts-and-timeline.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/13-f-016-leads-and-stages]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/13-f-016-leads-and-stages.md) (must be finished first); [[[mb-1-fda-project-library:features/mb-1-fda-f-016-a/scope]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/features/mb-1-fda-f-016-a/scope.md) (the adaptation); [[[default:anvil-docs/data-tables/csv-and-excel]]](C:/dev/project-library-global/anvil-docs/data-tables/csv-and-excel.md) (CSV import); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-016/specification]]](C:/dev/project-library-global/shared-features/shared-f-016/specification.md) (how it works); [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md); [[[default:shared-features/shared-f-016/shared-f-016-schema]]](C:/dev/project-library-global/shared-features/shared-f-016/shared-f-016-schema.md).
- **Tested by:** [[[mb-1-fda-project-library:features/mb-1-fda-f-016-a/tests]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/features/mb-1-fda-f-016-a/tests.md); [[[default:shared-features/shared-f-016/tests]]](C:/dev/project-library-global/shared-features/shared-f-016/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** contacts; database.

## Comments
