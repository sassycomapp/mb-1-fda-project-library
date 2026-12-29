---
title: "mb-1-fda-c21-app1-concept-check"
updated: "2026-12-27"
doc-id: "mb-b0fd66e0"
type: record
aliases: ["mb-b0fd66e0"]
---
# Concept check, run app1

## Status

Complete. 47 contradictions (C1 to C47) were found, each decided by David and corrected. No contradiction remains. The verdict is at the end.

## Fixed checks on the tickets

| Check | Before correction | After correction |
|---|---|---|
| Tables | Pass | Pass: every table a ticket names is in `application-schema.md` (55 tables) |
| Tests | Pass | Pass: 497 tests in the test plan, 480 in tickets, none in two tickets, every ticket test defined; the 17 in no ticket are the registration tests that run in Mgmt |
| Scope held | Pass apart from C38 | Pass |
| Receipts | Pass: `ts_report.py --check` for c17, c18, c19 and c20 (PR-05) | Unchanged |
| Access | Pass with the entries below | Pass with the entries below |
| Terms | Fail: C42 | Pass: `inbox.ThreadForm` and the file name of ticket 25 are code names and stay |
| Decisions | Fail: C18, C31, C38, C43 | Pass |

## Access entries for Step 22 to add

Named by a ticket and not in `access-matrix.yaml` under that name. Each form name is the ticket's (UI Standards section 4).

| Tickets | Server functions |
|---|---|
| 05 | `register_personal_data`, `register_summary`, `register_alert`, `raise_item`, `register_event`, `fire_event`, `reset_followup`, `is_restricted`, `is_live` |
| 07 | `set_platform_config` |
| 09 | `get_platform_secret`, `push_event` |
| 10 | `create_owner_account`, `register_usage`, `record_health`, `suspend`, `unsuspend` |
| 11 | `r2_service`, `register_archive`, `pre_release_backup`, `restore_from_backup`, `restore_drill`, `storage_check`, `backup_status` |
| 12, 16, 17 | `find_or_create_contact`, `record_acceptance`, `record_notice`, `send_email`, `email_pause` |
| 20, 21 | `send_booking_reminders`, `connect_calendar_code`, `renew_calendar_watches` |
| 26, 39 | `decide`, `push_notification`, `is_test_copy` |
| 29 | `process_inbound`, `retry_ses_events`, `purge_trash_and_spam` |
| 36, 40 | `exit_export`, `create_wizard_steps` |

Forms and settings tabs: those of tickets 01, 03, 04, 06 to 09, 12 to 18, 20 to 22, 25, 26, 28 to 34, 36, 38 and 40. Some are another name for a form already in the matrix, and Step 22 settles which.

## Changed since the first concept

Compared `design-doc-first-concept.md` with `design-doc.md`. Every difference has a recorded decision.

| Subject | Change | Step and decision |
|---|---|---|
| Business rules | Webchat shows the opt-out confirmation on screen; no email is sent | 12, Q1, D29 |
| Business rules | Web form and webchat stay off until the client publishes a Privacy Policy | 12, Q2, D30 |
| Business rules | Replies needing approval wait while the team area is suspended for non-payment | 12, Q3, D31 |
| Business rules | Draft handling, waiting-reply notices and unprocessed messages | 14, D32 to D35 |
| What is left out | Healthcare providers that need medical certification are not served | 14, D36 |
| Business rules | A lead holds its service as a key, with no link; claim before send; one intake module; trusted proxy ranges | 15, D37 to D43 |
| Business rules | The booking link is signed, expires and discloses no contact data | D13 as extended |
| Terms | "free times" reads "slots" | 16, glossary |
| Risks | EU representative added (legal advice, David) | 12 and 16 |

No difference in goals, users or features was found apart from D36.

## Features checked

Order: the ticket list's. "C" numbers are contradictions; C1 to C47 are corrected as written below.

