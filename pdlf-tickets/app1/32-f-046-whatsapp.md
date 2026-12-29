---
title: "32: WhatsApp"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-47ba127e"
updated: "2026-12-28"
type: ticket
tags: ["messages"]
aliases: ["mb-47ba127e"]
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

## Links

- **Governs:** [[[default:security-global/threat-models/sec-inbound-messaging-providers]]](C:/dev/project-library-global/security-global/threat-models/sec-inbound-messaging-providers.md) (delivery checks); [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B5, B10, B13); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/11-f-008-storage-backups-and-history]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/11-f-008-storage-backups-and-history.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/26-f-049-approval-and-action-queue]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/26-f-049-approval-and-action-queue.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/27-f-020-1-web-enquiry-form]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/27-f-020-1-web-enquiry-form.md) (must be finished first); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-046/specification]]](C:/dev/project-library-global/shared-features/shared-f-046/specification.md) (how it works); [[[default:shared-features/shared-f-046/screens]]](C:/dev/project-library-global/shared-features/shared-f-046/screens.md); [[[default:shared-features/shared-f-046/shared-f-046-schema]]](C:/dev/project-library-global/shared-features/shared-f-046/shared-f-046-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-046/tests]]](C:/dev/project-library-global/shared-features/shared-f-046/tests.md); [[[default:shared-features/shared-f-021/tests]]](C:/dev/project-library-global/shared-features/shared-f-021/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** messages.

## Comments
