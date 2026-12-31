---
title: "mb-1-fda-c23-app1-task-06-extract"
doc-id: "mb-5eba7e35"
updated: "2027-01-01"
type: record
aliases: ["mb-5eba7e35"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Task: 23 mb-1-fda app1 --ticket 15 --ticket 18 --ticket 19 --ticket 20 --ticket 21
- Booking: f-031 (8 forms). It produces: the review section of f-031. Scope: every new and changed form of f-031. No other feature. Finding f-010-35 stands as recorded; review the forms as the layouts are once it is corrected, with the top app bar at every width, and write no second finding for the missing bar.

## Passages

### 1. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-test-spec.md` > Step 23: Design review — Test Specification

Lines 10 to 20. What the step must prove

~~~~
**Proves:** Every new or changed screen requirement was reviewed for usability, theme usage, accessibility and the always-available controls, and every finding is recorded with its severity.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\c23\`; every result is recorded in `{slug}-c23-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | The entry record is complete and Step 22 is complete. |
| DC-16 | Theme usage: every element of every `new` and `changed` screen requirement was compared with every component that the theme's `usage-guide.md` names, and each better-fitting component found is a high finding. |
| Review complete | Every `new` and `changed` screen requirement in the index has its review entry; every finding has its element, proposed correction, severity and whether it changes what the screen does or who may use it. |

**On failure:** The missing review entries are written before the step ends.
~~~~

### 2. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-reference.md` > 2. The reviews

Lines 20 to 26. What the review of one feature does

~~~~
Review only the `new` and `changed` forms, one feature at a time; the design review shows which features are finished ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Long Steps and Resuming). For each feature, items 4 to 7:

4. Run `/plan-design-review` on the feature's screen requirements and `DESIGN.md`, with the fixed answers in the configuration. Write its ratings and each gap it finds into the design review as findings.
5. Compare every element with every component of the theme, which `usage-guide.md` names in its sections 6 and 7, each with what it is for. Where another component may fit better, compare the two by their entries in `base-inventory.md`, which the Librarian supplies. For each element a better-fitting theme component would serve, write a high finding naming that component and why it fits better.
6. Check every screen requirement against the UI standards sections 12 and 13, and write each gap as a finding.
7. Give every finding its requirement, element, proposed correction and severity, by the severity table in the configuration, and say whether the correction changes what the screen does or who may use it. Ask David to rate any finding the table does not settle.
8. Change no screen requirement.
~~~~

### 3. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Severity

Lines 49 to 55. The severity table

~~~~
## Severity

| Severity | When |
|---|---|
| High | A theme-usage finding; a broken rule of `spec-ui-standards`; a flow that cannot be completed |
| Medium | A usability gap that slows or confuses the user |
| Low | A refinement |
~~~~

### 4. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Fixed answers for `/plan-design-review`

Lines 87 to 89. Fixed answers: each gap is a finding, nothing is edited, one round

~~~~
| Each issue in the seven passes, and each unresolved design decision: which remedy | Not put to David: record it as a finding with the skill's recommended remedy, and apply nothing |
| Another round of review, or "good enough, move on" | One round; record the ratings once |
| Edits to the plan or to `DESIGN.md`, and the report section in the plan file | None: findings and ratings go to the design review, with `DESIGN.md` kept in PDLF's form |
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\design-doc.md` > f-031 Booking and scheduling — trade

Lines 289 to 296. Approved intent: the parts, rules and tables of f-031 that Mybizz-FDA uses and does not use

~~~~
- Home: shared-features/shared-f-031. Parts used: f-031.1, .2, .6. Not .3, .4, .5.
- Rules: 1 server computes slots; 2 assigned member first, becomes assigned; 3 meeting types, video links; 4 no double booking; 5 statuses, never deleted; 6 free booking confirmed at once; 7 invite, manage link, two reminders; 8 reschedule or cancel by link; 10 calendar, Staff own only; 11 optional Google busy-time sync; 14 recurring, at most 12 months; 16 acceptance, source, contact.
  - Not: 9 (refunds; no payments), 12 (.3), 13 (.4), 15 (price rules of other products). Also not: room/equipment/places wording in 1 and 4, paid path in 6 and 14, portal in 8.
- Specification: 1.1 Set-up; 1.2 Free times; 1.3 Booking (no payment, f-037, voice form, "Create your account"); 1.5 Statuses; 1.6 Reschedule and cancel (manage link only, no refunds); 1.7 Reminders; 1.8 Google Calendar; 1.9 step 3 Recurring; 1.11 The calendar; 1.12 Figures (summaries, f-012 usage, f-016, f-009, f-003 `team` check, f-021 events, f-026; not f-023, f-025, f-029, f-036, f-037, sample rows; of the assists only service_description); 2 to 6. Not 1.4, 1.10, 1.9 steps 1 and 2.
- Tables: services, availability_rules, availability_exceptions, booking_metadata_schemas, bookings, service_performance, practitioner_performance, calendar_connections, recurring_series. Not group_sessions, resources. Link columns to tables mb-1-fda does not apply are left out (authoritative-schema.md rule).
- Tests: AT-01 to 09, 13 to 16, 20 to 24, 28, 30 to 32, 36, 38. Not 10 to 12, 17 to 19, 25 to 27, 29, 33 to 35, 37.
- Decisions: no folder (suite decisions 13 and 26). Open provider checks: research.md section 3 (Meet link on an app-made calendar; watch on a moved event).
- Design note: the nav (architecture reference section 9) has no "Services" item; put service set-up under Knowledge or Settings.
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\15-f-031-1-services-and-availability.md` > Description

