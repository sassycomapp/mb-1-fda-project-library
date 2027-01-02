---
title: "05: Sign-in and second factor"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-50218793"
updated: "2027-01-02"
type: ticket
tags: ["access and roles", "security"]
aliases: ["mb-50218793"]
---

## Description

Sign-in with email and password, the required second factor, set-password from an invitation, password reset, sessions and limits. Builds the `send_email` seam for system emails (with the test fake of the email adapter), `check_rate`, and the audit write the later tickets use. Also builds the seams later features complete: `register_personal_data` and `is_restricted` (ticket 37), `register_summary` and `register_alert` (ticket 34), `raise_item`, `register_event` and `fire_event` (ticket 26), `reset_followup` (ticket 28) and `is_live` (ticket 40). Sets the sign-in settings of the app.

- **Feature:** f-001; folder `shared-features\shared-f-001\`
- **Forms:** auth.LoginForm, auth.SetPasswordForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** set_password, request_password_reset, add_second_device, replace_second_factor, request_factor_reset, get_my_account, register_personal_data, register_summary, register_alert, raise_item, register_event, fire_event, reset_followup, is_restricted, is_live (server only, seams), sign_in
- **Tables:** users, rate_limits, activity_log
- **Depends on:** 01, 02

### Acceptance tests

f-001-AT-07, f-001-AT-09, f-001-AT-10, f-001-AT-11, f-001-AT-12, f-001-AT-13, f-001-AT-16, f-001-AT-26, f-001-AT-28, f-001-AT-29, f-001-AT-32, f-001-AT-33, f-001-AT-34, f-001-AT-35, f-009-AT-01, f-009-AT-02, f-009-AT-03, f-009-AT-04, f-009-AT-06

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B3 sign-in: second factor, lock after 5 failures, 30-minute idle end, fresh second factor for high-value actions.
- B9 password look-up: only a hash prefix leaves the instance.
- B14 dependencies: pinned packages, secret scan.

### From the plan

Common. Security decisions: sign-in (no self-signup, 8 to 64 characters, breach and context words refused, 15-minute lock), second factor, sessions (30 minutes, never remembered), limits (10 a minute signed out, 100 signed in), security events audited and kept 2 years. `rate_limits` holds addresses: cleared hourly. Server packages `pyotp` confirmed here. An Owner registers two FIDO2 devices; a password reset never passes by the second factor; Anvil's own second-factor reset by email is switched off in the app (`allow_mfa_email_reset`). Before the server code: the proof of f-001 specification 1.10 item 5, and `tests\conftest.py` of the app brought level with the test suite's template.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (sign-in limits); [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2, B3, B9, B14); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/01-f-010-layouts-and-palettes]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/01-f-010-layouts-and-palettes.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/02-f-006-4-language-and-phrases]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/02-f-006-4-language-and-phrases.md) (must be finished first); [[[default:anvil-docs/users/logging-in-using-code]]](C:/dev/project-library-global/anvil-docs/users/logging-in-using-code.md) (sign-in in code); [[[default:anvil-docs/users/two-factor-authentication]]](C:/dev/project-library-global/anvil-docs/users/two-factor-authentication.md) (second factor); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-001/specification]]](C:/dev/project-library-global/shared-features/shared-f-001/specification.md) (how it works); [[[default:shared-features/shared-f-001/screens]]](C:/dev/project-library-global/shared-features/shared-f-001/screens.md); [[[default:shared-features/shared-f-001/shared-f-001-schema]]](C:/dev/project-library-global/shared-features/shared-f-001/shared-f-001-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-001/tests]]](C:/dev/project-library-global/shared-features/shared-f-001/tests.md); [[[default:shared-features/shared-f-009/tests]]](C:/dev/project-library-global/shared-features/shared-f-009/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** access and roles; security.

## Comments
