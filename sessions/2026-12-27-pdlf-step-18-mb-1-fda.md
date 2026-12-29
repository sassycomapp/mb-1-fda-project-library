---
title: "2026-12-27-pdlf-step-18-mb-1-fda"
doc-id: "mb-579b0ae4"
updated: "2026-12-27"
type: record
aliases: ["mb-579b0ae4"]
---
# PDLF Step 18, pull to local — mb-1-fda, run app1

## Done

- The local copy of mb-1-fda-app1 is level with GitHub at 7393d87. Every Step 18 check passes (`pdlf-outputs/c18/`).
- The app's schema equals `docs-local/application-schema.md`: 55 tables, 708 columns.

## Quirks

- The ledger command failed several times with the WSL error `accept4 failed 110` and succeeded on a later try.

## Open

- A one-line correction of `c18-config.md` (who runs the pull) waits in `pdlf-outputs/c18/outside/pdlf/` for the next planned stop.

## Facts for approval

- `pdlf-sql.sh` can fail with the WSL error `UtilAcceptVsock: accept4 failed 110`; running the command again succeeds. Before a statement that adds a row is run again, check that the row is not there already.
