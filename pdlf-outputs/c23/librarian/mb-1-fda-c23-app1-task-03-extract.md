---
title: "mb-1-fda-c23-app1-task-03-extract"
doc-id: "mb-d8397b2d"
updated: "2027-01-01"
type: record
aliases: ["mb-d8397b2d"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Task: 23 mb-1-fda app1 --ticket 09
- Step 23, task 03: Vault: f-002. The review section of f-002. Every new and changed form of f-002; no other feature and no findings on DESIGN.md. Finding f-010-35 stands as recorded; review the forms as the layouts are once it is corrected, with the top app bar at every width, and write no second finding for the missing bar.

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

### 2. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Step 23 — Design Review: Configuration

Lines 40 to 55. The reviews and severity

~~~~
## Reviews

| Review | By | Covers |
|---|---|---|
| Usability | `/plan-design-review` | Each design dimension the skill rates |
| Theme usage | Claude Code | Every element against every component that `usage-guide.md` names |
| Accessibility | Claude Code | `spec-ui-standards` section 13 |
| Always-available controls | Claude Code | `spec-ui-standards` section 12 |

## Severity

| Severity | When |
|---|---|
| High | A theme-usage finding; a broken rule of `spec-ui-standards`; a flow that cannot be completed |
| Medium | A usability gap that slows or confuses the user |
| Low | A refinement |
~~~~

### 3. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Fixed answers for `/plan-design-review`

Lines 83 to 90. Each gap is a finding; nothing is edited

~~~~
| Areas to focus on | All seven design dimensions |
| Visual mock-ups, comparison board, mock-up updates, "show me what 10/10 looks like" | Skip: text only |
| Outside design voices: a second AI or a helper | No: proceed without |
| Web search | Skip |
| Each issue in the seven passes, and each unresolved design decision: which remedy | Not put to David: record it as a finding with the skill's recommended remedy, and apply nothing |
| Another round of review, or "good enough, move on" | One round; record the ratings once |
| Edits to the plan or to `DESIGN.md`, and the report section in the plan file | None: findings and ratings go to the design review, with `DESIGN.md` kept in PDLF's form |
| Items for `TODOS.md` | Skip: `TODOS.md` is not written; a real gap is a finding |
~~~~

### 4. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-reference.md` > Step 23 — Design Review: Reference

Lines 20 to 28. What the review of one feature does and records

~~~~
Review only the `new` and `changed` forms, one feature at a time; the design review shows which features are finished ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Long Steps and Resuming). For each feature, items 4 to 7:

4. Run `/plan-design-review` on the feature's screen requirements and `DESIGN.md`, with the fixed answers in the configuration. Write its ratings and each gap it finds into the design review as findings.
5. Compare every element with every component of the theme, which `usage-guide.md` names in its sections 6 and 7, each with what it is for. Where another component may fit better, compare the two by their entries in `base-inventory.md`, which the Librarian supplies. For each element a better-fitting theme component would serve, write a high finding naming that component and why it fits better.
6. Check every screen requirement against the UI standards sections 12 and 13, and write each gap as a finding.
7. Give every finding its requirement, element, proposed correction and severity, by the severity table in the configuration, and say whether the correction changes what the screen does or who may use it. Ask David to rate any finding the table does not settle.
8. Change no screen requirement.

## 3. Checks
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\design-doc.md` > f-002 The Vault — common

Lines 153 to 157. Approved intent: the parts of f-002 that Mybizz-FDA uses

~~~~
### f-002 The Vault — common
- Home: shared-features/shared-f-002. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 holds the client's keys; 2 platform credentials stay in settings; 3 registered names only; 4 stored nowhere else; 5 instance `encryption_key`; 6 only `vault_service` reads secrets; 7 Owner, fresh factor, one-time code; 8 closes after 5 minutes; 9 five wrong codes lock; 10 email, audit, Mgmt on events; 11 monthly summary; 12 values never shown again; 13 add, replace, delete, check; 14 one-year maximum age; 15 enrol authenticator; 16 self-service code reset; 17 Mybizz never sees values; 18 yearly platform credential replacement. All rules apply (the Stripe examples in 1 and 13 are only examples). Limits: demo read-only does not apply.
- Specification sections: 1.1 Where each credential is held (not demo exception, `test_copy`); 1.2 Opening; 1.3 Enrolling; 1.4 Resetting; 1.5 Entries; 1.6 Every Vault event; 1.7 Scheduled tasks (`vault_monthly_summary`, `vault_age_check`); 1.8 Keeping credentials out of other tables; 2 Server functions; 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages.
- Tables ({folder}-schema.md): `vault`, `vault_codes`. Registered names mb-1-fda uses: `openrouter_api_key`, `google_calendar_refresh_token_{user id}`, `whatsapp_token`, `smsgate_username`, `smsgate_password`, `smsgate_signing_key`, `smsgate_passphrase` (not Stripe or Easyship names). Tests: f-002-AT-01 to 25; AT-23 and AT-25 (demo) no; AT-01, 05, 15, 16 are written on Stripe (see findings). Decisions: none (global adr-global/adr-payment-security-boundary-vault).
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\09-f-002-vault.md` > Description

Lines 15 to 20. Ticket 09

~~~~
The Vault: the client's keys encrypted, its own second code, values never shown again, age warnings, and the platform credentials read from instance settings. `vault_open` and the reset flow. Builds the `push_event` seam with its test fake, completed by ticket 10.

