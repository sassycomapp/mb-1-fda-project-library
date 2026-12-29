---
title: "2026-12-27-pdlf-step-19-mb-1-fda"
updated: "2026-12-27"
doc-id: "mb-dc660b7f"
type: record
aliases: ["mb-dc660b7f"]
---
# PDLF Step 19, tickets — mb-1-fda, run app1

## Done

- 41 tickets in 7 groups in `pdlf-tickets/app1/`, with `docs-local/user-flows.md` and 23 flow diagrams in `pdlf-outputs/c19/`. David approved the list and the flow cards on 2026-12-27.
- Every Step 19 check passes and Sentinel is clear.

## Quirks

- The ledger command failed several times with WSL errors (`accept4 failed 110`, `socket failed 1`) and succeeded on a later try.
- The diagram tool refuses a node label wider than about 14 characters, and a card without a `dot` field.

## Open

- The `forms` keys of `access-matrix.yaml` name some forms differently from the tickets, which follow `spec-ui-standards` section 4. Each ticket says its key takes the ticket's name when it is built.

## Facts for approval

- Ticket form names follow the packages of `spec-ui-standards` section 4; where `access-matrix.yaml` differs, its `forms` key takes the ticket's name when the ticket is built.
