---
title: "17: Email sending"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-d3419d74"
updated: "2026-12-27"
---

## Description

Sending through Amazon SES: completes `send_email` and its adapter, the client's own domain (D1) or the shared `reply.fda.mybizz.live` address (D2), templates, suppressions, caps and the send log.

- **Feature:** f-018.2; folder `shared-features\shared-f-018\`
- **Forms:** settings.EmailTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** get_email_settings, set_email_mode, get_templates, save_template, reset_template, request_domain_records, check_domain_records, email_pause (management action), the SES events endpoint, send_email (server only)
- **Tables:** email_config, email_log, email_suppressions, email_templates, delivery_logs
- **Depends on:** 09, 10, 11, 12

### Acceptance tests

f-018-AT-01, f-018-AT-05, f-018-AT-06, f-018-AT-07, f-018-AT-08, f-018-AT-10, f-018-AT-11, f-018-AT-22, f-018-AT-23, f-018-AT-24, f-018-AT-26, f-008-AT-13

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B4 email: signature and topic check, one intake (D42), de-duplication (D39), send caps.
- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.

### From the plan

Common. Data: email log 90 days; suppression kept, as a hash after erasure. Platform secrets: email keys. Export duty: CSV; at exit every email still in the instance with its attachments (ticket 36). Fair-use send caps.

## Comments
