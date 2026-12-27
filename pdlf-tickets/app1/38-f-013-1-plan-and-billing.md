---
title: "38: Plan and billing"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-c58adb84"
updated: "2026-12-27"
---

## Description

The Plan tab, the Paddle portal link, and the payment-needed and temporarily unavailable pages. No annual plan and no referral kit for Mybizz-FDA; `change_plan` answers `plan_not_offered` (D25).

- **Feature:** f-013.1; folder `shared-features\shared-f-013\`
- **Forms:** billing.PlanForm, billing.SuspendedForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** get_plan_summary, change_plan, get_portal_link, get_account_state
- **Tables:** plan_summary
- **Depends on:** 10, 36

### Acceptance tests

f-013-AT-01, f-013-AT-02, f-013-AT-03, f-013-AT-04, f-013-AT-05, f-013-AT-06, f-013-AT-07, f-013-AT-08, f-013-AT-09, f-013-AT-13, f-013-AT-18, f-013-AT-19, f-013-AT-20, f-013-AT-22

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.

### From the plan

Common. Data: `plan_summary` is Mybizz's; the client records in Mgmt are kept by Mgmt, 10 years after exit (no App 1 table). While suspended Settings, Help and data export stay open to Owners; replies needing approval wait (D31).

## Comments
