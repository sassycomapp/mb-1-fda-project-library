---
title: "06: Users, account and audit trail"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-27f4d308"
updated: "2027-01-02"
type: ticket
tags: ["access and roles"]
aliases: ["mb-27f4d308"]
---

## Description

Invite, change role, deactivate, end sessions, let a team member back in who lost the second factor; the Owner's replacement of a lost device; each user's own account and change of sign-in email; the Owner's audit trail.

- **Feature:** f-001; folder `shared-features\shared-f-001\`
- **Forms:** settings.UsersForm, settings.AccountForm, settings.AuditForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** list_users, invite_user, resend_invitation, change_role, set_account_status, end_user_sessions, let_back_in, replace_other_device, update_my_account, request_email_change, confirm_email_change, list_audit, list_team_members, confirm_email_page (endpoint)
- **Tables:** users, activity_log
- **Depends on:** 05

### Acceptance tests

f-001-AT-02, f-001-AT-03, f-001-AT-04, f-001-AT-05, f-001-AT-06, f-001-AT-14, f-001-AT-15, f-001-AT-17, f-001-AT-18, f-001-AT-19, f-001-AT-20, f-001-AT-21, f-001-AT-22, f-001-AT-23, f-001-AT-27, f-001-AT-30, f-001-AT-31

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B3 sign-in: second factor, lock after 5 failures, 30-minute idle end, fresh second factor for high-value actions.
- B12 role changes: server role checks, rank limits, fresh second factor, audit row, one Owner always.

### From the plan

Common. Data: team accounts (deactivated, never deleted; erased on request, ticket 37), audit trail 30 days in the table and 2 years in all (move: ticket 11). Fresh second factor (5 minutes) for role changes, Owner appointment, letting a team member back in, replacing a device and email change. Export duty: `users` and `activity_log` as CSV (ticket 36).

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2, B3, B12); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/05-f-001-sign-in-and-second-factor]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/05-f-001-sign-in-and-second-factor.md) (must be finished first); [[[default:anvil-docs/users/the-users-table]]](C:/dev/project-library-global/anvil-docs/users/the-users-table.md) (user accounts); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-001/specification]]](C:/dev/project-library-global/shared-features/shared-f-001/specification.md) (how it works); [[[default:shared-features/shared-f-001/screens]]](C:/dev/project-library-global/shared-features/shared-f-001/screens.md); [[[default:shared-features/shared-f-001/shared-f-001-schema]]](C:/dev/project-library-global/shared-features/shared-f-001/shared-f-001-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-001/tests]]](C:/dev/project-library-global/shared-features/shared-f-001/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** access and roles.

## Comments