| Feature | Tickets | State |
|---|---|---|
| f-010 | 01, 08 | Checked: C40 |
| f-006 | 02, 03, 04 | Checked: consistent. Test f-006-AT-09 (help menu on every page) sits in 03 although 04 builds the help menu; no correction needed |
| f-001 | 05, 06 | Checked: C1 to C3 |
| f-004 | 07 | Checked: C4 to C7 |
| f-002 | 09 | Checked: C8 |
| f-012 | 10 | Checked: C9, C10 |
| f-008 | 11, 36 | Checked: C11, C12 |
| f-016, f-016-a | 12, 13, 14 | Checked: C13 to C16 |
| f-031 | 15, 18 to 21 | Checked: C17, C18 |
| f-026 | 16 | Checked: C19 to C22 |
| f-018 | 17, 29 | Checked: C23, C24 |
| f-022 | 22 | Checked: C25, C26 |
| f-043 | 23 | Checked: C27 |
| f-048 | 24, 25 | Checked: C28, C47 |
| f-049 | 26 | Checked: C29, C30 |
| f-020 | 27 | Checked: C31, C32 |
| f-021 | 28 | Checked: C33 to C35 |
| f-044 | 30 | Checked: C32 |
| f-045 | 31 | Checked: C36 |
| f-046 | 32 | Checked: consistent apart from C5 |
| f-047 | 33 | Checked: consistent apart from C5 |
| f-007 | 35 | Checked: consistent (the notification of f-007-AT-11 depends on C30) |
| f-005 | 34 | Checked: C37 |
| f-009 | 37 | Checked: consistent apart from C26 |
| f-013 | 38 | Checked: consistent |
| f-011 | 39 | Checked: C38 |
| f-003 | 40 | Checked: C39, C41 |
| f-014 | 41 | Checked: consistent |

### f-001

- **C1.** Design D4 and UF-01: the home screen is the action queue. `shared-f-001` specification 1.4 step 4: "A team member lands on the Dashboard". Correction: shared text names the product's home screen (the Dashboard, or the action queue where the product has f-049).
- **C2.** `access-matrix.yaml` `invite_user` has `step_up: false`. The specification requires a fresh second factor when the role invited is Owner. Correction: matrix `step_up` covers the Owner-role case.
- **C3.** `update_my_account` is for any signed-in user. The matrix `writable_fields` of `users` gives Owner and Manager no `phone`, `language` or `tooltips_on` for their own account. Correction: add the three.

### f-004

- **C4.** Ticket 07 builds `settings.LanguageTab`. The f-004 tab table (specification 1.2) has no Language tab; f-006 specification 1.2 puts business language on the Business profile tab. Correction: remove `LanguageTab` from ticket 07 and the ticket list; business language is on `BusinessProfileTab`.
- **C5.** The matrix `settings_tabs` keys and roles differ from f-004 specification 1.2 (for example `Language`, `Website`, `Chat`, `FrontDesk`). Correction: the matrix uses the Mybizz-FDA tabs of that table: business_profile, palette, hours, users, email, webchat, approval, voice, legal_pages (Owner, Manager); legal_ack, channels, ai, data, plan_billing, vault, setup (Owner). The channel forms of tickets 25, 32 and 33 sit on `channels`.
- **C6.** D3: Mybizz-FDA has no currency. `shared-f-004` schema gives `front_desk_high_value` as "a number in the business currency". Correction: "in the business currency where the product has one, otherwise a plain number".
- **C7.** `shared-f-004` specification 1.5.3 has the management action `set_platform_config`. No ticket registers it. Correction: add it to ticket 07.

### f-002

- **C8.** Ticket 09 carries f-002-AT-12, which needs the Mgmt event, and `push_event` is built in ticket 10. Correction: ticket 09 builds the `push_event` seam with its test fake.

### f-012

- **C9.** Threat model B10 and the security criteria of tickets 10, 17, 21, 32, 35, 38 and 39 say management calls carry a Bearer token, a timestamp and an idempotency key. `shared-f-012` specification and ADR, `sec-management-service-authentication`, `spec-security-architecture` and the Mgmt library have the Bearer token only. Correction: B10 and those tickets read "Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited".
- **C10.** f-012-AT-15 asks for domain records in the setup wizard. The Mybizz-FDA wizard has no domain step (D1: Settings, Email). Correction: the test plan runs AT-15 from Settings, Email; the matrix places `request_domain_records` and `check_domain_records` in the email module.

### f-008

- **C11.** Ticket 11 carries tests of work built later: f-008-AT-13 (stored webhook payload; no webhook exists until ticket 17), AT-14 (audit history on `settings.DataTab`, built in 36) and AT-17 (exit export, built in 36). Correction: AT-13 to ticket 17; AT-14 and AT-17 to ticket 36, with `exit_export` in its server functions. Ticket 11 also names the backup status, storage check and restore drill functions.
- **C12.** D6: message-channel webhook payloads are not kept. `shared-f-008` rule 8 keeps every webhook payload 10 years. Correction: listed with the shared-document changes below.

