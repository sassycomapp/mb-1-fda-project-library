---
title: "02: Languages and phrase keys"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-64dcb11f"
updated: "2026-12-28"
type: ticket
tags: ["languages", "PDLF"]
aliases: ["mb-64dcb11f"]
---

## Description

The five language files and phrase keys, which language a screen uses, and saving the business and user language. A missing key in one language stops that language being offered.

- **Feature:** f-006.4; folder `shared-features\shared-f-006\`
- **Forms:** none
- **Server functions:** get_offered_languages, set_app_language
- **Tables:** users, business_profile
- **Depends on:** 01

### Acceptance tests

f-006-AT-01, f-006-AT-03, f-006-AT-05, f-006-AT-06, f-006-AT-08, f-006-AT-16

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. No new data.

## Links

- **Governs:** [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (the five languages); [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/01-f-010-layouts-and-palettes]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/01-f-010-layouts-and-palettes.md) (must be finished first); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-006/specification]]](C:/dev/project-library-global/shared-features/shared-f-006/specification.md) (how it works); [[[default:shared-features/shared-f-006/shared-f-006-schema]]](C:/dev/project-library-global/shared-features/shared-f-006/shared-f-006-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-006/tests]]](C:/dev/project-library-global/shared-features/shared-f-006/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** languages; PDLF.

## Comments
