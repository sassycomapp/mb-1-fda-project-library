---
title: "devlog"
updated: "2026-12-29"
doc-id: "mb-c4a0a7d0"
type: record
aliases: ["mb-c4a0a7d0"]
---

# Mybizz-FDA — Devlog

Where this project stands in PDLF. It is made from the PDLF ledger every time a step's state changes, so it is never edited by hand.

## Run `app1` — New application with context

**Mybizz-FDA: 2 of 15 planned stops passed**

**Now:** Step 23, Design review.

**Next stop:** after Step 26: David approves the screens.

**Waiting for David:** nothing.

Steps 47 and 48 run in App 3's own run, and Step 49 in Mgmt's.

| Step | Name | Status | Result |
|---|---|---|---|
|  | **Phase A — Init** | **WIP** |  |
| 1 | Orchestrator | WIP |  |
| 3 | New application with context | Run Completed | Build Complete (without open issues) |
| 2 | New application, no context | Not required |  |
| 4 | Feature for App 1 | Not required |  |
| 5 | Update to App 1 | Not required |  |
| 6 | Release into App 2 | Not required |  |
| 7 | Create App 3 | Not required |  |
| 8 | Create Mgmt | Not required |  |
| 9 | Feature for Mgmt | Not required |  |
| 10 | Update to Mgmt | Not required |  |
|  | **Phase B — Discover and Define** | **Finished** |  |
| 11 | Init | Run Completed | Build Complete (with open issues: 1) |
| 12 | Office hours | Run Completed | Build Complete (without open issues) |
| 14 | CEO review | Run Completed | Build Complete (without open issues) |
| 15 | Engineering review | Run Completed | Build Complete (without open issues) |
| 16 | Domain modeling (Gate) | Run Completed | Build Complete (without open issues) |
| 🛑 | **STOP 1: David approves the data design** | **Passed** |  |
|  | **Phase C — Design and Plan** | **WIP** |  |
| 17 | Create Anvil Data Tables | Run Completed | Build Complete (without open issues) |
| 18 | Pull to local | Run Completed | Build Complete (without open issues) |
| 19 | Tickets | Run Completed | Build Complete (without open issues) |
| 20 | Design system | Run Completed | Build Complete (without open issues) |
| 21 | Concept check (Gate) | Run Completed | Build Complete (without open issues) |
| 🛑 | **STOP 2: David approves the concept** | **Passed** |  |
| 22 | Screen requirements | Run Completed | Build Complete (without open issues) |
| 23 | Design review | WIP |  |
| 26 | Screens approved (Gate) | Not started |  |
| 🛑 | **STOP 3: David approves the screens** | **Next stop** |  |
|  | **Phase D — Scaffold and Assemble** | **Not started** |  |
| 31 | Scaffold plan | Not started |  |
| 32 | Create the scaffold | Not started |  |
| 33 | Pull to local | Not started |  |
| 34 | Architecture audit (Gate) | Not started |  |
| 🛑 | **STOP 4: David approves the structure of the app** | **Not reached** |  |
|  | **Phase E — Build and Verify** | **Not started** |  |
| 35 | Build | Not started |  |
| 35A | Testing | Not started |  |
| 40 | Architecture scan | Not started |  |
| 40B | Improvements | Not started |  |
| 36 | Design review | Not started |  |
| 37 | Code review | Not started |  |
| 38 | Quality testing | Not started |  |
| 38A | Package check | Not started |  |
| 39 | Triage (Gate) | Not started |  |
|  | Tickets 01 to 06: Sign in with a second factor, invite a team member, change language, use tooltips and help videos, read the audit trail | Not started |  |
| 🛑 | **STOP 5: David tries the finished features and approves the group** | **Not reached** |  |
|  | Tickets 07 to 11: Fill in the business profile, change the colours, store a key in the Vault. The management link and storage have no screen | Not started |  |
| 🛑 | **STOP 6: David tries the finished features and approves the group** | **Not reached** |  |
|  | Tickets 12 to 16: Add and import contacts and leads, set services and availability, publish the Privacy Policy | Not started |  |
| 🛑 | **STOP 7: David tries the finished features and approves the group** | **Not reached** |  |
|  | Tickets 17 to 21: Book a time as a visitor, receive the emails, reschedule, see the calendar, connect Google Calendar | Not started |  |
| 🛑 | **STOP 8: David tries the finished features and approves the group** | **Not reached** |  |
|  | Tickets 22 to 28: Send a web form enquiry, read the drafted reply, approve it, book from the reply, see the follow-up | Not started |  |
| 🛑 | **STOP 9: David tries the finished features and approves the group** | **Not reached** |  |
|  | Tickets 29 to 33: Enquire by email, webchat, voice, WhatsApp and SMS | Not started |  |
| 🛑 | **STOP 10: David tries the finished features and approves the group** | **Not reached** |  |
|  | Tickets 34 to 41: See the dashboard, ask for help, export everything, erase a person, see the plan, run the setup wizard | Not started |  |
| 🛑 | **STOP 11: David tries the finished features and approves the group** | **Not reached** |  |
|  | **Phases F and G — Ship and Monitor, Platform and Launch** | **Not started** |  |
| 41 | Release readiness | Not started |  |
| 🛑 | **STOP 12: David reads the result of the release check** | **Not reached** |  |
| 50 | Platform of the product | Not started |  |
| 42 | Release to App 2 | Not started |  |
| 51 | Test client instance | Not started |  |
| 🛑 | **STOP 13: David sees the release working on the test client** | **Not reached** |  |
| 42A | Release regression | Not started |  |
| 43 | Client instance check | Not started |  |
| 52 | Launch conditions | Not started |  |
| 44 | Release (Gate) | Not started |  |
| 🛑 | **STOP 14: David approves the release** | **Not reached** |  |
| 45 | Production check | Not started |  |
| 46 | Learning (Gate) | Not started |  |
| 🛑 | **STOP 15: David closes the run** | **Not reached** |  |
| 47 | Client app (App 3) | Not required |  |
| 48 | Release image definition | Not required |  |
| 49 | Platform of Mybizz | Not required |  |

## The words

| Word | Meaning |
|---|---|
| 🛑 STOP | A planned stop: Claude works by itself from one to the next |
| Gate | The step ends with David's yes or no |
| WIP | Work in progress |
| Run Completed | The step has been run |
| Build Complete | The step's work is finished, with or without open issues |
| To run again | The step was run, and a later change needs it once more |
| Not required | This run does not need the step |