### f-016 and its adaptation

- **C13.** The matrix `list_contacts` and `export_contacts` take segments, which Mybizz-FDA does not take. Correction: remove segments.
- **C14.** No ticket carries the adaptation tests f-016-a-AT-01 to AT-10. Correction: AT-01, 07, 08, 10 to ticket 12; AT-05 to 13; AT-02 to 26; AT-03 to 19; AT-04, 09 to 28; AT-06 to 32.
- **C15.** Ticket 12 carries f-016-AT-19 (erasure, f-009, ticket 37) and f-016-AT-06 (every sending task, complete at ticket 28). Correction: AT-19 to ticket 37; AT-06 to ticket 28.
- **C16.** `shared-f-016` specification section 2 lets Staff move, assign, set the next action of and archive their own leads. The matrix `writable_fields` of `leads` and ticket 13 give Staff stage and next action only. Correction: follow the specification (the adaptation leaves it unchanged), with `next_action_at`.

Also for Step 22: the matrix holds entries for parts not taken (`followups.TasksForm`, `list_tasks`, `list_runs` of f-021.2 and f-021.3; `capture.CaptureForm` and its functions of f-020.2). Correction: remove them, keeping what f-020.1 needs. The f-003 registration tests AT-01 to 08 and 28 to 36 are in no ticket because they run in Mgmt (f-003.1); the test plan should say so.

### f-031

- **C17.** Design 23.8: `release_expired_holds` is not scheduled, since there is no paid booking and no hold. Ticket 20 lists it. Correction: remove it from ticket 20 (and from the table of access entries above).
- **C18.** Mybizz-FDA takes no payments, groups or places. The matrix `create_booking` returns "Booking, checkout", `get_free_times` takes "places", and f-031-AT-32 says "the on-the-day amount is invoiced". Correction: remove all three.

### f-026

- **C19.** `shared-f-026` rule 3: every clause can be edited. Ticket 16: "Only the Privacy Policy clause is editable (D17)". D17 is about the product's own starting text. Correction: ticket 16 reads "The product's own suggested clause is the Privacy Policy clause; the AI line and the consent line are fixed screen texts (D17)".
- **C20.** D17: the Privacy Policy clause carries one sentence on the stored chat key. `legal-local/legal-policies.md` 7.1 has no such sentence. Correction: add to 7.1 "If you use our website chat, your browser stores a random key so that you can see the conversation again; it is removed 30 days after your last message."
- **C21.** `shared-f-026` rule 11 and specification 1.4 step 5 record that the Privacy Policy notice was shown (`record_notice`). No ticket builds it. Correction: add `record_notice` (server only) to ticket 16.
- **C22.** Ticket 16 carries f-026-AT-25, which needs the alert run of f-005 (ticket 34). Correction: AT-25 to ticket 34.

### f-018

- **C23.** Ticket 17 builds the client's own domain (D1) but names no `request_domain_records` or `check_domain_records`, nor the events endpoint or the `email_pause` action. Ticket 29 names only the inbound endpoint, not `process_inbound`, `retry_ses_events` or `purge_trash_and_spam`. Ticket 40 says the two domain functions are not built. Correction: add the functions to tickets 17 and 29; ticket 40 says they belong to ticket 17 (D1: Settings, Email), not to the wizard.
- **C24.** Ticket 17 carries tests of work built later: f-018-AT-02 (both endpoints) and AT-18 (archive), built in 29; AT-19 (erasure, ticket 37); AT-25 (makes a booking, ticket 18). Correction: move AT-02 and AT-18 to 29, AT-19 to 37, AT-25 to 18.

### f-022

- **C25.** Ticket 22 carries tests of work built later: f-022-AT-13 and AT-14 (drafting and the action queue, tickets 24 and 26), AT-20 (a menu of four assists; `faq` comes with ticket 23) and AT-27 (saved FAQ drafts, ticket 23). Correction: AT-13 and AT-14 to ticket 26; AT-20 and AT-27 to ticket 23.
- **C26.** Tickets built early need registrations whose owner comes later: figures (f-016-AT-17 in ticket 13, f-022-AT-18 in 22) and alerts need f-005 (ticket 34), with `register_summary` named only in ticket 18; personal data needs f-009 (ticket 37). Ticket 11 raises `backup_failed` items, and the `raise_item` seam is first named in ticket 21. No ticket says who builds these seams first. Correction: ticket 05, which already builds the other common seams, builds `register_personal_data`, `register_summary`, `register_alert`, `raise_item`, `register_event`, `fire_event`, `reset_followup`, `is_restricted` (f-009, called from ticket 22 on) and `is_live` (f-003, called by the public pages of tickets 19, 27 and 30); tickets 37, 34, 26, 28 and 40 complete them.

