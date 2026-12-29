---
title: "28: Follow-up"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-73ea91d4"
updated: "2026-12-28"
type: ticket
tags: ["messages", "contacts"]
aliases: ["mb-73ea91d4"]
---

## Description

Timed follow-up of `new_enquiry`, `responded` and `proposal_quote` leads using `leads.followup_due_at` (D19), stopped by a booking, a reply or an opt-out. Ends the first full path: enquiry, draft, approval, send, booking, follow-up.

- **Feature:** f-021.1; folder `shared-features\shared-f-021\`
- **Forms:** settings.ApprovalTab (follow-up settings). Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** follow-up task (server only), save_follow_up_settings
- **Tables:** leads, contacts, messages
- **Depends on:** 19, 26, 27

### Acceptance tests

f-021-AT-01, f-021-AT-02, f-021-AT-03, f-021-AT-04, f-021-AT-06, f-016-a-AT-04, f-016-a-AT-09, f-016-AT-06

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. No follow-up to do-not-contact, restricted or capped. Critical flow CF-1 is run here; CF-3 runs at ticket 33.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/26-f-049-approval-and-action-queue]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/26-f-049-approval-and-action-queue.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/27-f-020-1-web-enquiry-form]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/27-f-020-1-web-enquiry-form.md) (must be finished first); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (follow-up task); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-021/specification]]](C:/dev/project-library-global/shared-features/shared-f-021/specification.md) (how it works); [[[default:shared-features/shared-f-021/shared-f-021-schema]]](C:/dev/project-library-global/shared-features/shared-f-021/shared-f-021-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-021/tests]]](C:/dev/project-library-global/shared-features/shared-f-021/tests.md); [[[default:shared-features/shared-f-016/tests]]](C:/dev/project-library-global/shared-features/shared-f-016/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** messages; contacts.

## Comments
