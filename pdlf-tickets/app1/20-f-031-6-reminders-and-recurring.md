---
title: "20: Reminders and recurring bookings"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-d21da1af"
updated: "2026-12-28"
type: ticket
tags: ["bookings", "messages", "screens"]
aliases: ["mb-d21da1af"]
---

## Description

The 24-hour and 1-hour reminders, and recurring bookings.

- **Feature:** f-031.1, f-031.6; folder `shared-features\shared-f-031\`
- **Forms:** bookings.RecurringForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** create_recurring_series, cancel_recurring_series, send_booking_reminders (server only)
- **Tables:** bookings, recurring_series
- **Depends on:** [[[mb-1-fda-project-library:pdlf-tickets/app1/19-f-031-1-public-booking-and-manage|19]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/19-f-031-1-public-booking-and-manage.md)

### Acceptance tests

f-031-AT-13, f-031-AT-28

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Trade. Data: series Personal, contact life. Export duty: CSV (ticket 36).

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Built from:** [[[default:shared-features/shared-f-031/scope|the f-031 scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-031/specification|specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md); [[[default:shared-features/shared-f-031/shared-f-031-schema]]](C:/dev/project-library-global/shared-features/shared-f-031/shared-f-031-schema.md); [[[default:shared-features/shared-f-031/screens|screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md); [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md) (the plan).
- **Uses:** [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables); the tickets under "Depends on".
- **Tested by:** [[[default:shared-features/shared-f-031/tests|the f-031 tests]]](C:/dev/project-library-global/shared-features/shared-f-031/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** bookings; messages; screens.

## Comments
