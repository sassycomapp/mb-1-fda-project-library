---
title: "2026-12-27-pdlf-step-21-mb-1-fda"
doc-id: "mb-77194e2e"
updated: "2026-12-27"
type: record
aliases: ["mb-77194e2e"]
---
# PDLF Step 21, concept check, mb-1-fda app1

## Done

- The concept documents were compared feature by feature and across the application; 47 contradictions were corrected on David's decisions (`pdlf-outputs/c21/mb-1-fda-c21-app1-concept-check.md`).
- Four starter-screen failures from Step 17 were fixed in `mb-1-fda-app1` (d6af7c7).
- Three security documents were added to `project-library-global`; `c18-config` was corrected.
- David passed the `concept-locked` gate on 2026-12-27.

## Decisions and standards David set

- David is asked only about intent; technical matters are decided by the agent on industry, Anvil and Claude Code best practice, and an option the agent does not recommend is not offered.
- Recommendations are accepted on trust, so each is checked against best practice and the project before it is put to David.

## Quirks

- `pdlf-commit.sh` stops while `commit-all.sh` is running.
- A message to a step session that ends before reading it is not delivered.

## Open

- Step 22 adds the access entries. App 2 push restriction before the first release; EU representative advice.

## Facts for approval

- David is asked only about intent; technical matters are decided by the agent on best practice, without offering options the agent does not recommend.
