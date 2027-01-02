---
title: "Mybizz-FDA App 1: User Flows"
updated: "2027-01-02"
doc-id: "mb-79daaad5"
type: project
tags: ["screens"]
aliases: ["mb-79daaad5"]
---

# Mybizz-FDA App 1: user flows

Roles: Owner, Manager, Admin, Staff (the team), Customer and Visitor. Numbers in brackets are tickets in `pdlf-tickets\app1\ticket-list.md`.

## Setting up

| Flow | Who | Steps | Ends with |
|---|---|---|---|
| UF-01 Sign in | Team | Email and password, then second factor; first time: set password from the invitation and enrol the second factor (05) | The home screen, the action queue |
| UF-02 Set up the business (CF-2) | Owner | Wizard at first sign-in: language, business profile, tone, services, lead rules, team and calendars, channels, storage, approval, follow-up, legal, website code, contact import, AI helper; optional steps can be skipped and resumed (40) | The instance is live |
| UF-03 Manage the team | Owner, Manager | Invite, change role, deactivate; the Owner reads the audit trail (06) | The person has the right access |
| UF-04 Change settings | Owner, Manager | Settings, one tab for each subject: profile, colours, language, email, channels, booking, legal pages (07, 08, 16, 17) | Saved and audited |
| UF-05 Store a key | Owner | Fresh sign-in, open the Vault, enter a key (09, 22) | The key is stored and never shown again |

## Enquiry to booking

| Flow | Who | Steps | Ends with |
|---|---|---|---|
| UF-10 Send an enquiry (CF-1) | Visitor | Web form, email, webchat, voice, WhatsApp or SMS (27, 29 to 33) | A stored message, a contact and a lead |
| UF-11 Draft a reply | System | Stop words first, then match the contact, then the AI proposes a reply from the knowledge and services (23, 24) | A draft, or an item in the queue |
| UF-12 Approve and send (CF-1) | Team | Open the queue, approve, edit and send, or reject (25, 26) | One reply, sent once |
| UF-13 Book a time (CF-1) | Visitor | Follow the link in the reply, choose service and time, accept the terms, confirm (19) | One booking, confirmation email, follow-up stops |
| UF-14 Change a booking | Visitor | Manage link: reschedule or cancel (19) | The booking and calendar are updated |
| UF-15 Follow up | System | A lead with no booking is followed up by the set timetable (28) | A follow-up sent or waiting for approval |
| UF-16 Stop messages (CF-3) | Contact | Send STOP on any channel (24, 28) | Opt-out recorded; nothing more is sent |

## Day to day

| Flow | Who | Steps | Ends with |
|---|---|---|---|
| UF-20 Work with contacts | Team | List, open a contact and its timeline, move a lead on, import, merge (12 to 14) | Records are current |
| UF-21 Run the calendar | Team | Set services and hours, view the calendar, book, mark completed or no-show, connect Google Calendar (15, 18, 20, 21) | Bookings are current |
| UF-22 Keep the knowledge | Team | Add answers and saved replies; Admin and Staff propose drafts (23) | Drafting uses the approved text |
| UF-23 See how the business is doing | Owner, Manager; Staff own | Dashboard cards, alerts, analytics, export (34) | Figures read |
| UF-24 Get help | Team | Tooltips, help videos, Help button (03, 04, 35) | A ticket raised or the answer found |

## Data and account

| Flow | Who | Steps | Ends with |
|---|---|---|---|
| UF-30 Answer a data request | Owner | Record the request, export or erase the person (37) | Request closed |
| UF-31 Export everything (CF-4) | Owner | Fresh sign-in, start the export, download (36) | Every table and file exported |
| UF-32 Plan and billing | Owner | Plan tab, payment and invoices link; payment-needed page when suspended (38) | Plan and payment current |

## Links

- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/ticket-list]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/ticket-list.md) (the tickets named); [[[mb-1-fda-project-library:docs-local/mb-1-fda-concept]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-concept.md) (the product); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (sign-in flow); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (booking flow); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (enquiry flow); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (approval); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (data requests).
- **Topics:** screens.
