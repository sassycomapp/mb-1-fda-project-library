---
title: "2026-12-27-pdlf-step-22-mb-1-fda"
updated: "2026-12-27"
doc-id: "mb-8aa25cdc"
type: record
aliases: ["mb-8aa25cdc"]
---
# PDLF Step 22, screen requirements, mb-1-fda app1

## Done

- Screen requirements written for 57 forms and 2 server-served pages; access matrix completed; requirement index and custom component register written (`pdlf-outputs/c22/mb-1-fda-c22-app1-receipt.md`).
- Server functions that no ticket named were added to tickets, matrix and feature specifications.
- David approved `save_practitioner` on 2026-12-27.

## Decisions and standards David set

- A step closes with nothing open: what surfaces during it is fixed in the step or put to David before it closes.
- The Owner or a Manager chooses who takes bookings; each person edits their own photo, specialisations and video link; photo and specialisations are optional.

## Quirks

- A missing folder that the sandbox is set up with stops every sandboxed command.
- `pdlf-commit.sh` refuses to save the project library while an `outside\` folder holds a file.

## Open

- Nothing.

## Facts for approval

- A public page embedded in a client's website is a small HTML page served by an HTTP endpoint, not an Anvil form.
- Sign-in goes through the server function `sign_in`, and a session without its sign-in time is refused by every server function.
- A team member's photo and specialisations on the public booking page are optional.