Lines 15 to 15. Ticket 15

~~~~
Services, weekly hours, exceptions, intake forms and the slot calculation (buffer, notice, window, travel), in UTC.
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\18-f-031-1-calendar-and-bookings.md` > Description

Lines 15 to 15. Ticket 18

~~~~
The team calendar (month, week, day), booking by the team, statuses, one-transaction slot check, confirmation email with calendar invite, `register_summary` figures and the `bookings` events. Raises no queue item here.
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\19-f-031-1-public-booking-and-manage.md` > Description

Lines 15 to 15. Ticket 19

~~~~
Public pages `/book` and `/book/{team member}` with signed links (D13), the acceptance box, the manage link for reschedule and cancel, and the instance's public footer (D14).
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\21-f-031-2-google-calendar.md` > Description

Lines 15 to 15. Ticket 21; its form, My calendar, is f-001

~~~~
Each team member connects their Google Calendar through the Mgmt relay; busy times, the Mybizz bookings calendar, Meet links, watch channels and disconnect. Raises `booking_changed` items through `raise_item`, completed by ticket 26.
~~~~

### 10. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-architecture-reference.md` > 9. Navigation

Lines 230 to 230. What a customer sees: the public pages

~~~~
- Customers never see the team app. They see the web form and chat bubble on the client's website (section 11) and the instance's public pages: Privacy Policy, Terms, booking (`/book`, `/book/{team member}`), manage-booking and holding pages.
~~~~

### 11. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Mybizz-FDA App 1: screen requirement index

Lines 36 to 38. Forms of ticket 15, state and help videos

~~~~
| 22 | services.ServicesForm | 15 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | services_add | yes |
| 23 | bookings.AvailabilityForm | 15 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | availability_set | yes |
| 24 | settings.BookingTab | 15 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | settings_hours | yes |
~~~~

### 12. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Mybizz-FDA App 1: screen requirement index

Lines 45 to 49. Forms of tickets 18 to 20, state and help videos

~~~~
| 31 | bookings.CalendarForm | 18 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | calendar_overview | yes |
| 32 | bookings.BookingForm | 18 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | booking_new, booking_manage | yes |
| 33 | bookings.PublicBookingForm | 19 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | public_booking | yes |
| 34 | bookings.ManageBookingForm | 19 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | public_manage_booking | yes |
| 35 | bookings.RecurringForm | 20 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | booking_repeat | yes |
~~~~

### 13. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1501 to 1505. Roles of the calendar, services, availability and public forms

~~~~
  bookings.CalendarForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  services.ServicesForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  bookings.AvailabilityForm: {Owner: all, Manager: all, Admin: own, Staff: own, Customer: none, SignedOut: none}
  bookings.PublicBookingForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  bookings.ManageBookingForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
~~~~

### 14. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1521 to 1521. Roles of BookingTab

~~~~
  settings.BookingTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
~~~~

### 15. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1525 to 1526. Roles of BookingForm and RecurringForm

~~~~
  bookings.BookingForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  bookings.RecurringForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
~~~~

### 16. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Setting up

Lines 21 to 21. UF-04

~~~~
| UF-04 Change settings | Owner, Manager | Settings, one tab for each subject: profile, colours, language, email, channels, booking, legal pages (07, 08, 16, 17) | Saved and audited |
~~~~

### 17. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Enquiry to booking

Lines 31 to 32. UF-13 and UF-14

~~~~
| UF-13 Book a time (CF-1) | Visitor | Follow the link in the reply, choose service and time, accept the terms, confirm (19) | One booking, confirmation email, follow-up stops |
| UF-14 Change a booking | Visitor | Manage link: reschedule or cancel (19) | The booking and calendar are updated |
~~~~