### f-043

- **C27.** Ticket 23 carries tests of work built later: f-043-AT-07 and AT-17 (drafting, ticket 24) and AT-15 (approval, ticket 26). Correction: AT-07 and AT-17 to ticket 24; AT-15 to ticket 26.

### f-048

- **C28.** Ticket 24 carries tests of work built later: f-048-AT-02, AT-21, AT-22 and AT-23 (approval and approval modes, ticket 26); ticket 25 carries AT-24 (erasure, ticket 37). Correction: move them to tickets 26 and 37.

### f-049

- **C29.** Ticket 26 carries f-049-AT-13 (silent SMS phone, ticket 33) and AT-19 (read on the dashboard, ticket 34). Correction: AT-13 to ticket 33, AT-19 to ticket 34.
- **C30.** `shared-f-012` specification takes the management action `push_notification` from the master template's notification system (`spec-mastertemplate-notification-system`), and D10 applies the `notifications` table. No ticket builds the action. Correction: ticket 26 builds `push_notification` and the in-app notices its own queue already needs.

### f-020

- **C31.** D18: there is no marketing consent box. Test plan f-020-AT-03 and AT-15 (and ticket 27) describe a consent box and its confirmation email. Correction: AT-03 checks that the Privacy Policy link is beside the form and that no consent box shows; AT-15 is removed from the test plan and ticket 27.
- **C32.** D30 (web form and webchat off until a Privacy Policy is published) and D29 (webchat shows the opt-out confirmation on screen, no email) have no acceptance test. Correction: add an adaptation test for each to the test plan, carried by tickets 27 and 30.

### f-021

- **C33.** The design document's f-021 entry times follow-ups with `leads.next_action_at`. D19, the schema and ticket 28 use `leads.followup_due_at`. Correction: the entry reads `followup_due_at`.
- **C34.** Ticket 28 builds `settings.FollowUpTab`. f-004 specification 1.2 and `shared-f-049` specification 1.1 put follow-up settings on the `approval` tab. Correction: ticket 28 adds them to `settings.ApprovalTab`.
- **C35.** D11: sample checks are not built, yet f-021-AT-04 includes a sample lead. Ticket 28 also carries AT-05 (WhatsApp, ticket 32) and runs CF-3 (STOP on each channel) before the SMS and WhatsApp channels exist. Correction: drop the sample lead from AT-04; AT-05 to ticket 32; CF-3 runs at ticket 33.

### f-044

Consistent apart from C32.

### f-045

- **C36.** The design document: voice is paid by Mybizz under the fair-use limits, and the client's AI ceiling stops its drafting spend. Ticket 31: "Voice cap counts with the AI ceiling". Correction: ticket 31 reads "Voice is paid by Mybizz and limited by the fair-use limits; the client's AI ceiling covers drafting only".

### f-005

- **C37.** Mybizz-FDA has no revenue card (design: rule 4 not applied). Ticket 34 and the test plan carry f-005-AT-09, which reads revenue. Correction: AT-09 runs on the `bookings` card.

### f-011

- **C38.** D11: test-copy checks are not built, and the design's f-011 entry leaves out the Enterprise test copy and its banner. Ticket 39 builds the test copy's effects: held emails, no bucket actions, test payment keys and a banner. Correction: ticket 39 builds `is_test_copy()`, answering False, and the hosting checks; the four effects and `activity_log` are removed from it, and f-018-AT-07 drops its test-copy recipient.

### f-003

- **C39.** D5: the wizard step `ai_line` follows `business_profile`. The design's f-003 entry lists `ai_line` last. Correction: the entry places it straight after `business_profile`.
- **C41.** `shared-f-003` specification section 2 has `create_wizard_steps`, called by Mgmt through the management endpoint. Ticket 40 does not build it. Correction: add it to ticket 40.

### f-010 (read again with f-003)

- **C40.** `shared-f-010` rule 3 and specification 1.3: the palette is chosen in the wizard's `palette` step. `shared-f-003` specification 1.4 gives Mybizz-FDA no `palette` step. Correction: shared text reads "in the setup wizard's `palette` step where the product has one, otherwise in Settings".

## Pairs compared

