---
title: "mb-1-fda-c23-app1-question-qc-change-column-extract"
doc-id: "mb-b34bc4ea"
updated: "2027-01-02"
type: record
aliases: ["mb-b34bc4ea"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 23 app1: every passage on how the column 'changes what the screen does or who may use it' is used, Steps 23 to 26

## Passages

### 1. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-reference.md` > 2. The reviews

Lines 25 to 25. Each finding says it

~~~~
7. Give every finding its requirement, element, proposed correction and severity, by the severity table in the configuration, and say whether the correction changes what the screen does or who may use it. Ask David to rate any finding the table does not settle.
~~~~

### 2. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Outputs

Lines 61 to 61. Part of the design review output

~~~~
| Design review | `pdlf-outputs\c23\{slug}-c23-{run}-design-review.md`: one section for each feature, with each finding's requirement, element, proposed correction, severity and whether it changes what the screen does or who may use it; the findings on `DESIGN.md`; the skill's ratings |
~~~~

### 3. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-test-spec.md` > Step 23: Design review — Test Specification

Lines 18 to 18. Checked by the test Review complete

~~~~
| Review complete | Every `new` and `changed` screen requirement in the index has its review entry; every finding has its element, proposed correction, severity and whether it changes what the screen does or who may use it. |
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > How to read it

Lines 16 to 16. How the review defines its column

~~~~
- **Findings.** Numbered by feature (`f-010-1`); the findings on `DESIGN.md` are `D-1` and on. "Changes behaviour or access" says whether the correction changes what the screen does or who may use it.
~~~~

### 5. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-config.md` > Finding outcomes

Lines 42 to 50. Who decides a finding with this mark

~~~~
## Finding outcomes

| Finding | Who decides | Allowed outcomes |
|---|---|---|
| Theme usage | The agent | Corrected: the better-fitting component replaces the plainer one |
| Other high | The agent | Corrected |
| Medium or low | The agent | Corrected, or declined with its reason, and shown in the feature's list |
| Changes what a screen does, or who may use it | David, in the feature's list, on the agent's recommendation | Corrected as he says; a medium or low one may be declined with his reason |
| Changes `DESIGN.md` | David | Corrected with his yes, recorded on the receipt; a medium or low one may be declined |
~~~~

### 6. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-config.md` > The list David approves

Lines 56 to 61. How David's points stand in the list he approves

~~~~
| Column | Holds |
|---|---|
| Screen | The screen's name as a user would say it |
| What it is for | One plain line |
| Who may use it | The roles, by name |
| What the design review changed | Each change and each point not taken, in plain words; "Nothing" where there is none. A point David decides stands here as a question with the recommended answer |
~~~~

### 7. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-reference.md` > 3. The findings and the approval

Lines 26 to 30. Correcting, showing David, recording outcomes

~~~~
5. Correct every finding that is yours to decide, by the configuration's table Finding outcomes, in its screen requirement. Decide each medium and low finding yourself. Where a correction changes the forms, server functions or settings tabs of the access matrix, or their scopes, correct the matrix too.
6. Check the feature's screen requirements against test DC-16 again. On a failure: correct and check again.
7. Show David the feature's list, as the configuration's table The list David approves sets out.
8. David says yes, or names the screens to change and answers the questions in the list. Correct what he names, apply his answers, and show the list again until he says yes.
9. On his yes, save the list with his answers, write each finding's outcome to the finding outcomes file, set `status: approved` in each `screens.md` once every form in it is approved, and copy it into the step folder.
~~~~

### 8. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-explainer.md` > How it works

Lines 16 to 16. Such a finding is David's

~~~~
The agent corrects every high finding, including every place where a plainer component was chosen over a better one in `m3-custom-theme`; those findings cannot be declined. It decides the medium and low findings itself. A finding that changes what a screen does, or who may use it, is David's, and so is any change to the design system.
~~~~

### 9. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-test-spec.md` > Step 26: Screens approved — Test Specification

Lines 18 to 18. Test: David's points have his answer

~~~~
| Findings closed | Every finding of Step 23 is corrected or, for a medium or low finding, declined with its reason; no theme-usage finding is declined; every point that is David's has his answer in the approval lists. |
~~~~

## No source

- A Step 24 passage that uses this column Looked in: phase-c-design-and-plan: no c24-config, c24-reference, c24-explainer or c24-test-spec file; grep of pdlf and project-library-global for the column wording
