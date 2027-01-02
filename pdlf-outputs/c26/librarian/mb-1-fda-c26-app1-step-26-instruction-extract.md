---
title: "mb-1-fda-c26-app1-step-26-instruction-extract"
doc-id: "mb-31e24e3f"
updated: "2027-01-02"
type: record
aliases: ["mb-31e24e3f"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: the Step 26 instruction (what the step must do and produce, approval lists, findings closure, the screens-approved gate)

## Passages

### 1. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-config.md` > Identity

Lines 15 to 26. Identity of the step and its gate

~~~~
| Item | Value |
|---|---|
| Step | 26, Screens approved |
| Phase | C, Design and Plan; the last step of the phase |
| Carried out by | Claude Code; David approves the screens feature by feature and answers the gate |
| Runs for | Every run whose route includes it; a run with no `new` or `changed` form shows no list, and its gate is still asked |
| Previous step | 23 (Steps 24 and 25 are not used) |
| Next step | 31, the first step of Phase D (Steps 27 to 30 are not used) |
| Gate | `screens-approved` ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure\|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md)) |
| BFT level | Full (gate) |
| Sentinel scrutiny | None; access is checked by DC-05, and the server code by Sentinel at Step 35 |
| Conditional | No |
~~~~

### 2. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-config.md` > Inputs

Lines 32 to 40. Inputs

~~~~
| Input | Where |
|---|---|
| Requirement index | `{slug}-project-library\docs-local\design\{run}\requirement-index.md` |
| Screen requirements | The sections of the forms the index marks `new` or `changed`, in the `screens.md` files it names |
| Design review | `{slug}-project-library\pdlf-outputs\c23\{slug}-c23-{run}-design-review.md` |
| Design system | `{slug}-project-library\docs-local\DESIGN.md` |
| Access matrix | `{slug}-project-library\docs-local\design\{app-run}\access-matrix.yaml` |
| Theme documentation | `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\`: sections 6 and 7 of `usage-guide.md`, which name every component; the entries in `base-inventory.md` of the components a correction names, and their own files in `components\` |
| Receipts of Steps 21 to 23 | `{slug}-project-library\pdlf-outputs\c21\` to `c23\` |
~~~~

### 3. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-config.md` > Step 26 — Screens Approved: Configuration

Lines 42 to 63. Finding outcomes and the list David approves

~~~~
## Finding outcomes

| Finding | Who decides | Allowed outcomes |
|---|---|---|
| Theme usage | The agent | Corrected: the better-fitting component replaces the plainer one |
| Other high | The agent | Corrected |
| Medium or low | The agent | Corrected, or declined with its reason, and shown in the feature's list |
| Changes what a screen does, or who may use it | David, in the feature's list, on the agent's recommendation | Corrected as he says; a medium or low one may be declined with his reason |
| Changes `DESIGN.md` | David | Corrected with his yes, recorded on the receipt; a medium or low one may be declined |

## The list David approves

One table for each feature, in build order, with no technical word in it.

| Column | Holds |
|---|---|
| Screen | The screen's name as a user would say it |
| What it is for | One plain line |
| Who may use it | The roles, by name |
| What the design review changed | Each change and each point not taken, in plain words; "Nothing" where there is none. A point David decides stands here as a question with the recommended answer |

The full screen requirement stays in its `screens.md`, for David to open.
~~~~

### 4. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-config.md` > Step 26 — Screens Approved: Configuration

Lines 65 to 98. Outputs and gate summary block

~~~~
## Outputs

| Output | Where |
|---|---|
| Screen requirements | Each `screens.md` with a `new` or `changed` form, `status: approved` |
| Finding outcomes | `pdlf-outputs\c26\{slug}-c26-{run}-findings.md`: each finding of Step 23 with its outcome and, for a declined one, the reason and who decided |
| Approval lists | `pdlf-outputs\c26\{slug}-c26-{run}-approval-lists.md`: each feature's list with David's answers |
| Step-folder copies | `pdlf-outputs\c26\{slug}-c26-{run}-{feature-folder}-screens.md` for each `screens.md` approved at this step |
| Test results | `pdlf-outputs\c26\{slug}-c26-{run}-checks.xml` |
| Step Receipt | `pdlf-outputs\c26\{slug}-c26-{run}-receipt.md` |
| Ledger | the Step 26 `steps` row; the `gates` row of `screens-approved`; its BFT record |

All paths are inside `{slug}-project-library\`.

## Gate summary block

The ceremony, the question and the gate row are as [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) sets out. The block:

```
██████████████████████████████████████████████
█  GATE — screens-approved
█
█  Step: 26   Run: {run}   BFT: Full — all six passed
█
█  A yes locks every screen and closes Phase C.
█  Screens approved: {n}; reused as already approved: {n}
█  Design review points: {n} corrected, {n} not taken, 0 open
█  Design system changes: {list or none}
█
█  Pass this gate? (yes/no)
██████████████████████████████████████████████
```

After the gate, a screen requirement changes only as [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md), A Change After a Gate, sets out.
~~~~

### 5. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-config.md` > Step 26 — Screens Approved: Configuration