| Pair | Compared | Result |
|---|---|---|
| Design document and tickets | Each feature's entry and each decision D1 to D43 | C36, C38, C39, C46 |
| Design document and test plan | Tests named per feature, decisions with a behaviour | C31, C32, C44, C46 |
| Design document and access matrix | Functions, roles, fresh sign-in, fields, tabs | C2, C5, C10, C18, C43 |
| Design document and threat model | Boundaries against decisions D12, D13, D20, D23, D38 to D43 | C9, C45 |
| Design document and application schema | Tables per feature, columns of D19, D37, D40, tables of D10 | C33 |
| Design document and feature register | Features and parts Mybizz-FDA takes | Consistent |
| Design document and project ADRs | Payments, plan, email, booking data | C18, C31, C43 |
| Design document, user flows, flow diagrams | Home screen, wizard order, journeys | C39, C42; diagrams consistent |
| Design document and `DESIGN.md` | Palette, theme, tone, first screen | Consistent |
| Design document and glossary | Terms | C42 |
| Test plan and tickets | Every test ID and the work it needs at that ticket | C11, C14, C15, C22, C24, C25, C27, C28, C29, C35 |
| Test plan and access matrix | Functions and tabs the tests call | C44 |
| Test plan and user flows | Critical flows CF-1 to CF-4 | C35 (CF-3) |
| Test plan and threat model | Every test ID the model names exists | Consistent |
| Threat model and tickets | Each security criterion against its boundary | C9, C45 |
| Threat model and access matrix | Roles, fresh sign-in, export | Consistent apart from C2 |
| Access matrix and tickets | Every function and form a ticket names | See the entries for Step 22 |
| Access matrix and application schema | Fields and tables written | C3, C16 |
| Application schema and tickets | Every table a ticket names | Consistent |
| Ticket list and tickets | Order, forms, dependencies | C4, C26 |

## Contradictions across the whole application

- **C42.** Terms. The ticket list and UF-02 say "opening hours" (glossary: availability); UF-02's step of that name is the wizard's team and calendars step; ticket 15 says "free-time" (glossary: slot); ticket 25 says "thread" (glossary: conversation). Correction: use the glossary's words.
- **C43.** `adr-conversation-only-email`: no marketing consent is collected. The matrix `import_contacts` takes `marketing_consent`, and f-016-AT-12 gives a contact marketing consent. Correction: remove both.
- **C44.** D11 replaces tests of parts not taken. f-004-AT-03 calls the Payment gateways tab, which Mybizz-FDA does not have. Correction: it calls the AI tab, an Owner-only tab.
- **C45.** Threat model B8 and tickets 22, 23, 26 and 31 say "human approval of every reply". `shared-f-049` rule 3 sends client-approved fixed texts without approval in autonomous mode. Correction: "a person approves every reply the AI writes".
- **C46.** D15 (a booking message awaiting approval expires at the booking's start or cancellation), D16 (Admin and Staff see their `booking_changed` items) and D21 (the heartbeat reports channel status and the AI fallback) reach no ticket and no test. Correction: D15 and D16 to ticket 26, D21 to ticket 33, each with one test in the test plan.

## Found in the re-check

- **C47.** `shared-f-004` specification 1.2 puts the settings of f-048 on the `approval` tab (Owner, Manager) and gives the `channels` tab to f-020.1, f-046 and f-047 (Owner only). `shared-f-048` lets an Owner or Manager run `save_front_desk_settings`. Ticket 25 builds it on `settings.ChannelsTab`, where a Manager cannot go; the correction of C5 wrongly placed it there. Recommended correction: the two front desk settings sit on the Approval and follow-up tab, built by ticket 26; ticket 27, the first with channel content, builds `settings.ChannelsTab`. David's decision, 2026-12-27: "Yes, move them". Applied to tickets 25, 26, 27, the dependencies of 32 and 33, and the ticket list. The `category` of the two keys in `shared-f-004` schema stays `channels`: it groups stored keys and names no tab (the approval mode and follow-up keys, on the same tab, carry it too, and there is no `approval` category).

## Corrections applied

| Where | Contradictions |
|---|---|
| Tickets and ticket list | C4, C7 to C9, C11, C14 to C17, C19, C21 to C32, C34 to C36, C38, C41, C42, C45, C46, C47 |
| Test plan | C10, C11, C18, C31, C32, C37, C38, C43, C44, C46; the registration note; no segments (C13); no marketing consent in f-016-AT-06 as in AT-12 (C43) |
| Access matrix | C2, C3, C5, C10, C13, C16, C18, C43; entries of parts not taken removed |
| Threat model | C9, C45 |
| Design document | C33, C39 |
| User flows; `legal-local/legal-policies.md` | C42; C20 |
| Shared-document copies | C1, C6, C12, C40 and the table below |

New tests: f-012-AT-16 (D21), f-020-AT-18 (D30), f-044-AT-20 (D29), f-049-AT-21 (D15) and AT-22 (D16). f-020-AT-15 is removed.

## Shared-document changes the design decisions call for

`planned-work/design-corrections.md`, settled row by row. A change that holds only for Mybizz-FDA stays in this project library (the design document records it); a change that holds for every product is prepared for the shared document. They were prepared as copies; David approved them on 2026-12-27 and put them in place; each file was compared and matches. The `shared-f-010` specification also holds the tone text David approved at Step 20.

| Decisions | Settlement |
|---|---|
| D1, D5, D8, D14, D17, D18, D36 | Mybizz-FDA only: the design document holds them; the activation runbook already says D8 |
| D2, D19, D20, D23 | Already in the shared documents |
| D3 (C6), D4 (C1), D6 (C12), D9 | Prepared: f-004 schema, f-001, f-008 (scope, specification, ADR), f-003 |
| D12, D29, D30, D33, D34, D39, D40, D42, D43 | Prepared: f-048, f-044, f-020 |
| D32, D35, D38, D16 | Prepared: f-049 |
| D13, D15 | Prepared: f-031; D13's channel is recorded in `bookings.source`, so no table changes |
| D21, D22, D24, D25 | Prepared: f-012, f-022, f-018, f-013 and its billing ADR |
| D41 | Prepared: `spec-client-instance-hosting` |
| D28, D31 | Prepared: `data-mybizz-mgt` `fda-legal-policies.md` (records ten years, "for tax and accounting records", the reason David added; replies wait while suspended); the two providers are already named |
| Own instance, trial | Prepared: f-014 scope, `adr-tiers-model` |
| f-003.1 in Mgmt | Prepared: feature register |
| f-010 `palette` step (C40) | Prepared: f-010 scope and specification |
| D37 for quotes; `mb-5-mgmt` f-071, f-073, f-080 | Not documents of this run's concept (parts Mybizz-FDA does not take, or Mgmt's own library); they stay in `planned-work/design-corrections.md` for the project that takes them |

