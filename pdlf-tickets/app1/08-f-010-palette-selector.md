---
title: "08: Palette selector"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-7a684f17"
updated: "2026-12-28"
type: ticket
tags: ["screens"]
aliases: ["mb-7a684f17"]
---

## Description

The palette selector in Settings and the public and admin pages following the saved palette.

- **Feature:** f-010; folder `shared-features\shared-f-010\`
- **Forms:** settings.ThemeTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** set_palette
- **Tables:** business_profile
- **Depends on:** 01, 07

### Acceptance tests

f-010-AT-04, f-010-AT-05, f-010-AT-10, f-010-AT-13

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. No new data.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/01-f-010-layouts-and-palettes]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/01-f-010-layouts-and-palettes.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/07-f-004-settings-and-business-profile]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/07-f-004-settings-and-business-profile.md) (must be finished first); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-010/specification]]](C:/dev/project-library-global/shared-features/shared-f-010/specification.md) (how it works); [[[default:shared-features/shared-f-010/screens]]](C:/dev/project-library-global/shared-features/shared-f-010/screens.md); [[[default:shared-features/shared-f-010/shared-f-010-schema]]](C:/dev/project-library-global/shared-features/shared-f-010/shared-f-010-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-010/tests]]](C:/dev/project-library-global/shared-features/shared-f-010/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** screens.

## Comments
