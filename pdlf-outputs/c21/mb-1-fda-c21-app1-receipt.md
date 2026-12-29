---
title: "mb-1-fda-c21-app1-receipt"
updated: "2026-12-27"
doc-id: "mb-e46ee96e"
type: record
aliases: ["mb-e46ee96e"]
---
# Step Receipt — mb-1-fda — Step 21 — app1

Phase: C   |   Type: gate   |   Status: complete
Started: 2026-12-27 11:41:20+00   |   Completed: 2026-12-27 15:12:40+00

## What was invoked

Skill family: claude-code
Skill: pdlf-init
Inputs used: {"steps": ["12", "15", "16", "17", "18", "19", "20"]}
Model: Claude Sonnet 5.6

None

## Canonical files read

| File | Applied |
|---|---|
| c21-config, c21-reference, c21-test-spec, spec-execution-discipline, spec-gate-procedure, spec-bft | Order of work, checks, gate and close |
| The concept documents of c21-config and the run's shared features | Compared pair by pair |
| spec-regulatory-compliance-baseline, spec-ui-standards, spec-translation, ts-method, ts-catalogue | Retention, screen and language rules, checks |

## Output

Artifact: [[[mb-1-fda-project-library:pdlf-outputs/c21/mb-1-fda-c21-app1-concept-check]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-outputs/c21/mb-1-fda-c21-app1-concept-check.md)

47 contradictions corrected on David's decisions. App 1 commit d6af7c7. Three security documents added to project-library-global; c18-config corrected in pdlf; legal terms and shared documents put in place by David.

## Tests

Test evidence in `pdlf-outputs/c21`

| File | Passed | Failed | Review | Skipped | Errors |
|---|---|---|---|---|---|
| mb-1-fda-c21-app1-checks.xml | 6 | 0 | 0 | 0 | 0 |
| mb-1-fda-c21-app1-ts-scan.xml | 43 | 0 | 2 | 4 | 0 |
| **Total** | **49** | **0** | **2** | **4** | **0** |

Not passed:
- REVIEW ts_scan::ST-07 No column holds a secret
- REVIEW ts_scan::ST-07 Times are datetimes in UTC

## BFT checkpoint

Level applied: full
Bones:   The plan, 41 tickets, schema, DESIGN.md, access matrix and threat model; the matrix and tickets are the hinge.
Muscle:  Logic led: documents compared pair by pair, 47 contradictions settled on David's decisions. Read and applied: feature register, shared features of the run, spec-regulatory-compliance-baseline, spec-ui-standards, spec-translation, ts-method, ts-catalogue, the three new security documents.
Nerves:  Contradictions, re-check, security review, secret scan, gate. Step 22 depends on the listed access entries, Step 31 on the starter-screen notes.
Fat:     Parts the design leaves out were removed; items of other projects stay in design-corrections.md.
Skin:    Results first; changes since the first concept shown to David in plain words.
Health:  Sound and fit. A missed access entry at Step 22 is the downstream risk; the report names each. No technical matter open.

## Gate status

Gate: concept-locked
Passed: true
Approved at: 2026-12-27 15:10:14+00

## Deviation

Description: concept-locked: the Step 17 ts-scan showed 4 failed cases on the starter screen and theme file.
Options presented: A accept at the gate; B change app code before the gate.
Decision: B, fixed in mb-1-fda-app1 (d6af7c7), ts-scan 0 failed.

## Ledger row written

steps: id 28, step 21, run app1, status complete, next_action Step 22
gates: id 4, concept-locked, passed true, written by David with pdlf-gate.sh
bft_records: id 21, step_id 28, gate_id 4, level full
deviations: id 11, step_id 28

## Close-out

Closed by the agent: session page 2026-12-27-pdlf-step-21-mb-1-fda.md; saved: the project library.

## Blockers

None

## Notes for next session

Step 22 adds the access entries listed in the concept-check report. Step 31: ticket 01 replaces the starter layout and Form1; ticket 02 completes client_code/shared/translations.

## Next action

Step 22
