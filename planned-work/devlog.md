---
title: "devlog"
updated: "2026-12-26"
doc-id: "mb-c4a0a7d0"
---

# Mybizz-FDA — Devlog

Where this project stands in PDLF. It is made from the PDLF ledger every time a step's state changes, so it is never edited by hand.

## Run `app1` — New application with context

**Mybizz-FDA: 0 of 8 planned stops passed, plus the ticket groups, not set yet**

**Now:** Step 11, Init.

**Next stop:** after Step 16: David approves the data design.

**Waiting for David:** Step 11: cso deviation, plotly line, finding b11-app1-01, App 2 ignore-file save, web address allow. Done: items 9-14, 16, 30, 32-36 (PR-09 4 of 4 passed), 37-40, 42-47. Health check run: check 5 passes once App 2 .gitignore is saved. Left: 29 web address, 30 package version, 17 cso, 19 ....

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
|  | **Phase B — Discover and Define** | **WIP** |  |
| 11 | Init | WIP (waiting for David) |  |
| 12 | Office hours | Not started |  |
| 14 | CEO review | Not started |  |
| 15 | Engineering review | Not started |  |
| 16 | Domain modeling (Gate) | Not started |  |
| 🛑 | **STOP 1: David approves the data design** | **Next stop** |  |
|  | **Phase C — Design and Plan** | **Not started** |  |
| 17 | Create Anvil Data Tables | Not started |  |
| 18 | Pull to local | Not started |  |
| 19 | Tickets | Not started |  |
| 20 | Design system | Not started |  |
| 21 | Concept check (Gate) | Not started |  |
| 🛑 | **STOP 2: David approves the concept** | **Not reached** |  |
| 22 | Screen requirements | Not started |  |
| 23 | Design review | Not started |  |
| 26 | Screens approved (Gate) | Not started |  |
| 🛑 | **STOP 3: David approves the screens** | **Not reached** |  |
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
| 🛑 | **One STOP for each group of tickets: David tries the finished features and approves the group** | **Not set yet** |  |
|  | **Phases F and G — Ship and Monitor, Platform and Launch** | **Not started** |  |
| 41 | Release readiness | Not started |  |
| 🛑 | **STOP 5: David reads the result of the release check** | **Not reached** |  |
| 50 | Platform of the product | Not started |  |
| 42 | Release to App 2 | Not started |  |
| 51 | Test client instance | Not started |  |
| 🛑 | **STOP 6: David sees the release working on the test client** | **Not reached** |  |
| 42A | Release regression | Not started |  |
| 43 | Client instance check | Not started |  |
| 52 | Launch conditions | Not started |  |
| 44 | Release (Gate) | Not started |  |
| 🛑 | **STOP 7: David approves the release** | **Not reached** |  |
| 45 | Production check | Not started |  |
| 46 | Learning (Gate) | Not started |  |
| 🛑 | **STOP 8: David closes the run** | **Not reached** |  |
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
