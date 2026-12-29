---
title: "25: Inbox and conversation"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-8f994689"
updated: "2026-12-28"
type: ticket
tags: ["messages", "screens"]
aliases: ["mb-8f994689"]
---

## Description

The inbox, the conversation with its timeline, releasing spam and redraft.

- **Feature:** f-048; folder `shared-features\shared-f-048\`
- **Forms:** inbox.InboxForm, inbox.ThreadForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** list_inbox, get_thread, release_spam, redraft
- **Tables:** messages, channel_status
- **Depends on:** 24

### Acceptance tests

f-048-AT-10, f-048-AT-11, f-048-AT-19

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. Admin all, Staff own. Data: erased with the person (ticket 37).

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/24-f-048-intake-and-drafting]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/24-f-048-intake-and-drafting.md) (must be finished first); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-048/specification]]](C:/dev/project-library-global/shared-features/shared-f-048/specification.md) (how it works); [[[default:shared-features/shared-f-048/screens]]](C:/dev/project-library-global/shared-features/shared-f-048/screens.md); [[[default:shared-features/shared-f-048/shared-f-048-schema]]](C:/dev/project-library-global/shared-features/shared-f-048/shared-f-048-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-048/tests]]](C:/dev/project-library-global/shared-features/shared-f-048/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** messages; screens.

## Comments
