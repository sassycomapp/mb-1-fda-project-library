---
title: "design-corrections"
updated: "2026-12-27"
doc-id: "mb-8aca6e02"
---
# Corrections to documents, from Step 12

The decisions D1 to D31 of `docs-local/design/app1/design-doc.md` section 14.11, and the smaller items below, change documents outside this project library.

- **Why it waits:** the documents are in other repositories, which David puts in place; no design step depends on the change, because the design doc records each decision.
- **What releases it:** the planned stop at Step 16.

| Document | Change |
|---|---|
| `shared-f-018`, `mb-5-mgmt-f-071` | D1, D2, D24 |
| `shared-f-003`, `shared-f-004` | D1, D5, D9; `front_desk_high_value` (D3) |
| `shared-f-001`, `shared-f-005` | D4 |
| `shared-f-008`, its ADR, `spec-client-activation-runbook` | D6, D8 |
| `shared-f-012`, `mb-5-mgmt-f-073` | D21 |
| `shared-f-013` | D25; client-billing ADR wording on price and annual plan |
| `shared-f-014` | parts table; own instance is an `own` client; privacy link wording |
| `shared-f-016`, `shared-f-020` | D18, D19 |
| `shared-f-021` | D19; parts table |
| `shared-f-022` | D22, D23 |
| `shared-f-026` | D17 |
| `shared-f-031`, `shared-f-049` | D13, D15, D16 |
| `shared-f-048`, `shared-f-044` | D12, D29, D30 |
| `shared-f-020`, `shared-f-026`, `shared-f-003` | D30 |
| `spec-client-instance-hosting` | D20 |
| `adr-tiers-model` | "Trial" row: Mybizz-FDA is tried on Mybizz's own front desk |
| Feature register, `mb-5-mgmt` column | f-003.1 is built by Mgmt |
| `mb-5-mgmt-f-080` | a reminder at 24 hours for affected clients not yet told of a breach |
| `data-mybizz-mgt`, `fda-legal-policies.md` | D28, D31 |
| `shared-f-048`, `shared-f-049` (Step 14) | D32, D33, D34, D35 |
| `shared-f-016`, `shared-f-017`, `shared-f-048` (Step 15) | D37: `service_id` link on `leads` and quotes becomes a string `service_key` |
| `shared-f-048`, `shared-f-049`, `spec-client-instance-hosting` (Step 15) | D38 to D41 |

## Table changes, Step 17

In place in `project-library-global` since Step 17, approved by David; he saves that repository with `commit-all` at the stop:

| Decision | Files | Change |
|---|---|---|
| D19 (table part) | `shared-f-016` schema; `shared-f-021` schema and specification | `leads.followup_due_at` times follow-ups |
| D37 (leads) | `shared-f-016` schema and specification; `shared-f-048` specification | `leads.service_key`, a string with no link |
| D40 (table part) | `shared-f-048` schema | `messages.claimed_at` |

Remaining, none of them changing a Mybizz-FDA table:

- every other row of the table above, in full;
- D19 beyond the follow-up column, and D18;
- D37 for quotes (`quote_items.service_id`, `shared-f-017`), a feature Mybizz-FDA does not take;
- D38 to D40 behaviour wording in `shared-f-048` and `shared-f-049`.

