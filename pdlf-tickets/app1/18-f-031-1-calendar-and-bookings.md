---
title: "18: Calendar and bookings"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-cf7ef27e"
updated: "2026-12-27"
---

## Description

The team calendar (month, week, day), booking by the team, statuses, one-transaction slot check, confirmation email with calendar invite, `register_summary` figures and the `bookings` events. Raises no queue item here.

- **Feature:** f-031.1; folder `shared-features\shared-f-031\`
- **Forms:** bookings.CalendarForm, bookings.BookingForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** create_booking (team), confirm_booking, complete_booking, mark_no_show, cancel_booking, reschedule_booking, get_calendar_items, get_booking
- **Tables:** bookings, service_performance, practitioner_performance, daily_summary
- **Depends on:** 13, 15, 17

### Acceptance tests

f-031-AT-03, f-031-AT-04, f-031-AT-07, f-031-AT-08, f-031-AT-20, f-031-AT-21, f-031-AT-32, f-031-AT-36, f-018-AT-25

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Trade. Data: bookings Personal, contact life; Staff own only. Export duty: CSV (ticket 36).

## Comments
