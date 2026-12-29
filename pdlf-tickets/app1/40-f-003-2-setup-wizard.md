---
title: "40: Setup wizard and going live"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-f53b1cdf"
updated: "2026-12-28"
type: ticket
tags: ["screens", "business"]
aliases: ["mb-f53b1cdf"]
---

## Description

The Owner's setup wizard in the product's step order with save, skip and resume, each feature's check, going live and the holding page. `request_domain_records` and `check_domain_records` belong to ticket 17 (D1: Settings, Email), not to the wizard.

- **Feature:** f-003.2; folder `shared-features\shared-f-003\`
- **Forms:** onboarding.WizardForm, public_pages.HoldingForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** get_wizard, complete_step, skip_step, create_wizard_steps (management action)
- **Tables:** onboarding_steps, business_profile
- **Depends on:** 07 to 23, 26 to 33

### Acceptance tests

f-003-AT-09, f-003-AT-10, f-003-AT-11, f-003-AT-12, f-003-AT-13, f-003-AT-14, f-003-AT-15, f-003-AT-16, f-003-AT-17, f-003-AT-18, f-003-AT-19, f-003-AT-20, f-003-AT-25

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B3 sign-in: second factor, lock after 5 failures, 30-minute idle end, fresh second factor for high-value actions.
- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.

### From the plan

Common. Registration (f-003.1) runs in Mgmt: its tests 01 to 08 and 28 to 36 are not built here. Completion is pushed to Mgmt. Critical flow CF-2 is run here.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2, B3, B10); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/26-f-049-approval-and-action-queue]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/26-f-049-approval-and-action-queue.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/33-f-047-sms]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/33-f-047-sms.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/07-f-004-settings-and-business-profile]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/07-f-004-settings-and-business-profile.md) (steps it reads); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-003/specification]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md) (how it works); [[[default:shared-features/shared-f-003/screens]]](C:/dev/project-library-global/shared-features/shared-f-003/screens.md); [[[default:shared-features/shared-f-003/shared-f-003-schema]]](C:/dev/project-library-global/shared-features/shared-f-003/shared-f-003-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-003/tests]]](C:/dev/project-library-global/shared-features/shared-f-003/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** screens; business.

## Comments
