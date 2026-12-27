---
title: "32: WhatsApp"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-47ba127e"
updated: "2026-12-27"
---

## Description

WhatsApp connection through the Mgmt relay, receiving and sending, templates, the 24-hour window and files.

- **Feature:** f-046; folder `shared-features\shared-f-046\`
- **Forms:** settings.WhatsAppTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** start_whatsapp_connect, connect_whatsapp, disconnect_whatsapp, send_whatsapp_test, resubmit_template, get_whatsapp_settings
- **Tables:** whatsapp_templates, channel_status, messages
- **Depends on:** 11, 26, 27

### Acceptance tests

f-046-AT-01, f-046-AT-02, f-046-AT-03, f-046-AT-04, f-046-AT-05, f-046-AT-06, f-046-AT-07, f-046-AT-08, f-046-AT-09, f-046-AT-10, f-046-AT-11, f-046-AT-12, f-046-AT-13, f-046-AT-14, f-046-AT-15, f-046-AT-16, f-046-AT-17, f-046-AT-18, f-046-AT-19, f-046-AT-20, f-046-AT-21, f-016-a-AT-06, f-021-AT-05

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B5 WhatsApp: signature check, de-duplication, file type and size limits.
- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.
- B13 text to AI: message text marked as data, AI has no tools and no write access, output checked, a person approves.

### From the plan

Common. Data: files in the bucket, as their message. Token in the Vault. Webhook payloads not kept (D6).

## Comments