## Verdict

**No contradiction remains.** The concept is ready for the gate.

- The corrected documents were checked again: the ticket, test and table checks by script, the access matrix by its differences and by every ticket function name, and the wording of the removed items by search.
- The re-check before the security review found that tickets 07, 11, 26, 36 and 40 build actions Mgmt calls and carried no B10 criterion; it is added, completing C4, C7, C11, C30 and C41.
- All fixed checks pass; the features are exactly those of the feature register; every difference from the first concept has its decision.
- David copied the approved shared documents and legal terms into place; each file was compared and matches.
- Step 22 adds the entries listed above to the access matrix.

## Earlier matters closed before the gate

David decided each on 2026-12-27.

| Matter | Settlement |
|---|---|
| Step 17 ts-scan: ST-11 (three) and ST-14 failed on the starter screen and theme file | Fixed in `mb-1-fda-app1`, commit d6af7c7: theme heading for the plain label, `client_code/shared/translations` in the five languages, no pixel media query. `mb-1-fda-c21-app1-ts-scan.xml`: 43 passed, 0 failed, 2 review, 4 skipped. The screen loads on the local runtime at 1200 and 390 pixels with no error |
| Step 15 proposals 1 to 3: no security document for B5, B6, B7, B9 | `sec-inbound-messaging-providers`, `sec-third-party-calendar-access` and `sec-outbound-lookup-services` are in `project-library-global`; the threat model names them |
| `c18-config` said David runs the pull | Corrected in `pdlf` |
| `planned-work/enter-pdlf.md`, a finished task | Removed |

The two ts-scan review results are false alarms: the six columns hold token counts, a random link token, a sync position, an encrypted secret and a hash; the eight columns are clock times held as text and yes/no switches.

## For Step 31

- Ticket 01 replaces the starter layout `BaseLayout`, its placeholder title "My App" and the starter screen `Form1`.
- Ticket 02 completes `client_code/shared/translations`: `t_plural`, `formats.py`, `glossary.py`, the user's language and the `error_log` entry for a missing key.
