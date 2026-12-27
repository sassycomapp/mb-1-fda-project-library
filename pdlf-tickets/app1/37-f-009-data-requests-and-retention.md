---
title: "37: Data requests and retention"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-8980cddd"
updated: "2026-12-27"
---

## Description

Data requests: find the person, access export, erasure across every feature's handler, restriction and extension; retention tasks.

- **Feature:** f-009; folder `shared-features\shared-f-009\`
- **Forms:** privacy.DataRequestsForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** list_data_requests, record_data_request, find_subject, run_access_export, run_erasure, set_restriction, extend_data_request, close_data_request
- **Tables:** data_requests, contacts, email_suppressions, rate_limits
- **Depends on:** 36

### Acceptance tests

f-009-AT-08, f-009-AT-09, f-009-AT-10, f-009-AT-11, f-009-AT-12, f-009-AT-13, f-009-AT-14, f-009-AT-16, f-009-AT-17, f-009-AT-18, f-009-AT-19, f-009-AT-20, f-016-AT-19, f-018-AT-19, f-048-AT-24

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B11 storage: client's own bucket, encrypted copies, locked retention, restore test, short signed links.
- B12 role changes: server role checks, rank limits, fresh second factor, audit row, one Owner always.

### From the plan

Common. Data requests kept 2 years after closing; consents 7 years; suppressions as a hash after erasure. Each feature registers its erasure and access handler.

## Comments
