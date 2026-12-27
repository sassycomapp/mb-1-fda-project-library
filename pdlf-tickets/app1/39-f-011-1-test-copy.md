---
title: "39: Test copy and hosting"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-7dc80860"
updated: "2026-12-27"
---

## Description

`is_test_copy()` and its effects: held emails, no bucket actions, test payment keys, the banner. Hosting behaviour is checked against the release image.

- **Feature:** f-011.1; folder `shared-features\shared-f-011\`
- **Forms:** none (banner on the layouts)
- **Server functions:** is_test_copy (server only)
- **Tables:** activity_log
- **Depends on:** 11, 17

### Acceptance tests

f-011-AT-01, f-011-AT-02, f-011-AT-03, f-011-AT-04, f-011-AT-05, f-011-AT-06, f-011-AT-07, f-011-AT-08, f-011-AT-09

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B10 Mgmt link: bearer token and timestamp, idempotency key, named actions only, every call audited.
- B14 dependencies: pinned packages, secret scan.

### From the plan

Common. A test copy holds no customer personal data, no Vault entry, no live key and no bucket key.

## Comments
