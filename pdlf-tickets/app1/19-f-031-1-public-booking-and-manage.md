---
title: "19: Public booking and manage link"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-b2466463"
updated: "2026-12-28"
type: ticket
tags: ["bookings", "website pages", "screens", "security"]
aliases: ["mb-b2466463"]
---

## Description

Public pages `/book` and `/book/{team member}` with signed links (D13), the acceptance box, the manage link for reschedule and cancel, and the instance's public footer (D14).

- **Feature:** f-031.1; folder `shared-features\shared-f-031\`
- **Forms:** bookings.PublicBookingForm, bookings.ManageBookingForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** create_booking (visitor), get_booking_by_token, reschedule_by_token, cancel_by_token, get_booking_page
- **Tables:** bookings, consents, rate_limits
- **Depends on:** [[[mb-1-fda-project-library:pdlf-tickets/app1/16-f-026-policies-and-consent|16]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/16-f-026-policies-and-consent.md), [[[mb-1-fda-project-library:pdlf-tickets/app1/17-f-018-2-email-sending|17]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/17-f-018-2-email-sending.md), [[[mb-1-fda-project-library:pdlf-tickets/app1/18-f-031-1-calendar-and-bookings|18]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/18-f-031-1-calendar-and-bookings.md)

### Acceptance tests

f-031-AT-09, f-031-AT-14, f-031-AT-15, f-031-AT-16, f-031-AT-30, f-031-AT-31, f-016-a-AT-03

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B1 public input: server validation, limit per address (D41), allowed domains, escaped output, signed links with expiry.
- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Trade. Links are signed by the server, expire, are checked server-side and disclose no contact data. Limit 20 an hour on the manage link. Data: bookings Personal.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B1, B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system); [[[mb-1-fda-project-library:adr-local/adr-no-payments-and-no-money-records]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/adr-local/adr-no-payments-and-no-money-records.md) (no payment fields).
- **Built from:** [[[default:shared-features/shared-f-031/scope|the f-031 scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-031/specification|specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md); [[[default:shared-features/shared-f-031/shared-f-031-schema]]](C:/dev/project-library-global/shared-features/shared-f-031/shared-f-031-schema.md); [[[default:shared-features/shared-f-031/screens|screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md); [[[mb-1-fda-project-library:features/mb-1-fda-f-016-a/scope|the f-016-a scope]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/features/mb-1-fda-f-016-a/scope.md) (lead stages); [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md) (the plan).
- **Uses:** [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables); the tickets under "Depends on".
- **Tested by:** [[[default:shared-features/shared-f-031/tests|the f-031 tests]]](C:/dev/project-library-global/shared-features/shared-f-031/tests.md); [[[mb-1-fda-project-library:features/mb-1-fda-f-016-a/tests|the f-016-a tests]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/features/mb-1-fda-f-016-a/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** bookings; website pages; screens; security.

## Comments
