---
title: "36: Data export and exit"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-d938fcc2"
updated: "2026-12-28"
type: ticket
tags: ["hosting", "database"]
aliases: ["mb-d938fcc2"]
---

## Description

History, export of every table and stored file, and the exit export to `exports/exit-{date}/` with the decrypted Vault and the encryption key.

- **Feature:** f-008; folder `shared-features\shared-f-008\`
- **Forms:** settings.DataTab, storage.ExitForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** list_history, start_export, get_export_link, exit_export (management action), get_export_status
- **Tables:** data_exports, storage_runs
- **Depends on:** 11, 32, 34, 35

### Acceptance tests

f-008-AT-14, f-008-AT-15, f-008-AT-16, f-008-AT-17, f-008-AT-18

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.
- B11 storage: client's own bucket, encrypted copies, locked retention, restore test, short signed links.
- B12 role changes: server role checks, rank limits, fresh second factor, audit row, one Owner always.

### From the plan

Common. Builds the client exit: every data table as CSV, every email with attachments, the `encryption_key`, the decrypted Vault. Fresh second factor. Critical flow CF-4 is run here. Every earlier table must be in the export.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B10, B11, B12); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/11-f-008-storage-backups-and-history]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/11-f-008-storage-backups-and-history.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/32-f-046-whatsapp]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/32-f-046-whatsapp.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/34-f-005-dashboard-and-analytics]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/34-f-005-dashboard-and-analytics.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/35-f-007-help-and-support]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/35-f-007-help-and-support.md) (must be finished first); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-008/specification]]](C:/dev/project-library-global/shared-features/shared-f-008/specification.md) (how it works); [[[default:shared-features/shared-f-008/screens]]](C:/dev/project-library-global/shared-features/shared-f-008/screens.md); [[[default:shared-features/shared-f-008/shared-f-008-schema]]](C:/dev/project-library-global/shared-features/shared-f-008/shared-f-008-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-008/tests]]](C:/dev/project-library-global/shared-features/shared-f-008/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** hosting; database.

## Comments