Lines 100 to 130. Hand-over, canonical folders, ledger values

~~~~
## Hand-over to Phase D

| Item | Where |
|---|---|
| Approved screen requirements | the `screens.md` of each feature the run builds (`shared-features\shared-f-nnn\`, `features\{slug}-f-nnn\` and its adaptation `-a\` folder) |
| Requirement index | `docs-local\design\{run}\requirement-index.md` |
| Access matrix | `docs-local\design\{app-run}\access-matrix.yaml` |
| Design system | `docs-local\DESIGN.md` |
| Tickets | `pdlf-tickets\{run}\` |
| Step Receipt | `pdlf-outputs\c26\{slug}-c26-{run}-receipt.md` |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `shared-features\shared-f-nnn\` whose `screens.md` holds a `new` or `changed` form; `specifications-global\spec-ui-standards.md` |
| The project | `features\` whose `screens.md` holds a `new` or `changed` form; `docs-local\`; `pdlf-outputs\c21\` to `c23\` |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `26` |
| `step_type` | `gate` |
| `skill_family` | `claude-code` |
| `run` | From the entry record |
| `app_number` | From the entry record |
| `status` | `in_progress` while the gate is offered; `complete` after it passes; `blocked` when David says no |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\c26\{slug}-c26-{run}-approval-lists.md` |
| `inputs_used` | Steps 22 and 23 |
~~~~

### 6. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-reference.md` > Step 26 — Screens Approved: Reference

Lines 12 to 47. What the agent does, in order

~~~~
## 1. Start

1. Read the entry record and Step 23's ledger row. Check Step 23 is complete for this run (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice of Steps 22 and 23 to this step's receipt.
3. Read the requirement index, the design review, `DESIGN.md` and the other inputs in the configuration. Read each screen requirement when its feature is reached.

## 2. Corrections to the design system

4. For each finding that changes `DESIGN.md`: show David the point and the proposed correction in plain words, with your recommendation. Correct it only on his yes, and record it on the receipt.

## 3. The findings and the approval

Work one feature at a time, in build order, over the `new` and `changed` forms; the approval lists file shows which features are approved ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Long Steps and Resuming). With no `new` or `changed` form, go to item 10. For each feature:

5. Correct every finding that is yours to decide, by the configuration's table Finding outcomes, in its screen requirement. Decide each medium and low finding yourself. Where a correction changes the forms, server functions or settings tabs of the access matrix, or their scopes, correct the matrix too.
6. Check the feature's screen requirements against test DC-16 again. On a failure: correct and check again.
7. Show David the feature's list, as the configuration's table The list David approves sets out.
8. David says yes, or names the screens to change and answers the questions in the list. Correct what he names, apply his answers, and show the list again until he says yes.
9. On his yes, save the list with his answers, write each finding's outcome to the finding outcomes file, set `status: approved` in each `screens.md` once every form in it is approved, and copy it into the step folder.

## 4. Checks

10. Check DC-05 over the access matrix as it now stands, and DC-16 over every `new` and `changed` form.
11. Run `ts_report.py` with `--check` on the receipts of Steps 21 to 23 of the run (test PR-05). On a failure: present it to David and correct it at its source.
12. Record DC-05, DC-16 and PR-05 in the checks file.

## 5. The gate

13. Check that no finding is open and every `screens.md` the index names has `status: approved`. If not: return to section 3. Never offer the gate before. Finish the work in the order of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Execution Sequence, item 6.
14. Run the Full BFT for the gate.
15. Present the gate summary block in the configuration, and follow [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md), Gate Ceremony. On no: record the blocker, set the step's `status` to `blocked`, stop. On yes: after David has run the approval command, read the `gates` row, check `screens-approved` is passed for the run, and record PR-03 in the checks file.

## 6. The end

16. Complete the Step 26 `steps` row with the ledger values in the configuration, and write the Full BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md).
17. Explain what was done, that Phase C is closed and Phase D begins at Step 31. Close the step, then end the planned stop, as Closing a Step and At a Planned Stop of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) set out.
~~~~

### 7. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-test-spec.md` > Step 26: Screens approved — Test Specification

Lines 8 to 24. What the step must prove, including findings closed and approved

~~~~
# Step 26: Screens approved — Test Specification

**Proves:** Every finding of Step 23 is closed, every new or changed screen requirement passes DC-16 and David has approved it feature by feature, and `screens-approved` has David's approval.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\c26\`; every result is recorded in `{slug}-c26-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | The entry record is complete and Step 23 is complete. |
| DC-16 | After the corrections, every `new` and `changed` screen requirement passes in full, including theme usage. |
| Findings closed | Every finding of Step 23 is corrected or, for a medium or low finding, declined with its reason; no theme-usage finding is declined; every point that is David's has his answer in the approval lists. |
| Approved | Every `screens.md` in the index has `status: approved`; every feature with a `new` or `changed` form has its list with David's yes. |
| DC-05 | After the corrections, the access matrix is complete. |
| PR-05 | The receipts of Steps 21 to 23 match their evidence with `ts_report.py --check`. |
| PR-03 | The `screens-approved` gate row was written by David's `pdlf-gate.sh`, with its time; the agent did not write it. |

