---
title: "mb-1-fda-c26-app1-places-extract"
doc-id: "mb-5ac81ccd"
updated: "2027-01-02"
type: record
aliases: ["mb-5ac81ccd"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: the places of Step 23 findings, its completion record, the entry record, the receipts of Steps 21 to 23 and the ledger rows of Steps 23 and 26

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-receipt.md` > Step Receipt — mb-1-fda — Step 23 — app1

Lines 6 to 55. Completion record of Step 23, with its ledger row

~~~~
# Step Receipt — mb-1-fda — Step 23 — app1

Phase: C   |   Type: skill   |   Status: complete
Started: 2026-12-28 16:18:45+00

## What was invoked

Skill family: gstack
Skill: plan-design-review
Inputs used: {"steps": ["22"]}
Model: Claude Opus 5.6

None

## Output

Artifact: pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md

283 findings: 235 high, 30 medium, 18 low; 270 change what a screen shows or does, or who may use it.

## Tests

Test evidence in `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-outputs/c23`

| File | Passed | Failed | Review | Skipped | Errors |
|---|---|---|---|---|---|
| mb-1-fda-c23-app1-checks.xml | 3 | 0 | 0 | 0 | 0 |
| **Total** | **3** | **0** | **0** | **0** | **0** |

## BFT checkpoint

Level applied: full
Bones:   57 forms and 3 server-made pages of 24 features, each with its entry; the findings are the hinge to Step 26.
Muscle:  Each screen was read against UI Standards, the theme's component list, its specification and the access matrix.
Nerves:  Corrections touch the screens, the access matrix, `DESIGN.md`, the register of custom components and the tests together.
Fat:     One element table for each form, with equal elements in one row; each finding stands once.
Skin:    One table for each feature, in build order.
Health:  Sound. Every element was compared with the whole theme and every feature is rated. The theme corrections are made and tested; the last 15 wait to be saved and published (`C:\pdlf\pdlf-library\claudes-workshop\mb-1-fda-theme-faults.md`).

## Deviation

None. The corrections were made with the review, as the build plan agreed with David on 1 January 2027 sets out (`C:\pdlf\pdlf-library\claudes-workshop\mb-1-fda-build-plan.md`, section 2, part B). David decided on 2 January 2027 that the ratings and the comparison of every element are made for all features, and both are made.

## Ledger row written

steps: id 31, step 23, run app1

## Next action

Step 26
~~~~

### 2. `C:\pdlf\pdlf-library\specifications-local\spec-postgres-ledger.md` > Connection

Lines 29 to 29. How the ledger is read

~~~~
| Agent doorway | `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "<SQL>"`: the one way Claude Code reaches the ledger. It wraps the WSL bridge, signs in as `pdlf_agent` and runs outside the sandbox, because the sandbox blocks Windows programs |
~~~~

### 3. `C:\pdlf\pdlf-library\specifications-local\spec-postgres-ledger.md` > `steps`

Lines 120 to 120. Where the entry record is

~~~~
**The entry record** is the `inputs_used` of the run's entry-point row (`step_number` `02` to `10`). It is written once, when the entry is taken, and every step of the run reads it from there. Its fields and values are set in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md). The only foreign key on `steps` is
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\planned-work\devlog.md` > Run `app1` — New application with context

Lines 53 to 54. Steps 23 and 26 in the devlog

~~~~
| 23 | Design review | Run Completed | Build Complete (without open issues) |
| 26 | Screens approved (Gate) | WIP |  |
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\step-progress-log.md` > Step 26: Screens approved

Lines 13 to 15. The step under way

~~~~
| Step | Name | Status | Finished |
|---|---|---|---|
| 26 | Screens approved | 🔄 Being done |  |
~~~~
