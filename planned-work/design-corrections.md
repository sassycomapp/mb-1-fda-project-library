---
title: "design-corrections"
updated: "2026-12-27"
doc-id: "mb-8aca6e02"
---
# Corrections to documents, from Step 12

The decisions of `docs-local/design/app1/design-doc.md` section 14.11 that still change a document outside this project library.

- **Why it waits:** the documents belong to Mybizz-Mgmt and to a feature Mybizz-FDA does not take; no design step of Mybizz-FDA depends on them, because the design doc records each decision.
- **What releases it:** the first run that takes the document: a Mybizz-Mgmt run for the `mb-5-mgmt` rows, a run of a product that takes quotes for `shared-f-017`.

| Document | Change |
|---|---|
| `mb-5-mgmt-f-071` | D1, D2, D24 |
| `mb-5-mgmt-f-073` | D21 |
| `mb-5-mgmt-f-080` | a reminder at 24 hours for affected clients not yet told of a breach |
| `shared-f-017` (Step 15) | D37: `quote_items.service_id` becomes a string `service_key` |
