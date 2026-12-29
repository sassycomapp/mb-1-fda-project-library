---
title: "11: Storage, backups and history"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-9d9e9bd8"
updated: "2026-12-28"
type: ticket
tags: ["hosting", "database"]
aliases: ["mb-9d9e9bd8"]
---

## Description

The client's R2 bucket service, nightly encrypted locked copies, moving old audit rows, email bodies and webhook payloads to the bucket, restore and restore drill, backup status and storage check.

- **Feature:** f-008; folder `shared-features\shared-f-008\`
- **Forms:** none
- **Server functions:** r2_service, register_archive, nightly copy and archive tasks, pre_release_backup, restore_from_backup, restore_drill, storage_check, backup_status (server only)
- **Tables:** storage_runs, files
- **Depends on:** 09, 10

### Acceptance tests

f-008-AT-01, f-008-AT-02, f-008-AT-03, f-008-AT-04, f-008-AT-05, f-008-AT-06, f-008-AT-07, f-008-AT-08, f-008-AT-09, f-008-AT-10, f-008-AT-11, f-008-AT-12, f-008-AT-19, f-008-AT-20, f-001-AT-24

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.
- B11 storage: client's own bucket, encrypted copies, locked retention, restore test, short signed links.
- B14 dependencies: pinned packages, secret scan.

### From the plan

Common. Data: exports and backups Restricted, 7 daily and 4 weekly locked copies; the bucket stays the client's (decision D8: R2 only). Server package `boto3` confirmed here. Client exit: the copies and moved history are already in the bucket.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B10, B11, B14); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/09-f-002-vault]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/09-f-002-vault.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/10-f-012-management-link]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/10-f-012-management-link.md) (must be finished first); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (nightly copies); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-008/specification]]](C:/dev/project-library-global/shared-features/shared-f-008/specification.md) (how it works); [[[default:shared-features/shared-f-008/shared-f-008-schema]]](C:/dev/project-library-global/shared-features/shared-f-008/shared-f-008-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-008/tests]]](C:/dev/project-library-global/shared-features/shared-f-008/tests.md); [[[default:shared-features/shared-f-001/tests]]](C:/dev/project-library-global/shared-features/shared-f-001/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** hosting; database.

## Comments
