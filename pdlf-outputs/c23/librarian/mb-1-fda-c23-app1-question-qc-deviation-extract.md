---
title: "mb-1-fda-c23-app1-question-qc-deviation-extract"
doc-id: "mb-36c77430"
updated: "2027-01-02"
type: record
aliases: ["mb-36c77430"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 23 app1: who decides a deviation from a PDLF step, how it is recorded, and every dated record of David's decision of 1 January 2027 on Step 23; with what Step 23 prescribes for ratings, theme comparison and recording

## Passages

### 1. `C:\pdlf\pdlf-library\policy-local\pol-sequential-enforcement-and-deviation.md` > What David approves

Lines 23 to 25. David decides every deviation

~~~~
### What David approves

David's `/pdlf-init` is his approval for the run to work inside the project's own folders from one planned stop to the next, by PDLF's documents. David decides intent: what the application does, every gate, every deviation, every change to a shared document, and everything that costs money, needs a password or reaches a client. The agent decides and solves technical matters, and reports them. What it decides itself is in [[[pdlf:app-factory/pdlf-build-plan|PDLF Build Plan]]](C:/pdlf/app-factory/pdlf-build-plan.md) section 2.
~~~~

### 2. `C:\pdlf\pdlf-library\policy-local\pol-sequential-enforcement-and-deviation.md` > Deviations

Lines 38 to 44. How a deviation is requested and recorded

~~~~
### Deviations

If the agent cannot complete a step as written, it stops and presents a deviation request, in the form set in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md): what was prescribed, why it is blocked, and the options with what each costs.

The agent never chooses for David. Every deviation is recorded in the `deviations` table: what happened, the options presented, the decision and when.

A disagreement between what the agent finds in the files and what David says is true is raised at once and settled the same way.
~~~~

### 3. `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md` > Execution Sequence

Lines 21 to 21. No substep skipped without a deviation request

~~~~
Every step follows this sequence. The agent never skips a substep without a deviation request.
~~~~

### 4. `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md` > Deviation Request Mechanism

Lines 293 to 314. Form of the request; who decides; the ledger table

~~~~
## Deviation Request Mechanism

If the agent cannot complete a step, it does not skip silently. It presents:

```
DEVIATION REQUEST — Step NN

Prescribed tool: <name>
Status: BLOCKED
Reason: <specific reason>

Options:
  A) Authorize deviation — <alternative action>
  B) Do not authorize — attempt to resolve the blocker
  C) Skip this step — proceed to next step
     Impact: <what is lost>

Your decision? (A/B/C)
```

The agent never decides to deviate. All deviations are recorded in the `deviations` table
with description, options presented, decision, and timestamp. The developer decides.
~~~~

### 5. `C:\pdlf\pdlf-library\specifications-local\spec-postgres-ledger.md` > `deviations`

Lines 166 to 176. Columns of the deviations row

~~~~
### `deviations`

| Column | Type | Nullable | Default | Notes |
|---|---|---|---|---|
| `id` | integer (serial) | NO | sequence | Primary key |
| `project_slug` | text | NO | — | FK → `projects(slug)` |
| `step_id` | integer | YES | — | FK → `steps(id)`. The step the deviation belongs to |
| `description` | text | NO | — | Why the deviation was needed |
| `options_presented` | jsonb | YES | — | Three options presented to developer |
| `decision` | text | YES | — | Developer's chosen option |
| `decided_at` | timestamptz | YES | — | When the decision was made |
~~~~

### 6. `C:\pdlf\pdlf-library\claudes-workshop\claude-mandate.md` > Claude's Mandate for Building the Mybizz Applications

Lines 9 to 9. Agreement of 1 January 2027

~~~~
**Given by David on 1 January 2027.** David's own words are in section 2. The other sections are Claude's wording of how those words are carried out. David agreed to the mandate and to the build plan on 1 January 2027 ("Yes, both agreed") and may change any line. That agreement is not a consent under section 4: each CONSENT line of the planner is still asked.
~~~~

### 7. `C:\pdlf\pdlf-library\claudes-workshop\claude-mandate.md` > 2. David's words

Lines 19 to 28. David's own words, including on method

