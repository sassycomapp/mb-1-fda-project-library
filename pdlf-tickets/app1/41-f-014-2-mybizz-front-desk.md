---
title: "41: Mybizz front desk"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-9c45d1ce"
updated: "2026-12-28"
type: ticket
tags: ["business", "testing"]
aliases: ["mb-9c45d1ce"]
---

## Description

Mybizz's own front desk as a Mybizz-FDA instance: no App 1 code of its own; the listed checks prove it can be set up and used.

- **Feature:** f-014.2; folder `shared-features\shared-f-014\`
- **Forms:** none
- **Server functions:** none
- **Tables:** none
- **Depends on:** 40

### Acceptance tests

f-014-AT-01, f-014-AT-15, f-014-AT-20

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B1 public input: server validation, limit per address (D41), allowed domains, escaped output, signed links with expiry.

### From the plan

Common. The Privacy Policy on `mybizz.live` is published first.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B1); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/40-f-003-2-setup-wizard]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/40-f-003-2-setup-wizard.md) (must be finished first).
- **Built from:** [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-014/specification]]](C:/dev/project-library-global/shared-features/shared-f-014/specification.md) (how it works).
- **Tested by:** [[[default:shared-features/shared-f-014/tests]]](C:/dev/project-library-global/shared-features/shared-f-014/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** business; testing.

## Comments
