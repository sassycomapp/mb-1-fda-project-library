---
title: "mb-1-fda-c23-app1-question-qc-build-plan-extract"
doc-id: "mb-cd2a2be8"
updated: "2027-01-02"
type: record
aliases: ["mb-cd2a2be8"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 23 app1: the build plan section the receipt cites, every record in it of David's agreement, its date, and what it sets for Step 23 and Step 26

## Passages

### 1. `C:\pdlf\pdlf-library\claudes-workshop\mb-1-fda-build-plan.md` > Mybizz-FDA: Build Plan

Lines 12 to 12. Agreement and date

~~~~
**Agreed** by David on 1 January 2027. The consents in section 3 are still asked one by one.
~~~~

### 2. `C:\pdlf\pdlf-library\claudes-workshop\mb-1-fda-build-plan.md` > 1. The way of working

Lines 21 to 26. Way of working; how leaving PDLF's path is handled

~~~~
| Once for each group | Code review, security review, one pass in the browser as every role, an accessibility check, each screen compared with its approved picture, corrections, the whole test suite, one report, one inspection and lock by the QC |
| The group report | Lists each test that Step 35 and the test plan name, as passed, failed or not applicable, with the reason, and shows how much of the code the tests reach. The tool `coverage` measures this; it is installed only after David's yes |
| Extra security look | Sign-in (05, 06), the Vault (09), data export (36) and data requests (37) each get their own security review as soon as they are built |
| Never dropped | Tests first, access rules on every server function, no secret in the code, the theme, five languages, the QC |
| Left out | Separate receipts, reports, locks and browser passes for each ticket |
| Leaving PDLF's path | Said to David in plain words, with the reason |
~~~~

### 3. `C:\pdlf\pdlf-library\claudes-workshop\mb-1-fda-build-plan.md` > 2. The order of work

Lines 32 to 39. Section 2 parts A, B and Stop 1: part B is what the receipt cites

~~~~
## 2. The order of work

| Part | Work | Result |
|---|---|---|
| A | Correct the known faults of the theme that the design review found: names and touch size of icon buttons, the menu on narrow screens, the empty drawer, the top app bar | Every screen stands on a sound theme |
| B | Review the remaining 49 forms and 2 web pages in one pass, and correct them directly (Steps 23 and 26) | Screens ready to build |
| **Stop 1** | **David answers the questions of intent and approves the screens** | The structure may start |
| C | Plan the modules and create the empty structure, with one audit (Steps 31 to 34) | The app's skeleton. David runs one gate command, and building may start |
~~~~

### 4. `C:\pdlf\pdlf-library\claudes-workshop\mb-1-fda-build-plan.md` > 3. What David does

Lines 60 to 67. Consents and what David does at Stop 1

~~~~
## 3. What David does

| When | What |
|---|---|
| Before 4 January | The offline backup |
| Before the theme, the empty structure, group 1, and groups 2 to 7 | Give or refuse consent. No application is altered without it |
| Stop 1 | Look at the list of screens, answer questions of intent, run one gate command; a second one follows when the structure is ready |
| Stop 2 | Make an own account, try group 1, run one gate command, decide the pace, and decide whether the other gates may wait to the end |
~~~~

### 5. `C:\pdlf\pdlf-library\claudes-workshop\claude-mandate.md` > Claude's Mandate for Building the Mybizz Applications

Lines 9 to 9. David's words of agreement to the build plan, with the date

~~~~
**Given by David on 1 January 2027.** David's own words are in section 2. The other sections are Claude's wording of how those words are carried out. David agreed to the mandate and to the build plan on 1 January 2027 ("Yes, both agreed") and may change any line. That agreement is not a consent under section 4: each CONSENT line of the planner is still asked.
~~~~

## No source

- Anything in the build plan about skill ratings, an element-by-element theme comparison, or how findings are recorded Looked in: the whole build plan, read