~~~~
| Subject          | David's words                                                                      |
| ---------------- | ---------------------------------------------------------------------------------- |
| The assignment   | "let you take the project and develop it from start to finish"                     |
| Questions        | "Stop only to ask me questions of intent (NOT PERMISSION CARDS)"                   |
| Where to write   | "You would only be writing to c:\dev\dev-mb-1-fda"                                 |
| Time             | "I want it done in a week or 2"                                                    |
| Method           | "You do not have to follow my exact structure to the letter"                       |
| Scope            | "everything has been scoped already, the apps and their features are fully scoped" |
| The workshop     | "you may build whatever you want in this folder"                                   |
| The applications | "Do not alter the applications without my consent"                                 |
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-receipt.md` > Deviation

Lines 45 to 48. Record: the deviation as the receipt states it

~~~~
## Deviation

Description: for 21 features the review was made in one pass, with findings and a comparison by kind of element, without the skill's ratings; and the corrections were made with the review.
Decision: David agreed to the build plan that sets this out, on 1 January 2027 (`C:\pdlf\pdlf-library\claudes-workshop\mb-1-fda-build-plan.md`, section 2, part B).
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Mybizz-FDA App 1: design review

Lines 10 to 14. Record: the agreed plan and the ratings as the review states them

~~~~
The review of every new screen requirement of the requirement index and of `DESIGN.md`. Each fault is a finding with its correction. By the build plan agreed with David on 1 January 2027, Claude made the corrections of Steps 23 and 26 together with the review, and Step 26 records the outcome of each finding.

## How to read it

- **Reviews.** Usability: the seven passes of `/plan-design-review`, rated 0 to 10 for f-010, f-006 and f-001; the other 21 features have findings and no ratings, by the same agreed plan. Theme usage: every element against the whole inventory of `m3-custom-theme`. The always-available controls: UI Standards section 12. Accessibility: UI Standards section 13.
~~~~

### 10. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > The features reviewed in one pass

Lines 319 to 319. Record: the features reviewed in one pass

~~~~
The 21 features below were reviewed and corrected in one pass, by the build plan agreed with David on 1 January 2027; f-001 was corrected in the same pass. Each screen was read whole, in all nine sections, against UI Standards sections 3, 8, 12 and 13, the function table of its specification, and the access matrix. The review entries, ratings and findings of f-001 are in `mb-1-fda-c23-app1-design-review-f-001-as-written.md`. These features have no ratings from 0 to 10: the pass recorded faults and their corrections.
~~~~

### 11. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-test-spec.md` > Step 23: Design review — Test Specification

Lines 10 to 20. Prescribed: DC-16 element by element, review entries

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

### 12. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Outputs

Lines 59 to 61. Prescribed output, including ratings

~~~~
| Output | Where |
|---|---|
| Design review | `pdlf-outputs\c23\{slug}-c23-{run}-design-review.md`: one section for each feature, with each finding's requirement, element, proposed correction, severity and whether it changes what the screen does or who may use it; the findings on `DESIGN.md`; the skill's ratings |
~~~~

### 13. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Fixed answers for `/plan-design-review`

Lines 87 to 89. Prescribed: findings recorded, nothing applied, ratings once

~~~~
| Each issue in the seven passes, and each unresolved design decision: which remedy | Not put to David: record it as a finding with the skill's recommended remedy, and apply nothing |
| Another round of review, or "good enough, move on" | One round; record the ratings once |
| Edits to the plan or to `DESIGN.md`, and the report section in the plan file | None: findings and ratings go to the design review, with `DESIGN.md` kept in PDLF's form |
~~~~

## Conflicts

- `C:\pdlf\pdlf-library\claudes-workshop\mb-1-fda-build-plan.md` > 2. The order of work and `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Fixed answers for `/plan-design-review`: The plan corrects directly in one pass; Step 23 records findings and applies nothing

## No source

- A dated record, other than the build plan, the mandate, the receipt and the design review, of David deciding on 1 January 2027 that Step 23 runs in one pass without ratings; and a record in David's words that names ratings or the theme comparison Looked in: grep of pdlf-library, claudes-workshop, phase-c documents, project docs-local, planned-work and the receipt; GBrain: Step 23 one pass deviation decision; the ledger table deviations was not queried
