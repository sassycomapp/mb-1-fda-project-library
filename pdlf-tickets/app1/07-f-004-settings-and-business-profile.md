---
title: "07: Settings and business profile"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-b8dac634"
updated: "2026-12-28"
type: ticket
tags: ["screens", "business"]
aliases: ["mb-b8dac634"]
---

## Description

The Settings hub with one tab per feature in the product's order, the business profile and logo (business language on the Business profile tab), and settings kept as keys. Builds the `register_step` seam the setup wizard reads.

- **Feature:** f-004; folder `shared-features\shared-f-004\`
- **Forms:** settings.SettingsForm, settings.BusinessProfileTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** get_settings_tabs, get_business_profile, update_business_profile, upload_logo, set_platform_config (management action)
- **Tables:** business_profile, config
- **Depends on:** 06

### Acceptance tests

f-004-AT-01, f-004-AT-02, f-004-AT-03, f-004-AT-04, f-004-AT-05, f-004-AT-06, f-004-AT-09, f-004-AT-10, f-004-AT-11, f-004-AT-12, f-004-AT-14, f-004-AT-15, f-004-AT-17, f-004-AT-18

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.
- B12 role changes: server role checks, rank limits, fresh second factor, audit row, one Owner always.

### From the plan

Common. Data: business profile and settings, kept for the life of the instance. Every save audited, never a credential. Export duty: CSV (ticket 36).

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2, B10, B12); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/06-f-001-users-account-and-audit]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/06-f-001-users-account-and-audit.md) (must be finished first); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-004/specification]]](C:/dev/project-library-global/shared-features/shared-f-004/specification.md) (how it works); [[[default:shared-features/shared-f-004/screens]]](C:/dev/project-library-global/shared-features/shared-f-004/screens.md); [[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-004/tests]]](C:/dev/project-library-global/shared-features/shared-f-004/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** screens; business.

## Comments
