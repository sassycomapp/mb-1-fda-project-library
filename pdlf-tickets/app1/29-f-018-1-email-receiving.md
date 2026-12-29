---
title: "29: Email receiving"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-99769404"
updated: "2026-12-28"
type: ticket
tags: ["messages"]
aliases: ["mb-99769404"]
---

## Description

Receiving enquiries forwarded to the instance, attachments to the bucket, purge and archive rules (D24).

- **Feature:** f-018.1; folder `shared-features\shared-f-018\`
- **Forms:** settings.EmailTab (receiving). Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** SES inbound endpoint, process_inbound, retry_ses_events, purge_trash_and_spam (server only)
- **Tables:** email_messages, email_config, webhook_log
- **Depends on:** 17, 24, 11

### Acceptance tests

f-018-AT-02, f-018-AT-03, f-018-AT-04, f-018-AT-17, f-018-AT-18, f-018-AT-21

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B4 email: signature and topic check, one intake (D42), de-duplication (D39), send caps.
- B11 storage: client's own bucket, encrypted copies, locked retention, restore test, short signed links.

### From the plan

Common. Data: body 90 days in the table then the bucket; attachments in the bucket. Export duty: every email with attachments at exit.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B4, B11); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/17-f-018-2-email-sending]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/17-f-018-2-email-sending.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/24-f-048-intake-and-drafting]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/24-f-048-intake-and-drafting.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/11-f-008-storage-backups-and-history]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/11-f-008-storage-backups-and-history.md) (must be finished first); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (inbound endpoint); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-018/specification]]](C:/dev/project-library-global/shared-features/shared-f-018/specification.md) (how it works); [[[default:shared-features/shared-f-018/screens]]](C:/dev/project-library-global/shared-features/shared-f-018/screens.md); [[[default:shared-features/shared-f-018/shared-f-018-schema]]](C:/dev/project-library-global/shared-features/shared-f-018/shared-f-018-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-018/tests]]](C:/dev/project-library-global/shared-features/shared-f-018/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** messages.

## Comments
