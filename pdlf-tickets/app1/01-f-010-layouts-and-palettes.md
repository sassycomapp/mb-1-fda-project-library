---
title: "01: Layouts and colour palettes"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-d38f9653"
updated: "2026-12-28"
type: ticket
tags: ["screens", "PDLF"]
aliases: ["mb-d38f9653"]
---

## Description

The four layouts every page sits on, the theme dependency `m3`, the eight colour palettes and light and dark, and applying the saved palette. Shared display pieces that no other feature describes belong here. App 1's starter theme files are removed or emptied so that the `m3` theme applies; on the running app the chosen palette, `theme:status-success`, `theme:status-pending` and the `width-` roles take effect.

- **Feature:** f-010; folder `shared-features\shared-f-010\`
- **Forms:** layouts.AdminLayout, layouts.CustomerLayout, layouts.BlankLayout, layouts.ErrorLayout. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** get_palette, get_public_header
- **Tables:** business_profile
- **Depends on:** none

### Acceptance tests

f-010-AT-01, f-010-AT-02, f-010-AT-03, f-010-AT-06, f-010-AT-07, f-010-AT-08, f-010-AT-09, f-010-AT-11, f-010-AT-12

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. Security decisions: none. No personal data.

## Links

- **Governs:** [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (theme rules design values); [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[default:anvil-docs/components/material-3/layouts]]](C:/dev/project-library-global/anvil-docs/components/material-3/layouts.md) (page layouts); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-010/specification]]](C:/dev/project-library-global/shared-features/shared-f-010/specification.md) (how it works); [[[default:shared-features/shared-f-010/screens]]](C:/dev/project-library-global/shared-features/shared-f-010/screens.md); [[[default:shared-features/shared-f-010/shared-f-010-schema]]](C:/dev/project-library-global/shared-features/shared-f-010/shared-f-010-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-010/tests]]](C:/dev/project-library-global/shared-features/shared-f-010/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** screens; PDLF.

## Comments