- **Feature:** f-002; folder `shared-features\shared-f-002\`
- **Forms:** settings.VaultForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** vault_status, vault_start_enrolment, vault_confirm_enrolment, vault_open, vault_close, vault_list, vault_save, vault_delete, vault_request_code_reset, vault_complete_code_reset, get_platform_secret (server only), push_event (server only, seam)
- **Tables:** vault, vault_codes
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Mybizz-FDA App 1: screen requirement index

Lines 30 to 30. The form, its state and help videos

~~~~
| 16 | settings.VaultForm | 09 | f-002 | [[[default:shared-features/shared-f-002/screens]]](C:/dev/project-library-global/shared-features/shared-f-002/screens.md) | new | vault_open, vault_store_key | yes |
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Setting up

Lines 22 to 22. UF-05 Store a key

~~~~
| UF-05 Store a key | Owner | Fresh sign-in, open the Vault, enter a key (09, 22) | The key is stored and never shown again |
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\DESIGN.md` > The law of this document

Lines 14 to 19. Theme law

~~~~
1. **Nothing departs from `m3-custom-theme`.** The theme rules appearance: colours, fonts, spacing, shapes, elevation, state layers, motion and its own components.
2. **This document records choices, never values.** Every value lives in the theme, exposed as design tokens and colour and type roles.
3. Every form meets [[[default:specifications-global/spec-ui-standards|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md).
4. Every element uses the theme component that serves it best, chosen from the whole inventory (UI Standards section 3).
5. Not used: `Label`, `HtmlTemplate`, `HtmlPanel`, Anvil Extras, and any component outside the theme and the application's `approved_components`.
6. Where a technical fact here differs from `mb-1-fda-architecture-reference.md`, the architecture reference is correct.
~~~~

### 10. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\DESIGN.md` > Mybizz-FDA — DESIGN

Lines 27 to 48. Choices, tone, status colours

~~~~
| Choice | Mybizz-FDA |
|---|---|
| Design system | Material Design 3 through `m3-custom-theme` |
| Typography | Roboto throughout |
| Starting palette | `professional_blue`, until the business chooses another of the theme's eight |
| Starting mode | `system`: light or dark as the device is set |
| User choice | The Owner or a Manager chooses the palette for the whole business; no user chooses a mode |
| Menu style | `standard` |
| Logo and imagery | The business's own logo, uploaded to its business profile (f-004). The application holds no imagery file of its own |
| Tone of text | As below |

Palette and mode follow [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) rules 3, 4 and 5.

## Tone of text

Clear, calm and practical. Short, plain sentences say what happened and what to do next. Friendly, never chatty. No technical jargon, no exaggeration, no pushing.

This is the tone of the English phrase texts, on the screens shared by every Mybizz product and on the screens of Mybizz-FDA.

## Status colours

The success and pending colours are an added signal only. The status word is always written beside them, and the word and every control take the theme's text and control colour roles.
~~~~

## On the reading list and not quoted

- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\threat-model.md`: governs: ticket 09
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-architecture-reference.md`: governs: ticket 09
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\ticket-list.md`: the run's tickets
- `C:\dev\project-library-global\adr-global\adr-payment-security-boundary-vault.md`: governs: f-002
- `C:\dev\project-library-global\adr-global\adr-real-time-and-background-tasks.md`: governs: f-002
- `C:\dev\project-library-global\docs-platform\authoritative-schema.md`: governs: f-002
- `C:\dev\project-library-global\policy-global\pol-anvil-first-development.md`: governs: f-002
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-data-table-creation.md`: governs: f-002
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-server-function.md`: governs: f-002
- `C:\dev\project-library-global\security-global\secrets\sec-ai-agent-secret-visibility.md`: governs: f-002
- `C:\dev\project-library-global\security-global\secrets\sec-master-encryption-key-protection.md`: governs: f-002
- `C:\dev\project-library-global\security-global\secrets\sec-secret-access-audit.md`: governs: f-002
- `C:\dev\project-library-global\security-global\secrets\sec-secret-exposure-response.md`: governs: f-002
- `C:\dev\project-library-global\security-global\secrets\sec-secret-rotation-policy.md`: governs: f-002
- `C:\dev\project-library-global\shared-features\shared-f-002\research.md`: feature f-002 (ticket 09)
- `C:\dev\project-library-global\shared-features\shared-f-002\shared-f-002-readme.md`: feature f-002 (ticket 09)
- `C:\dev\project-library-global\shared-features\shared-f-002\shared-f-002-schema.md`: built from: ticket 09; feature f-002 (ticket 09)
- `C:\dev\project-library-global\specifications-global\spec-client-instance-hosting.md`: governs: f-002
- `C:\dev\project-library-global\specifications-global\spec-regulatory-compliance-baseline.md`: governs: f-002
- `C:\dev\project-library-global\specifications-global\spec-security.md`: governs: f-002
- `C:\dev\project-library-global\test-suite\ts-method.md`: governs: f-002
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-explainer.md`: the step's own file; named in the text of Step 23
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-learnings.md`: the step's own file
- `C:\pdlf\pdlf-library\specifications-local\spec-artifact-handover.md`: governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-bft.md`: the step's BFT checkpoint
- `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md`: how every step runs; governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-skill-context-pack.md`: governs: Step 23; inputs: Context pack
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\test-plan.md`: tested by: ticket 09
- `C:\dev\project-library-global\shared-features\shared-f-002\tests.md`: tested by: ticket 09; feature f-002 (ticket 09)
