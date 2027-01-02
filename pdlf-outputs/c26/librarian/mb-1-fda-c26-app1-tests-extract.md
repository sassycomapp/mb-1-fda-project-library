---
title: "mb-1-fda-c26-app1-tests-extract"
doc-id: "mb-61f680c3"
updated: "2027-01-02"
type: record
aliases: ["mb-61f680c3"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: test definitions DC-16, DC-05, PR-01, PR-03, PR-05 and ts-method section 5 (checks.xml and evidence)

## Passages

### 1. `C:\dev\project-library-global\test-suite\ts-catalogue.md` > DC — Documents and designs

Lines 29 to 37. Column heads and DC-05 (line 37)

~~~~
## DC — Documents and designs

| ID | Test | Passes when | Level · where | Basis |
|---|---|---|---|---|
| DC-01 | Success is measurable and requirements are testable | Every success criterion has a metric, a threshold and a method; no requirement uses a vague term (fast, easy, secure, etc.) or bundles two needs | D · design doc, plans, tickets | ISO/IEC/IEEE 29148 |
| DC-02 | The design doc is complete | It has every section of its fixed structure; its constraints state one app and one database per client, server authority, public client code, each client instance in its own container with its own database, and the UK GDPR; it lists the 14 common aspects as shared or deviating; every feature is marked common or trade. For Mgmt, the client-instance constraints are not required, and aspects 2, 3, 8 and 9 are marked "client instance only" | D · design doc | [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) |
| DC-03 | The CEO review settles scope, data and law | Goals, non-goals and out-of-scope are clear; every kind of data has its owner, readers, writers, protection level and retention; the UK GDPR, the client's own privacy law and PCI SAQ A are decided; the client's exit is planned; a typical client fits its container's memory and its share of the database service. For Mgmt: its own daily copy to Mybizz's R2 bucket (f-070) takes the place of the client's exit; the fit is against the limits of Mybizz's Anvil Business account; the legal position is Mybizz's own duties for the client records it holds | D · reviewed plan | ASVS 14.1; [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) section 4; [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md) |
| DC-04 | The test plan is complete | Every critical flow has its steps and expected results, edge cases, error paths, performance budget and the catalogue test IDs it uses; every lifecycle is a state machine with allowed and forbidden transitions | D · test plan | [[[default:specifications-global/spec-testing-methodology-standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md) section 6 |
| DC-05 | The access matrix is complete | `access-matrix.yaml` lists every server function, form and settings tab, including each added at Step 22 from the tickets, against every role (all rows, own rows, none), with the fields each role may read and change, and it parses | D · project library | ASVS 8.1; [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) section 1 |
~~~~

### 2. `C:\dev\project-library-global\test-suite\ts-catalogue.md` > DC — Documents and designs

Lines 48 to 48. DC-16

~~~~
| DC-16 | Screen requirements are complete and use the theme fully | Every form a ticket names has its screen requirement, new or an approved one that is reused, with all nine sections filled; every element names an `m3-custom-theme` component, or a component in `approved_components`, with the reason it serves best; no element uses a plainer component where the theme's inventory has a better-fitting one; every property is in the theme's documentation; every data column is in `application-schema.md`; every text is a phrase key; every role of the access matrix has a scope | D · the `screens.md` files the requirement index names | [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) sections 3 and 14.1 |
~~~~

### 3. `C:\pdlf\pdlf-library\specifications-local\spec-pdlf-process-tests.md` > The PR tests

Lines 15 to 23. PR-01, PR-03, PR-05

~~~~
## The PR tests

| ID | Test | Passes when | Level · where | Basis |
|---|---|---|---|---|
| PR-01 | The step starts from the right state | The entry record and step row are complete, and every step the run order names as a dependency is complete | D · ledger | [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md); the run order in [[[pdlf:app-factory/phase-a-init/a01-config\|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) |
| PR-02 | The health check passes | Every check of the health check SOP passes before work on an existing app | 0 · WSL | [[[pdlf:pdlf-library/operating-procedures/sop-health-check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) |
| PR-03 | A gate cannot pass without the developer | An agent's attempt to run `pdlf-gate.sh` or to write the `gates` table is refused by the ledger, because `pdlf_agent` may only read the `gates` table, and every passed gate row was written by the developer's `pdlf-gate.sh` | 0 · ledger, the refused write's error | [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) |
| PR-04 | The security review ran | Sentinel's row for the step is in `triage_findings`, and any Flag or Escalate has the developer's decision | D · ledger | `mb-sentinel-review` |
| PR-05 | The receipt matches its evidence | `ts_report.py --check` passes on the step's receipt | D · output folder | [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) rule 2 |
~~~~

### 4. `C:\dev\project-library-global\test-suite\ts-method.md` > 2. Rules

Lines 49 to 60. Rule 2, named by PR-05

~~~~
## 2. Rules

1. **Every step is tested.** A step ends only when the tests in its test specification pass.
2. **Proof, not claims.** A test counts only when its raw output is saved. Receipt counts are produced from that output by `ts_report.py`, never written by hand.
3. **Test the real code.** A test loads the module it tests; it never holds a copy of it.
4. **Business rules live in pure modules,** with no Anvil imports, no data access and no side effects, so they can be tested on their own. Server modules are thin wrappers around them: the server module handles access and storage, the pure module the business rule.
5. **Attacks are attempted, not reasoned about.** Each security control is proven by trying the attack it stops.
6. **No test is ever made easier to pass.** The code is fixed. A test that is strengthened, merged or removed as a duplicate is listed on the gate block, and the developer's yes at that gate is the recorded approval.
7. **Nothing test-only in the application.** Tests reach the app from outside, through Uplink connections and a browser.
8. **A failure is corrected inside the step that finds it.** At Step 35 a failure while building is corrected at once, its cause found first. The findings of the code reviews are corrected together before the browser is opened, and those of the browser before the last run of the whole suite. Only what a correction changed is looked at again.
9. **Tests are permanent.** The whole suite runs before every release. Every fault found later gets a test before it is fixed.
10. **Levels run in order.** For a feature, Level 2 starts only after Level 1 passes, and Level 3 only after Level 2 passes, so each level tests what the one before has proven.
~~~~

### 5. `C:\dev\project-library-global\test-suite\ts-method.md` > 5. Evidence and findings

Lines 143 to 151. checks.xml and evidence

~~~~
## 5. Evidence and findings

- Evidence goes to `{slug}-project-library\pdlf-outputs\{step}\`: JUnit XML from pytest and the scanner, tool reports, review files and browser reports.
- A test whose tool writes no JUnit XML (the document tests at Level D, the process tests, `anvil --json validate`, gitleaks) has its result recorded by the agent in the step's checks file, `{slug}-{step}-{run}-checks.xml`: JUnit XML with one test case per test ID, named by the ID, the evidence file named in the case's output, and a `failure` element when it fails. The tool's own output is saved beside it. Every result therefore reaches `ts_report.py`.
- Every Step Receipt carries the table `ts_report.py {output folder} --prefix {slug}-{step}-{run}-` prints, unchanged; test PR-05 checks it with `--check`.
- Every failure and finding of Step 35 is recorded in the ledger's `triage_findings` with the test ID and its evidence, and is marked resolved once corrected.
- Severity follows [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) section 21: anything touching security, money or client data is Critical or High.
- Every fixed finding gets a permanent test that fails without the fix.
- Step 35 writes one report for each ticket, `{slug}-e35-{run}-{ticket}-report.md`, whose `## Findings` states every finding or, when there is none, a clean pass. A ticket without that report has failed.
~~~~
