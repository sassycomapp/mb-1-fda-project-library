---
title: "15: Services and availability"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-a4831a45"
updated: "2026-12-27"
---

## Description

Services, weekly hours, exceptions, intake forms and the slot calculation (buffer, notice, window, travel), in UTC.

Marking who takes bookings: adds to `settings.UsersForm` the Owner's and Manager's "Takes bookings" choice, and to `settings.AccountForm` the person's own optional photo, specialisations and video link (`save_practitioner`).

- **Feature:** f-031.1; folder `shared-features\shared-f-031\`
- **Forms:** services.ServicesForm, bookings.AvailabilityForm, settings.BookingTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** save_service, save_availability, save_exception, save_intake_form, get_free_times, list_services, get_availability, save_practitioner
- **Tables:** services, availability_rules, availability_exceptions, booking_metadata_schemas, users
- **Depends on:** 07

### Acceptance tests

f-031-AT-01, f-031-AT-02, f-031-AT-05, f-031-AT-39, f-031-AT-40

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Trade. Data: booking set-up; services and slots public, the rest internal; life of instance. Export duty: CSV (ticket 36). Server package `pytz` confirmed here.

## Comments
