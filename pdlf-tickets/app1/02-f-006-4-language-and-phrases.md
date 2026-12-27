---
title: "02: Languages and phrase keys"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-64dcb11f"
updated: "2026-12-27"
---

## Description

The five language files and phrase keys, which language a screen uses, and saving the business and user language. A missing key in one language stops that language being offered.

- **Feature:** f-006.4; folder `shared-features\shared-f-006\`
- **Forms:** none
- **Server functions:** get_offered_languages, set_app_language
- **Tables:** users, business_profile
- **Depends on:** 01

### Acceptance tests

f-006-AT-01, f-006-AT-03, f-006-AT-05, f-006-AT-06, f-006-AT-08, f-006-AT-16

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. No new data.

## Comments
