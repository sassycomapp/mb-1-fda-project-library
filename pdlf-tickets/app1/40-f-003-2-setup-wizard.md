---
title: "40: Setup wizard and going live"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-f53b1cdf"
updated: "2026-12-27"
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

## Comments
