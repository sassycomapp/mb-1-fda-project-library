---
title: "mb-1-fda-c23-app1-task-06-features-extract"
doc-id: "mb-d8c050ac"
updated: "2027-01-01"
type: record
aliases: ["mb-d8c050ac"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 06: the behaviour, server functions, roles and data of f-031 as Mybizz-FDA uses it

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\adr-local\adr-no-payments-and-no-money-records.md` > No payments and no money records in Mybizz-FDA

Lines 11 to 19. No payments in Mybizz-FDA; the from price is text

~~~~
Mybizz-FDA takes no customer payments and keeps no money records. It deviates from common aspect 6 on Stripe and from common aspect 11 on currency: no system currency, tax country or display currencies are set.

The reason is the business domain: a front desk answers enquiries and books meetings; Hard Rule 2 of the concept forbids payments.

## Consequences

- PCI DSS does not apply.
- The high-value enquiry threshold is a plain number, and a service's "from" price is the client's own text.
- The webhook and outbound-call rules of aspect 6 apply unchanged.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-031\specification.md` > 1.1 Set-up

Lines 17 to 19. Set-up

~~~~
1. Services → each service sets its duration, price, practitioners, meeting types, buffers, travel time, required room or equipment, group flag, payment option and cancellation terms, intake form, minimum notice (`min_notice_hours`, default 2) and booking window (`max_days_ahead`, default 90). Its images come from the media library (f-029); its video address shows through f-029's component. The `service_description` assist (f-022) writes the description. `save_service` also runs every check a product feature registers with `register_service_check(fn)`; `fn(service)` returns the fields it refuses, and the save is refused `invalid` with them.
2. Settings → Hours sets the business's opening hours (`availability_rules` with no practitioner) and closures; each practitioner's weekly hours and exceptions are set by the Owner or Manager, or by the practitioner for their own.
3. A practitioner is a user with `is_practitioner` (f-001), with photo, specialisations and `meeting_link`. The Owner or a Manager sets `is_practitioner` on the Users screen; each person edits their own photo, specialisations and `meeting_link` on their account (`save_practitioner`). Photo and specialisations are optional, since a team member's photo on a public page is their personal data; the public booking page shows the name, and the photo and specialisations when given.
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-031\specification.md` > 1.2 Free times

Lines 23 to 26. Free times and time zones

~~~~
1. `get_free_times(service, practitioner_or_any, date_from, date_to, places)` returns start times on the quarter hour that satisfy rule 1, for at most 31 days per call. For `at_customer` it reserves the service's travel time before and after; for a group service it returns the sessions with places left instead.
2. Busy time comes from: confirmed and pending bookings with their buffers and travel times, availability exceptions, the business's closures, and the practitioner's Google busy times (1.8).
3. With "any available", a time is free when at least one practitioner who delivers the service is free; at booking, the free practitioner with the fewest bookings that day is chosen, then by name.
4. The public booking page shows times in the visitor's own time zone, named, with a switch to the business's; in-person meetings show the business's time zone.
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-031\specification.md` > 1.3 Booking

Lines 30 to 31. The booking flow and its errors

~~~~
1. The flow: service → practitioner or "any available" → time (or session and places) → meeting type (and address for `at_customer`) → details (name, email, phone; pre-filled for a signed-in customer) → intake form when the service has one → notes → the payment option, with the alternatives of the price rules (1.10) → the f-026 acceptance box → confirm, whose button reads f-037's `book_and_pay` when the booking is paid at booking (f-037 specification 1.2 step 9).
2. `create_booking(...)` runs in one transaction: re-checks the slot, practitioner, resource and places (rule 4); on a clash returns `slot_taken` with the nearest free times; creates or updates the contact (f-016 `find_or_create_contact`, `add_contact_event`); records the source and the `utm_*` values from the page (f-020 rule 2, f-028), and `lead_id` when the booking follows a lead; calls f-026 `record_acceptance`; creates the booking with `booking_number` `BK-{year}-{sequence}`; for a group booking adds the places to `places_taken`.
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-031\specification.md` > 1.5 Statuses

Lines 47 to 56. Statuses

~~~~
| From | To | When |
|---|---|---|
| `pending` | `confirmed` | Payment succeeds, or the team confirms |
| `pending` | `cancelled` | The hold expires, or it is cancelled |
| `confirmed` | `completed` | The team marks it; f-032 invoices `on_the_day` or the deposit balance; event `booking_completed` |
| `confirmed` | `no_show` | The team marks it; recorded on the contact; event `booking_no_show` |
| `confirmed` | `cancelled` | Cancelled by the customer or the business |
| `cancelled` | `confirmed` | Only the late payment of 1.4 step 2 |

`completed` and `no_show` are final. `booking_completed` is fired with the booking's id as the occurrence and `fields` `service_name`, `team_member_id` and `service_id`, for f-021's follow-up and f-024's review request (f-021 rule 5, f-024 specification 1.1).
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-031\specification.md` > 1.6 Reschedule and cancel

Lines 62 to 65. Reschedule and cancel; the parts on refunds do not apply in Mybizz-FDA

~~~~
1. The manage link `/booking/{token}` carries a random token kept in `bookings.manage_token`, so that every email can carry the link; it is valid until the booking's start. Calls count against `check_rate("booking_manage:"+IP hash, 20, 1 hour)` (f-009).
2. The customer reschedules or cancels there or in the portal's My Bookings until `free_cancel_hours` before the start; after it the page shows the business's contact details. A reschedule moves the booking in one transaction with the checks of rule 4 and sends a new invite.
3. Cancellation: the slot, resource and places are freed; refunds follow rule 9 through f-032 `refund_payment`; a session paid through a price rule (1.10) returns to its package or allowance, which counts only bookings that are not cancelled; event `booking_cancelled`; an updated invite cancels the calendar entry.
4. The business cancels or reschedules from the booking at any time. `cancel_booking` takes `requested_by`: `business` refunds anything paid in full; `customer` (the customer asked the business to cancel) refunds by rule 9.
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-031\specification.md` > 1.9 Group sessions, resources and recurring bookings

Lines 90 to 90. Recurring bookings

~~~~
3. Recurring bookings (f-031.6): after a confirmed appointment the customer or the team may repeat it weekly, every two weeks or monthly until a date at most 12 months ahead; `recurring_series` holds the pattern; each occurrence is a booking created in one transaction; occurrences that clash are listed to be moved. Cancelling the series cancels its future occurrences. Nothing is charged at Checkout or invoiced when the series is made: an occurrence with a price to pay takes `payment_option` `on_the_day`, is invoiced when completed with the service's payment terms, and is paid on the day or against that invoice.
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-031\specification.md` > 1.11 The calendar

Lines 98 to 101. The calendar

~~~~
1. Sales & Operations → Bookings → Calendar shows month, week (seven days across, times down) and day views, with practitioner and resource filters, and a status legend.
2. `get_calendar_items(start, end, practitioner, resource, show_cancelled)` returns only the bookings, sessions and blocked periods of the visible period, as plain items with a status and never a colour; for Staff the practitioner is always the signed-in user. The open calendar refreshes every 60 seconds.
3. Selecting a booking opens it; selecting an empty slot starts a booking with the practitioner, date and time filled in (Owner, Manager, Admin).
4. The colours come from the status tokens of `DESIGN.md` (f-010); each product's forms are built by `mb-form-builder`.
~~~~

### 9. `C:\dev\project-library-global\shared-features\shared-f-031\specification.md` > 2. Server functions

Lines 112 to 132. Functions, roles and errors a screen must show

~~~~
## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_free_times` | Anyone | Service, practitioner, dates, places | Times or sessions | `invalid` |
| `create_booking` | Anyone; team members for others | Booking fields | Booking, checkout | `slot_taken`, `invalid`, `acceptance_needed` |
| `get_booking_by_token`, `reschedule_by_token`, `cancel_by_token` | Anyone with the link | Token, time | Booking | `not_found`, `window_passed`, `slot_taken`, `rate_limited` |
| `confirm_booking`, `complete_booking`, `mark_no_show`, `cancel_booking`, `reschedule_booking` | Owner, Manager, Admin; Staff for their own (`complete_booking`: also from a member check-in, f-052) | Booking; `cancel_booking` also `requested_by` | Booking | `invalid_status`, `slot_taken` |
| `get_calendar_items` | Team members | Period, filters | Items | — |
| `save_service`, `save_availability`, `save_exception`, `save_resource`, `save_group_session`, `save_intake_form` | Owner, Manager; practitioners for their own hours | Fields | Row | `invalid` |
| `create_recurring_series`, `cancel_recurring_series` | Customer for their own; Owner, Manager, Admin; Staff for their own | Booking, pattern, end | Series, clashes | `invalid` |
| `connect_calendar`, `disconnect_calendar` | The team member | — | Google's sign-in address; — | `oauth_failed` |
| `open_group_sessions` | Anyone | Service | Sessions with places left | — |
| `list_services` | Team members | — | Services, intake forms and practitioners | `not_allowed` |
| `get_availability` | Owner, Manager; Admin and Staff their own | Practitioner, or none for opening hours | Weekly rows and dated exceptions | `not_allowed` |
| `get_booking` | Team members; Staff their own | `booking_id` | The booking and its series | `not_allowed`, `not_found` |
| `save_practitioner` | Owner, Manager for `is_practitioner`; each team member for their own photo, specialisations and `meeting_link` | `user_id`, fields | — | `not_allowed`, `invalid` |
| `get_booking_page` | Anyone | Practitioner, optional | Active services, practitioners, intake fields, time zone | `not_found`, `rate_limited` |
| `get_calendar_connection` | Team members, own | — | `connected` | `not_allowed` |

Server-only: `on_booking_paid` (f-032), `register_booking_price_rule`, `register_service_check`, the tasks `release_expired_holds` (every 5 minutes), `send_booking_reminders` (every 15 minutes), `renew_calendar_watches` (daily), the Google watch endpoint, and the management action `connect_calendar_code`.
~~~~

### 10. `C:\dev\project-library-global\shared-features\shared-f-031\scope.md` > Rules

Lines 37 to 37. Who sees which bookings in the calendar

~~~~
10. The calendar shows bookings, group sessions and blocked times by month, week and day. The Owner, Managers and Admins see every practitioner; Staff see only their own bookings, enforced on the server.
~~~~

### 11. `C:\dev\project-library-global\shared-features\shared-f-026\scope.md` > f-026.3 Consent records

Lines 42 to 42. The acceptance box on the public booking page

~~~~
9. At every point where a customer enters an agreement with the business, the customer ticks one box, never ticked in advance, accepting the published Terms and Conditions and confirming the published Privacy Policy has been read; the agreement does not proceed without it. Where neither is published, no box shows.
~~~~

### 12. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-concept.md` > f-043 Business profile, knowledge and saved replies

Lines 114 to 114. What the service catalogue of Mybizz-FDA holds

~~~~
- Service catalogue: name, duration, "from" price, delivery expectation, ideal client, qualifying questions and the team members who deliver the service.
~~~~

### 13. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\application-schema.md` > `services`

Lines 720 to 721. services: pricing_model and price

~~~~
| `pricing_model` | string | `duration` (time slots) / `unit` (delivered work, ordered, no slot) |
| `price` | number | In the system currency, excluding tax |
~~~~

### 14. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\application-schema.md` > `services`

Lines 743 to 746. services: from_price, delivery expectation, ideal client, qualifying questions

~~~~
| `from_price` | string | Price text as the client approves it, e.g. "from £300" |
| `delivery_expectation` | string |  |
| `ideal_client` | string |  |
| `qualifying_questions` | simpleObject | List of strings |
~~~~

## Conflicts

- `C:\dev\project-library-global\shared-features\shared-f-031\screens.md` > ServicesForm and `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\adr-local\adr-no-payments-and-no-money-records.md` > Consequences: ServicesForm and PublicBookingForm use the column price, shown to customers as text; the ADR says the from price is the client own text, and the schema has price as a number in the system currency (which Mybizz-FDA does not set) and from_price as the text
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-concept.md` and `C:\dev\project-library-global\shared-features\shared-f-031\screens.md` > ServicesForm: The concept puts delivery expectation, ideal client and qualifying questions in the service catalogue; ServicesForm has no field for them
