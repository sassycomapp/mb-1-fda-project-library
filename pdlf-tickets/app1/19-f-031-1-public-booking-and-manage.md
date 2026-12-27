---
title: "19: Public booking and manage link"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-b2466463"
updated: "2026-12-27"
---

## Description

Public pages `/book` and `/book/{team member}` with signed links (D13), the acceptance box, the manage link for reschedule and cancel, and the instance's public footer (D14).

- **Feature:** f-031.1; folder `shared-features\shared-f-031\`
- **Forms:** bookings.PublicBookingForm, bookings.ManageBookingForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** create_booking (visitor), get_booking_by_token, reschedule_by_token, cancel_by_token, get_booking_page
- **Tables:** bookings, consents, rate_limits
- **Depends on:** 16, 17, 18

### Acceptance tests

f-031-AT-09, f-031-AT-14, f-031-AT-15, f-031-AT-16, f-031-AT-30, f-031-AT-31, f-016-a-AT-03

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B1 public input: server validation, limit per address (D41), allowed domains, escaped output, signed links with expiry.
- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Trade. Links are signed by the server, expire, are checked server-side and disclose no contact data. Limit 20 an hour on the manage link. Data: bookings Personal.

## Comments
