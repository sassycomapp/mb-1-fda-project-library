---
title: "mb-1-fda-c22-app1-receipt"
updated: "2026-12-27"
doc-id: "mb-83931706"
type: record
aliases: ["mb-83931706"]
---
# Step Receipt — mb-1-fda — Step 22 — app1

Phase: C   |   Type: skill   |   Status: complete
Started: 2026-12-27 15:28:15+00   |   Completed: 2026-12-27 16:58:35+00

## What was invoked

Skill family: claude-code
Skill: pdlf-init
Inputs used: {"steps": ["19", "20", "21"]}
Model: Claude Sonnet 5.6

None

## Canonical files read

| File | Applied |
|---|---|
| c22-config, c22-reference, c22-test-spec, c22-learnings, spec-execution-discipline, spec-bft, step-receipt-template | Order of work, checks, review and close |
| Tickets and ticket list of app1; the shared feature folders of those tickets; the concept-check report of Step 21 | Forms, server functions, access entries |
| docstd-screens-model | The nine sections of each screen |
| spec-ui-standards, adr-responsive-behaviour-mechanism | Layouts, page widths, components, `wrap_on`, custom components |
| m3-custom-theme usage-guide, component-inventory, base-inventory, component files | Component choice and properties |
| ts-config.yaml, ts-method, ts-catalogue | Approved standard components and the checks |
| application-schema.md, access-matrix.yaml | Columns and access |
| anvil-docs, sign-in and authentication | The `sign_in` server function |

## Output

Artifact: [[[mb-1-fda-project-library:docs-local/design/app1/requirement-index]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/requirement-index.md)

- Screen requirements for 57 forms in the `screens.md` files of 24 shared features, `status: draft`, and requirements for 2 server-served pages (`/_/embed/form`, `/_/embed/chat`).
- Access matrix: forms, server functions and endpoints of the tickets; 236 server functions.
- 19 read and save functions that no ticket named, `sign_in`, `save_practitioner` and 3 page endpoints added to tickets, matrix and feature specifications.
- Custom component register: `docs-local\design\app1\custom-component-register.md`.
- Tests f-001-AT-28, f-031-AT-39 and f-031-AT-40.
- Shared specifications and tests put in place in `project-library-global` and compared.

Reused forms: none.
Forms in `client_code` that no ticket names: `Form1`, with the starter layout `BaseLayout`; ticket 01 replaces them.
Changed shared screens: none; every screen is new.

## Tests

Test evidence in `pdlf-outputs/c22`

| File | Passed | Failed | Review | Skipped | Errors |
|---|---|---|---|---|---|
| mb-1-fda-c22-app1-checks.xml | 4 | 0 | 0 | 0 | 0 |
| **Total** | **4** | **0** | **0** | **0** | **0** |

## BFT checkpoint

Level applied: full
Bones:   Screen requirements for 57 forms and 2 server-served pages, the access matrix and the requirement index; the server function named by every screen action is the hinge.
Muscle:  Logic led: each screen derives from its feature specification, tickets, schema and theme documentation. Read and applied: spec-ui-standards, adr-responsive-behaviour-mechanism, ts-method, ts-config.yaml approved components, the tickets' shared feature folders, anvil-docs on sign-in.
Nerves:  Screens depend on the matrix, the matrix on tickets and specifications: each missing function was added to all four together. Steps 23 to 31 read the index and the screens.
Fat:     Two forms that the specifications describe as web pages were taken out of the forms list. Generic component reasons were replaced by ones naming what each element does.
Skin:    One table per screen section, in the screens model's order; David was asked one question, in plain words.
Health:  Sound and fit. The downstream risk is a screen naming a function a ticket builds wrongly; each now has a ticket, a matrix entry and a specification row, and the two new behaviours have tests. No technical matter open.

## Deviation

None for this step.

## Ledger row written

steps: id 29, step 22, run app1, status complete, next_action Step 23
bft_records: id 22, step_id 29, level full

## Close-out

Closed by the agent: session page 2026-12-27-pdlf-step-22-mb-1-fda.md; saved: the project library, including the removal of `planned-work\design-corrections.md` and its mention in the design document, both made outside this step.

## Blockers

None

## Notes for next session

None

## Next action

Step 23
