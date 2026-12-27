---
title: "41: Mybizz front desk"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-9c45d1ce"
updated: "2026-12-27"
---

## Description

Mybizz's own front desk as a Mybizz-FDA instance: no App 1 code of its own; the listed checks prove it can be set up and used.

- **Feature:** f-014.2; folder `shared-features\shared-f-014\`
- **Forms:** none
- **Server functions:** none
- **Tables:** none
- **Depends on:** 40

### Acceptance tests

f-014-AT-01, f-014-AT-15, f-014-AT-20

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B1 public input: server validation, limit per address (D41), allowed domains, escaped output, signed links with expiry.

### From the plan

Common. The Privacy Policy on `mybizz.live` is published first.

## Comments