**On failure:** Each failure is corrected before the gate is offered.
~~~~

### 8. `C:\pdlf\pdlf-library\specifications-local\spec-gate-procedure.md` > 1. Full BFT Override

Lines 28 to 32. Gate ceremony, part 1

~~~~
### 1. Full BFT Override

Full BFT applies regardless of the step's assigned level in the BFT cheatsheet. Gates
always get Full — all six questions (BONES, MUSCLE, NERVES, FAT, SKIN, HEALTH) answered.
A gate is never a Light or None BFT occasion.
~~~~

### 9. `C:\pdlf\pdlf-library\specifications-local\spec-gate-procedure.md` > 2. Gate Summary Block

Lines 34 to 46. Gate ceremony, part 2

~~~~
### 2. Gate Summary Block

Presented to the developer in this visually distinct format:

```
██████████████████████████████████████████████
█  GATE — {gate_name}
█
█  Step: {step_number}   BFT: Full — all six passed
█
█  Pass this gate? (yes/no)
██████████████████████████████████████████████
```
~~~~

### 10. `C:\pdlf\pdlf-library\specifications-local\spec-gate-procedure.md` > 3. Developer Approval

Lines 48 to 54. Gate ceremony, part 3: how David approves

~~~~
### 3. Developer Approval

The agent does not proceed past a gate without explicit approval:
- **Yes:** Claude gives the developer the command that records the approval, `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} {gate} {run}` (for `build-verified`, one command for every ticket he approved: `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} build-verified {run} {ticket} {ticket} ...`), and waits until the developer confirms it ran. The agent then reads the `gates` row and checks it is passed for this run. Only then does the gate pass. The agent never writes the row: the ledger refuses it, because `pdlf_agent` may only read the `gates` table and `pdlf-gate.sh` asks David for the `pdlf_developer` password.
- **No:** Gate blocked. The agent records his words as the blocker, corrects what he names, and offers the gate again. Pipeline does not advance.

---
~~~~

### 11. `C:\pdlf\pdlf-library\specifications-local\spec-gate-procedure.md` > The Seven Gates

Lines 56 to 76. What screens-approved locks

~~~~
## The Seven Gates

| Gate | At step | What it locks |
|---|---|---|
| `domain-locked` | 16 | The domain model: the glossary, its decisions and the data design they agree with; and with them every output of Phase B, which Phase C builds on |
| `concept-locked` | 21 | The concept, after a cross-document coherence audit; no feature is added after it without the gate being reopened |
| `screens-approved` | 26 | Every screen requirement, approved by David feature by feature; Phase C |
| `architecture-verified` | 34 | The app's tables, structure, access and trust boundaries, verified against the locked decisions before any code is written |
| `build-verified` | 35, once for each ticket | The ticket's feature, after remediation and its retest, and David's sign-off of it; asked once for a whole group of tickets |
| `production-released` | 44 | The production release |
| `released` | 46 | The release in service |

Each gate's detail is recorded in its step's config (`{letter}{number}-config.md`).

A yes at `build-verified` is David's sign-off of the feature. He is asked once for each group of tickets, when every ticket of the group is built, reviewed, corrected and tested: he tries the finished features in the browser before he answers, and opens each of their screens there. He may approve some tickets of the group and not others. A ticket without screens has nothing to try.

Above the question the gate block says in one plain line what a yes does, then lists what the step's configuration names.

Why these gates: scope drift and architecture drift are the recurring failures. `concept-locked` stops features entering after design is settled, and `architecture-verified` stops the built Anvil app diverging from the agreed architecture before code is written.

---
~~~~

### 12. `C:\pdlf\pdlf-library\specifications-local\spec-gate-procedure.md` > A Change After a Gate

Lines 94 to 103. How a locked document changes

~~~~
## A Change After a Gate

| Change | What happens |
|---|---|
| The app is brought into line with an approved document | A repair. No gate is reopened. That step's checks run again, and the receipt records it |
| A private helper function inside a planned module | Free |
| A new server function in a planned module, for this ticket | Added to `scaffold-spec.md` and the access matrix, with its test. Listed on the gate block |
| A new module, table or screen, or a change to an approved document | Stop. David decides. The gates behind it are reopened, and the steps behind them run again. In a correction it becomes a feature instead |

A step that changes a word or a decision changes it in every locked document that holds it. A change to an output that an earlier step produced and David approved is applied by the current step, on his authorisation, and recorded on its Step Receipt; the earlier step's copies in `pdlf-outputs` stay as they were.
~~~~
