---
title: "24: Enquiry intake and drafting"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-4522765a"
updated: "2026-12-28"
type: ticket
tags: ["messages", "AI and voice"]
aliases: ["mb-4522765a"]
---

## Description

One intake module for every channel: store first, ignore repeats in one transaction, claim before processing, 12-second burst, opt-out words, contact and lead matching, classification, drafting with claim check, urgent and high-value notices, and the sweep.

- **Feature:** f-048; folder `shared-features\shared-f-048\`
- **Forms:** none
- **Server functions:** intake and drafting tasks, sweep every 5 minutes (server only, `server_shared/intake`)
- **Tables:** messages, pending_bursts, channel_status, leads, contacts, contact_events
- **Depends on:** 13, 17, 22, 23

### Acceptance tests

f-048-AT-01, f-048-AT-03, f-048-AT-04, f-048-AT-05, f-048-AT-06, f-048-AT-07, f-048-AT-08, f-048-AT-09, f-048-AT-12, f-048-AT-13, f-048-AT-14, f-048-AT-15, f-048-AT-16, f-048-AT-17, f-048-AT-18, f-048-AT-20, f-048-AT-26, f-043-AT-07, f-043-AT-17

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B1 public input: server validation, limit per address (D41), allowed domains, escaped output, signed links with expiry.
- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B4 email: signature and topic check, one intake (D42), de-duplication (D39), send caps.
- B13 text to AI: message text marked as data, AI has no tools and no write access, output checked, a person approves.

### From the plan

Common. D33, D34, D39, D40, D42, D43, D12, D23. No connection held in the burst wait. Data: messages Personal, contact life. Export duty: CSV (ticket 36).

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B1, B2, B4, B13); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/13-f-016-leads-and-stages]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/13-f-016-leads-and-stages.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/17-f-018-2-email-sending]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/17-f-018-2-email-sending.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/22-f-022-ai-key-layer-and-helper]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/22-f-022-ai-key-layer-and-helper.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/23-f-043-knowledge-and-saved-replies]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/23-f-043-knowledge-and-saved-replies.md) (must be finished first); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (ignoring repeats); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (processing); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-048/specification]]](C:/dev/project-library-global/shared-features/shared-f-048/specification.md) (how it works); [[[default:shared-features/shared-f-048/shared-f-048-schema]]](C:/dev/project-library-global/shared-features/shared-f-048/shared-f-048-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-048/tests]]](C:/dev/project-library-global/shared-features/shared-f-048/tests.md); [[[default:shared-features/shared-f-043/tests]]](C:/dev/project-library-global/shared-features/shared-f-043/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** messages; AI and voice.

## Comments