### 18. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Day to day

Lines 41 to 41. UF-21

~~~~
| UF-21 Run the calendar | Team | Set services and hours, view the calendar, book, mark completed or no-show, connect Google Calendar (15, 18, 20, 21) | Bookings are current |
~~~~

## Conflicts

- `C:\dev\project-library-global\specifications-global\spec-anvil-spec-table.md` > 2.3 Button Hierarchy and `C:\dev\project-library-global\shared-features\shared-f-031\screens.md` > ServicesForm: Cancel is outlined in the specification table and a text button on ServicesForm
- `C:\dev\project-library-global\specifications-global\spec-anvil-spec-table.md` > 1.5 Sidesheet Specification and `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > AdminLayout: The specification table puts the sidesheet and the admin interface on NavigationRailLayout; f-010 builds the layouts on NavigationDrawerLayout, and the usage guide says both layouts hold a side sheet

## Out of date

- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\design-doc.md` > f-031 Booking and scheduling — trade: Its design note says the navigation has no Services item; the AdminLayout screen of f-010 has nav_services, and finding f-010-2 keeps it

## Considered and left out

- `C:\dev\project-library-global\shared-features\shared-f-001\screens.md`: Takes bookings on UsersForm and My calendar on AccountForm are f-001 forms, reviewed by task 3
- `C:\dev\project-library-global\shared-features\shared-f-031\tests.md`: Tests of the built feature, not of the design review; ask for one where a behaviour is in doubt

## On the reading list and not quoted

- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\threat-model.md`: governs: ticket 15; governs: ticket 18; governs: ticket 19; governs: ticket 20; governs: ticket 21
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\20-f-031-6-reminders-and-recurring.md`: ticket 20
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\ticket-list.md`: the run's tickets
- `C:\dev\project-library-global\adr-global\adr-real-time-and-background-tasks.md`: governs: f-031
- `C:\dev\project-library-global\adr-global\adr-timezone-utc-storage-display-conversion.md`: governs: f-031
- `C:\dev\project-library-global\docs-platform\authoritative-schema.md`: governs: f-031
- `C:\dev\project-library-global\docs-platform\project-suite-scope\mybizz-feature-register.md`: governs: f-031
- `C:\dev\project-library-global\docs-platform\project-suite-scope\mybizz-suite-decisions.md`: governs: f-031
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-data-table-creation.md`: governs: f-031
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-server-function.md`: governs: f-031
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-third-party-integration.md`: governs: f-031
- `C:\dev\project-library-global\security-global\threat-models\sec-business-logic-race-conditions.md`: governs: f-031
- `C:\dev\project-library-global\security-global\threat-models\sec-third-party-calendar-access.md`: governs: f-031
- `C:\dev\project-library-global\shared-features\shared-f-031\research.md`: feature f-031 (ticket 15); feature f-031 (ticket 18); feature f-031 (ticket 19); feature f-031 (ticket 20); feature f-031 (ticket 21)
- `C:\dev\project-library-global\shared-features\shared-f-031\shared-f-031-readme.md`: feature f-031 (ticket 15); feature f-031 (ticket 18); feature f-031 (ticket 19); feature f-031 (ticket 20); feature f-031 (ticket 21)
- `C:\dev\project-library-global\shared-features\shared-f-031\shared-f-031-schema.md`: built from: ticket 15; feature f-031 (ticket 15); built from: ticket 18; feature f-031 (ticket 18); built from: ticket 19; feature f-031 (ticket 19); built from: ticket 20; feature f-031 (ticket 20); built from: ticket 21; feature f-031 (ticket 21)
- `C:\dev\project-library-global\specifications-global\spec-security.md`: governs: f-031
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-explainer.md`: the step's own file; named in the text of Step 23
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-learnings.md`: the step's own file
- `C:\pdlf\pdlf-library\specifications-local\spec-artifact-handover.md`: governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-bft.md`: the step's BFT checkpoint
- `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md`: how every step runs; governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-skill-context-pack.md`: governs: Step 23; inputs: Context pack
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\features\mb-1-fda-f-016-a\scope.md`: built from: ticket 19
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\test-plan.md`: tested by: ticket 15; tested by: ticket 18; tested by: ticket 19; tested by: ticket 20; tested by: ticket 21
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\features\mb-1-fda-f-016-a\tests.md`: tested by: ticket 19
- `C:\dev\project-library-global\shared-features\shared-f-018\tests.md`: tested by: ticket 18
