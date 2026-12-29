---
title: "mb-1-fda-c17-app1-receipt"
updated: "2026-12-27"
doc-id: "mb-07925d31"
type: record
aliases: ["mb-07925d31"]
---
# Step Receipt — mb-1-fda — Step 17 — app1

Phase: C   |   Type: skill   |   Status: complete
Started: 2026-12-27 07:44:10+00   |   Completed: 2026-12-27 09:52:58+00

## What was invoked

Skill family: anvil
Skill: data-models, anvil-yaml, secure-software-engineering, wizard, mb-sentinel-review
Inputs used: {"steps": ["16"]}
Model: Claude Sonnet 5.6, medium effort, under David's instruction for this run

None

## Canonical files read

| File | Applied |
|---|---|
| c17-config, c17-reference, c17-test-spec | The order of work, rules and tests |
| design-doc.md, GLOSSARY.md, threat-model.md | Data design, names, table access |
| Feature schema.md files and authoritative-schema.md | Every table and column |
| pol-anvil-platform | How anvil.yaml is changed |

## Output

Artifact: mb-1-fda-app1\anvil.yaml
App commit: 7393d87b875d4c5cbb63f7979d897b75fac24e1f

- 55 tables, 708 columns: 53 new tables and 36 new columns on `users` and `files`. No removal, type change or rename.
- `docs-local/application-schema.md` written; `docs-local/schema-migration-log.md` created.
- Shared schemas f-016, f-021 and f-048 changed and approved by David (`planned-work/design-corrections.md`).
- `tests/ts-config.yaml`: `core_tables` and `application_schema` set.

## Tests

Test evidence in `pdlf-outputs/c17`

| File | Passed | Failed | Review | Skipped | Errors |
|---|---|---|---|---|---|
| mb-1-fda-c17-app1-checks.xml | 13 | 0 | 0 | 0 | 0 |
| mb-1-fda-c17-app1-ts-scan.xml | 39 | 4 | 2 | 4 | 0 |
| **Total** | **52** | **4** | **2** | **4** | **0** |

Not passed:
- REVIEW ts_scan::ST-07 No column holds a secret
- REVIEW ts_scan::ST-07 Times are datetimes in UTC
- FAIL ts_scan::ST-11 Forms use only theme components or approved Anvil components
- FAIL ts_scan::ST-11 No banned component appears
- FAIL ts_scan::ST-11 Responsiveness uses wrap_on (no pixel media queries)
- FAIL ts_scan::ST-14 Every visible text is a phrase key that exists in every language

The failures are in `mb-1-fda-c17-app1-ts-scan.xml`: ST-11 (three) and ST-14 (one), all in the starter screen files and theme styles, which this step did not write. The screens are built at later steps.

## BFT checkpoint

Level applied: light
Bones:   Data tables applied to app1 and equal to the application schema; client access none on all.
Health:  Sound for the next step: additions only, all tables empty, Sentinel High clear.

## What went wrong while applying

- The first Resolve was made from the database side. Anvil rewrote the app's schema and removed the new tables (app commit f304c24). The schema was restored.
- The database then held three copies of each new table, and of `users.contact_id`. The cause is not established. David deleted the copies (the agent deleted two), the schema was restored, and one Migrate created each table once. The preview's only other lines replaced the three `contact_id` columns with one; David applied them with the agent's advice.
- No deviation row: the end state holds only the additions on the difference list.

## Security notes for later steps

- `bookings.manage_token` is a random token held as text, valid until the booking starts (f-031).
- `rate_limits` holds addresses until the hourly cleaning.

## Ledger row written

steps: id 24, step 17, run app1, status complete, artifact `mb-1-fda-app1\anvil.yaml`, inputs `{"steps": ["16"]}`, next action `Step 18`
bft_records: id 18, step 24, level light
triage_findings: finding mb-1-fda-app1-s17-001, source step 17, label clear

## Close-out

Closed by the agent: session page 2026-12-27-pdlf-step-17-mb-1-fda.md; saved: mb-1-fda-app1 at 7393d87 and the project library.

## Blockers

None

## Notes for next session

App schema 55 tables, 708 columns, app commit 7393d87. Resolve in Anvil has two directions: only the source code schema side is safe. David saves `project-library-global` at the stop.

## Next action

Step 18
