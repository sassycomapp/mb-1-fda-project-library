---
title: "20: Reminders and recurring bookings"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-d21da1af"
updated: "2026-12-27"
---

## Description

The 24-hour and 1-hour reminders, release of expired holds, and recurring bookings.

- **Feature:** f-031.1, f-031.6; folder `shared-features\shared-f-031\`
- **Forms:** bookings.RecurringForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** create_recurring_series, cancel_recurring_series, send_booking_reminders, release_expired_holds (server only)
- **Tables:** bookings, recurring_series
- **Depends on:** 19

### Acceptance tests

f-031-AT-13, f-031-AT-28

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Trade. Data: series Personal, contact life. Export duty: CSV (ticket 36).

## Comments
