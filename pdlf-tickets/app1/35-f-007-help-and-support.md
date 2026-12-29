---
title: "35: Help and support"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-c7461e5b"
updated: "2026-12-28"
type: ticket
tags: ["messages"]
aliases: ["mb-c7461e5b"]
---

## Description

The Help button, support messages and tickets held by Mgmt, and feedback.

- **Feature:** f-007; folder `shared-features\shared-f-007\`
- **Forms:** help.HelpForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** send_help_message, list_my_tickets, get_ticket, reply_to_ticket
- **Tables:** help_outbox
- **Depends on:** 10

### Acceptance tests

f-007-AT-01, f-007-AT-02, f-007-AT-03, f-007-AT-04, f-007-AT-05, f-007-AT-06, f-007-AT-07, f-007-AT-08, f-007-AT-09, f-007-AT-10, f-007-AT-11, f-007-AT-12, f-007-AT-14, f-007-AT-15, f-007-AT-16, f-007-AT-17

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.

### From the plan

Common. Data: outbox until Mgmt accepts; tickets are Mybizz's. Open to Owners while suspended.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2, B10); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/10-f-012-management-link]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/10-f-012-management-link.md) (must be finished first); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-007/specification]]](C:/dev/project-library-global/shared-features/shared-f-007/specification.md) (how it works); [[[default:shared-features/shared-f-007/screens]]](C:/dev/project-library-global/shared-features/shared-f-007/screens.md); [[[default:shared-features/shared-f-007/shared-f-007-schema]]](C:/dev/project-library-global/shared-features/shared-f-007/shared-f-007-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-007/tests]]](C:/dev/project-library-global/shared-features/shared-f-007/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** messages.

## Comments
