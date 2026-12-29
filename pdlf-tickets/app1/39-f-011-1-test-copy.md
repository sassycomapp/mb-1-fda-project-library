---
title: "39: Test copy and hosting"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-7dc80860"
updated: "2026-12-28"
type: ticket
tags: ["testing", "hosting"]
aliases: ["mb-7dc80860"]
---

## Description

`is_test_copy()`, answering False. Hosting behaviour is checked against the release image. The test copy checks and its banner are not built (D11).

- **Feature:** f-011.1; folder `shared-features\shared-f-011\`
- **Forms:** none
- **Server functions:** is_test_copy (server only)
- **Tables:** none
- **Depends on:** 11, 17

### Acceptance tests

f-011-AT-01, f-011-AT-02, f-011-AT-03, f-011-AT-04, f-011-AT-05, f-011-AT-06, f-011-AT-07, f-011-AT-08, f-011-AT-09

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.
- B14 dependencies: pinned packages, secret scan.

### From the plan

Common. Mybizz-FDA has no Enterprise plan, so no client has a test copy.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B10, B14); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/11-f-008-storage-backups-and-history]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/11-f-008-storage-backups-and-history.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/17-f-018-2-email-sending]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/17-f-018-2-email-sending.md) (must be finished first).
- **Built from:** [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-011/specification]]](C:/dev/project-library-global/shared-features/shared-f-011/specification.md) (how it works).
- **Tested by:** [[[default:shared-features/shared-f-011/tests]]](C:/dev/project-library-global/shared-features/shared-f-011/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** testing; hosting.

## Comments
