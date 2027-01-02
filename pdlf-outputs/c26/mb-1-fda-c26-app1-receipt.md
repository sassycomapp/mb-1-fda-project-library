---
title: "mb-1-fda-c26-app1-receipt"
updated: "2027-01-02"
doc-id: "mb-aad7c121"
type: record
aliases: ["mb-aad7c121"]
---
# Step Receipt — mb-1-fda — Step 26 — app1

Phase: C   |   Type: gate   |   Status: complete
Started: 2027-01-02 15:03:54+00

## What was invoked

Skill family: claude-code
Inputs used: {"steps": ["22", "23"]}
Model: Claude Opus 5.6

## Output

Artifact: [[[mb-1-fda-project-library:pdlf-outputs/c26/mb-1-fda-c26-app1-approval-lists]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-outputs/c26/mb-1-fda-c26-app1-approval-lists.md)

60 screens of 24 features approved, 0 reused. 283 findings of Step 23 corrected, 0 declined, 0 open.

Changes of `DESIGN.md`: D-1 the standard menu style on every page; D-2 status colours always with a word and an icon; D-3 the standard, calm motion scheme.

## Tests

Test evidence in `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-outputs/c26`

| File | Passed | Failed | Review | Skipped | Errors |
|---|---|---|---|---|---|
| mb-1-fda-c26-app1-checks.xml | 7 | 0 | 0 | 0 | 0 |
| **Total** | **7** | **0** | **0** | **0** | **0** |

## BFT checkpoint

Level applied: full
Bones:   24 screens files with 60 screens and pages, the outcome of 283 findings, David's approval lists and the access matrix; his yes to the lists is the hinge to Phase D.
Muscle:  Each screen was held against the screen rules by script and by two looks of the QC.
Nerves:  The approved copies, the findings, the access matrix and the specifications of f-003 and f-048 agree.
Fat:     One approved file for each feature, with one copy.
Skin:    One approval list for each round of changes, with David's words.
Health:  Sound, with one thing to know: the QC has not seen the corrections made after its second look.

## Deviation

The QC did not lock this step. Its second look recorded six gaps and the test DC-16. The gaps are corrected, and David approved the changes. He released the step by hand with `pdlf-release.sh` on 2 January 2027, as his exception to the rule that keeps a release for a faulty check. The screens are inspected again with their tickets in Step 35.

## Ledger row written

steps: id 38, step 26, run app1

## Gate

screens-approved, passed by David on 2027-01-02 17:37:34 UTC.

## Next action

Step 31
