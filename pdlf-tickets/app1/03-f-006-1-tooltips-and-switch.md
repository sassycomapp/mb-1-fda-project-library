---
title: "03: Tooltips and their switch"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-4dcf96a9"
updated: "2026-12-28"
type: ticket
tags: ["screens", "PDLF"]
aliases: ["mb-4dcf96a9"]
---

## Description

Tooltips on every actionable component, their text and Watch link, and each user's own on/off switch.

- **Feature:** f-006.1, f-006.2; folder `shared-features\shared-f-006\`
- **Forms:** components.TooltipSwitch. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** update_my_account (tooltips_on)
- **Tables:** users
- **Depends on:** 01, 02

### Acceptance tests

f-006-AT-07, f-006-AT-09, f-006-AT-10, f-006-AT-11, f-006-AT-18

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. No new data.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/01-f-010-layouts-and-palettes]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/01-f-010-layouts-and-palettes.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/02-f-006-4-language-and-phrases]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/02-f-006-4-language-and-phrases.md) (must be finished first); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-006/specification]]](C:/dev/project-library-global/shared-features/shared-f-006/specification.md) (how it works); [[[default:shared-features/shared-f-006/screens]]](C:/dev/project-library-global/shared-features/shared-f-006/screens.md); [[[default:shared-features/shared-f-006/shared-f-006-schema]]](C:/dev/project-library-global/shared-features/shared-f-006/shared-f-006-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-006/tests]]](C:/dev/project-library-global/shared-features/shared-f-006/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** screens; PDLF.

## Comments
