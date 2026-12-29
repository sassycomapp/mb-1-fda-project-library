---
title: "mb-1-fda-b11-app1-receipt"
updated: "2026-12-26"
doc-id: "mb-21630f95"
type: record
aliases: ["mb-21630f95"]
---
# Step 11 receipt: Init

- **Project:** mb-1-fda, Mybizz-FDA
- **Run:** app1, route B
- **Step:** 11, complete, 2026-12-26
- **Done:** App 1 sign-in settings, role column, test setup and ignore files; agent documents; legal-policies.md moved to legal-local; PR-09 passed
- **Documents read:** b11 configuration, reference and test specification; f-001 specification 1.1; pol-anvil-platform; sop-health-check; three security-global documents
- **Decisions:** /cso replaced by gitleaks; unused plotly removed; web address check deferred (no DNS record yet)
- **Open:** web address; App 2 push restriction (planned-work)
- **BFT:** Full

## Tests

Test evidence in `pdlf-outputs/b11`

| File | Passed | Failed | Review | Skipped | Errors |
|---|---|---|---|---|---|
| mb-1-fda-b11-app1-checks.xml | 5 | 0 | 0 | 0 | 0 |
| mb-1-fda-b11-app1-pr09.xml | 4 | 0 | 0 | 0 | 0 |
| mb-1-fda-b11-app1-scan.xml | 37 | 6 | 0 | 6 | 0 |
| **Total** | **46** | **6** | **0** | **6** | **0** |

Not passed:
- FAIL ts_scan::ST-07 Every table has its timestamps
- FAIL ts_scan::ST-07 The standard log and control tables exist
- FAIL ts_scan::ST-11 Forms use only theme components or approved Anvil components
- FAIL ts_scan::ST-11 No banned component appears
- FAIL ts_scan::ST-11 Responsiveness uses wrap_on (no pixel media queries)
- FAIL ts_scan::ST-14 Every visible text is a phrase key that exists in every language


The six failures in the scan are not Step 11 tests (Step 11 applies ST-10 and ST-12, which passed). They concern the placeholder pages of App 1 and the tables not yet made, which the design and build steps replace and create.
