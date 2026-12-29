---
title: "18: Calendar and bookings"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-cf7ef27e"
updated: "2026-12-28"
type: ticket
tags: ["bookings", "messages", "screens", "access and roles"]
aliases: ["mb-cf7ef27e"]
---

## Description

The team calendar (month, week, day), booking by the team, statuses, one-transaction slot check, confirmation email with calendar invite, `register_summary` figures and the `bookings` events. Raises no queue item here.

- **Feature:** f-031.1; folder `shared-features\shared-f-031\`
- **Forms:** bookings.CalendarForm, bookings.BookingForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** create_booking (team), confirm_booking, complete_booking, mark_no_show, cancel_booking, reschedule_booking, get_calendar_items, get_booking
- **Tables:** bookings, service_performance, practitioner_performance, daily_summary
- **Depends on:** [[[mb-1-fda-project-library:pdlf-tickets/app1/13-f-016-leads-and-stages|13]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/13-f-016-leads-and-stages.md), [[[mb-1-fda-project-library:pdlf-tickets/app1/15-f-031-1-services-and-availability|15]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/15-f-031-1-services-and-availability.md), [[[mb-1-fda-project-library:pdlf-tickets/app1/17-f-018-2-email-sending|17]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/17-f-018-2-email-sending.md)

### Acceptance tests

f-031-AT-03, f-031-AT-04, f-031-AT-07, f-031-AT-08, f-031-AT-20, f-031-AT-21, f-031-AT-32, f-031-AT-36, f-018-AT-25

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Trade. Data: bookings Personal, contact life; Staff own only. Export duty: CSV (ticket 36).

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Built from:** [[[default:shared-features/shared-f-031/scope|the f-031 scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-031/specification|specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md); [[[default:shared-features/shared-f-031/shared-f-031-schema]]](C:/dev/project-library-global/shared-features/shared-f-031/shared-f-031-schema.md); [[[default:shared-features/shared-f-031/screens|screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md); [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md) (the plan).
- **Uses:** [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables); the tickets under "Depends on".
- **Tested by:** [[[default:shared-features/shared-f-031/tests|the f-031 tests]]](C:/dev/project-library-global/shared-features/shared-f-031/tests.md); [[[default:shared-features/shared-f-018/tests|the f-018 tests]]](C:/dev/project-library-global/shared-features/shared-f-018/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** bookings; messages; screens; access and roles.

## Comments
