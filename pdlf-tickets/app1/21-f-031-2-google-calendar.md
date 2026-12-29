---
title: "21: Google Calendar"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-9d8d2516"
updated: "2026-12-28"
type: ticket
tags: ["bookings", "outside services", "screens", "security"]
aliases: ["mb-9d8d2516"]
---

## Description

Each team member connects their Google Calendar through the Mgmt relay; busy times, the Mybizz bookings calendar, Meet links, watch channels and disconnect. Raises `booking_changed` items through `raise_item`, completed by ticket 26.

- **Feature:** f-031.2; folder `shared-features\shared-f-031\`
- **Forms:** settings.AccountForm (My calendar). Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** connect_calendar, disconnect_calendar, connect_calendar_code (management action), renew_calendar_watches, the watch endpoint (server only), get_calendar_connection
- **Tables:** calendar_connections, bookings, action_queue
- **Depends on:** [[[mb-1-fda-project-library:pdlf-tickets/app1/09-f-002-vault|09]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/09-f-002-vault.md), [[[mb-1-fda-project-library:pdlf-tickets/app1/10-f-012-management-link|10]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/10-f-012-management-link.md), [[[mb-1-fda-project-library:pdlf-tickets/app1/18-f-031-1-calendar-and-bookings|18]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/18-f-031-1-calendar-and-bookings.md)

### Acceptance tests

f-031-AT-06, f-031-AT-22, f-031-AT-23, f-031-AT-24, f-031-AT-38

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B7 calendar: token in the Vault per member, narrowest scope, removed at deactivation.
- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.

### From the plan

Trade. Data: connection until disconnected; token Restricted in the Vault; platform OAuth credentials written by Mgmt, never in the Vault or an export.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2, B7, B10); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Built from:** [[[default:shared-features/shared-f-031/scope|the f-031 scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-031/specification|specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md); [[[default:shared-features/shared-f-031/shared-f-031-schema]]](C:/dev/project-library-global/shared-features/shared-f-031/shared-f-031-schema.md); [[[default:shared-features/shared-f-031/screens|screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md); [[[default:shared-features/shared-f-001/screens|the f-001 screens]]](C:/dev/project-library-global/shared-features/shared-f-001/screens.md) (`settings.AccountForm`); [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md) (the plan).
- **Uses:** [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables); the tickets under "Depends on".
- **Tested by:** [[[default:shared-features/shared-f-031/tests|the f-031 tests]]](C:/dev/project-library-global/shared-features/shared-f-031/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** bookings; outside services; screens; security.

## Comments
