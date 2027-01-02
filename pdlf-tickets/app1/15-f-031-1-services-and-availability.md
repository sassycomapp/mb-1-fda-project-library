---
title: "15: Services and availability"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-a4831a45"
updated: "2027-01-02"
type: ticket
tags: ["bookings", "database", "screens", "access and roles"]
aliases: ["mb-a4831a45"]
---

## Description

Services, weekly hours, exceptions, intake forms and the slot calculation (buffer, notice, window, travel), in UTC.

Marking who takes bookings: adds to `settings.UsersForm` the Owner's and Manager's "Takes bookings" choice, and to `settings.AccountForm` the person's own optional photo, specialisations and video link (`save_practitioner`).

- **Feature:** f-031.1; folder `shared-features\shared-f-031\`
- **Forms:** services.ServicesForm, bookings.AvailabilityForm, settings.BookingTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** save_service, save_availability, save_exception, save_intake_form, get_free_times, list_services, get_availability, save_practitioner
- **Tables:** services, availability_rules, availability_exceptions, booking_metadata_schemas, users
- **Depends on:** [[[mb-1-fda-project-library:pdlf-tickets/app1/07-f-004-settings-and-business-profile|07]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/07-f-004-settings-and-business-profile.md)

### Acceptance tests

f-031-AT-01, f-031-AT-02, f-031-AT-05, f-031-AT-39, f-031-AT-40, f-031-AT-41

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Trade. Data: booking set-up; services and slots public, the rest internal; life of instance. Export duty: CSV (ticket 36). Server package `pytz` confirmed here.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system); [[[mb-1-fda-project-library:adr-local/adr-no-payments-and-no-money-records]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/adr-local/adr-no-payments-and-no-money-records.md) (no payment fields).
- **Built from:** [[[default:shared-features/shared-f-031/scope|the f-031 scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-031/specification|specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md); [[[default:shared-features/shared-f-031/shared-f-031-schema]]](C:/dev/project-library-global/shared-features/shared-f-031/shared-f-031-schema.md); [[[default:shared-features/shared-f-031/screens|screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md); [[[default:shared-features/shared-f-001/screens|the f-001 screens]]](C:/dev/project-library-global/shared-features/shared-f-001/screens.md) (`settings.UsersForm`, `settings.AccountForm`); [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md) (the plan).
- **Uses:** [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables); the tickets under "Depends on".
- **Tested by:** [[[default:shared-features/shared-f-031/tests|the f-031 tests]]](C:/dev/project-library-global/shared-features/shared-f-031/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** bookings; database; screens; access and roles.

## Comments
