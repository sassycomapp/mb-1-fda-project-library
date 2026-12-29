---
title: "app2-push-restriction"
updated: "2026-12-26"
doc-id: "mb-ed7a5bd4"
type: record
aliases: ["mb-ed7a5bd4"]
---
# Restrict pushes to App 2 on GitHub

GitHub accepts a push to `mb-1-fda-app2` from any session that uses the developer's sign-in. Only the save script `pdlf-commit.sh` refuses it. `sec-github-repository-access-control` requires GitHub itself to refuse. The finding is `b11-app1-01` in the ledger's `triage_findings`.

- **Why it waits:** the developer accepted the finding for the build; no release reaches App 2 yet.
- **Released by:** before the first release of `mb-1-fda` (PDLF Step 42).
