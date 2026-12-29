---
title: "2026-12-27-pdlf-step-20-mb-1-fda"
doc-id: "mb-8188bff3"
updated: "2026-12-27"
type: record
aliases: ["mb-8188bff3"]
---
# PDLF Step 20, design system, mb-1-fda

- Done: `docs-local\DESIGN.md` updated and approved by David on 2026-12-27. Contrast test DC-12 (768 colour pairs, 0 failures) and the secret scan passed. Evidence in `pdlf-outputs\c20\`.
- Developer decisions: first impression, menu style `standard`, and the tone of text on shared screens.
- Quirks: the installed gitleaks has no `dir` command. The ledger command failed several times with `UtilAcceptVsock: accept4 failed 110` and worked after a wait.
- Changed: `docs-local\DESIGN.md`, devlog, `pdlf-outputs\c20\`.
- Open: the tone section of shared-f-010's specification waits in `pdlf-outputs\c20\outside\` for the Step 21 stop. The theme's status colour roles are due before the first forms.

## Facts for approval

- The installed gitleaks has no `dir` command; the working tree is scanned with `gitleaks detect --no-git --source .`.
- The fixed success and pending status colours do not reach WCAG AA contrast as text on the light palettes; only the word beside them, in the text colour roles, carries the status.
