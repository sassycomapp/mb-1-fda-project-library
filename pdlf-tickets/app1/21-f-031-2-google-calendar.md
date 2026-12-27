---
title: "21: Google Calendar"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-9d8d2516"
updated: "2026-12-27"
---

## Description

Each team member connects their Google Calendar through the Mgmt relay; busy times, the Mybizz bookings calendar, Meet links, watch channels and disconnect. Raises `booking_changed` items through `raise_item`, completed by ticket 26.

- **Feature:** f-031.2; folder `shared-features\shared-f-031\`
- **Forms:** settings.AccountForm (My calendar). Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** connect_calendar, disconnect_calendar, connect_calendar_code (management action), renew_calendar_watches, the watch endpoint (server only), get_calendar_connection
- **Tables:** calendar_connections, bookings, action_queue
- **Depends on:** 09, 10, 18

### Acceptance tests

f-031-AT-06, f-031-AT-22, f-031-AT-23, f-031-AT-24, f-031-AT-38

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B7 calendar: token in the Vault per member, narrowest scope, removed at deactivation.
- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.

### From the plan

Trade. Data: connection until disconnected; token Restricted in the Vault; platform OAuth credentials written by Mgmt, never in the Vault or an export.

## Comments
