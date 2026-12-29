---
title: "2026-12-27-pdlf-step-17-mb-1-fda"
updated: "2026-12-27"
doc-id: "mb-8824e17a"
type: record
aliases: ["mb-8824e17a"]
---
# PDLF Step 17, data tables — mb-1-fda, run app1

## Done

- The app has its 55 data tables, applied and confirmed by David with no schema mismatch.
- Shared schemas f-016, f-021 and f-048 corrected; David saves project-library-global at the stop.

## Facts for approval

- Anvil's Resolve window works in two directions. "The schema of the source code is correct" changes the database to match the app. "The schema of 'Default Database' is correct" rewrites the app's anvil.yaml to match the database and removes tables the database lacks.
- Anvil's database came to hold three copies of each new table after Resolve on mb-1-fda-app1; the cause is not established. Deleting all copies and applying the schema once cured it.
- The Anvil Data Tables list shows names, not code names: check that each table is listed once after applying a schema.
