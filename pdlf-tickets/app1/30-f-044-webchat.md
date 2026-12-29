---
title: "30: Webchat"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-5d1e33ea"
updated: "2026-12-28"
type: ticket
tags: ["messages", "website pages"]
aliases: ["mb-5d1e33ea"]
---

## Description

The chat bubble on the client's site, anonymous sessions, opt-out confirmation on screen (D29) and retention of anonymous chats.

- **Feature:** f-044; folder `shared-features\shared-f-044\`
- **Forms:** settings.WebchatTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server-served pages:** the chat page `/_/embed/chat`, built from its screen requirement
- **Server functions:** save_webchat_settings, reply_in_chat, the public chat endpoints, get_webchat_settings, webchat_page (endpoint)
- **Tables:** webchat_sessions, messages
- **Depends on:** 16, 26

### Acceptance tests

f-044-AT-01, f-044-AT-02, f-044-AT-03, f-044-AT-04, f-044-AT-05, f-044-AT-06, f-044-AT-07, f-044-AT-08, f-044-AT-09, f-044-AT-10, f-044-AT-11, f-044-AT-12, f-044-AT-13, f-044-AT-14, f-044-AT-15, f-044-AT-17, f-044-AT-18, f-044-AT-19, f-044-AT-20, f-044-AT-21

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B1 public input: server validation, limit per address (D41), allowed domains, escaped output, signed links with expiry.
- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B13 text to AI: message text marked as data, AI has no tools and no write access, output checked, a person approves.

### From the plan

Common. Data: session key stored as a hash; anonymous chats 30 to 365 days (default 90). Off until a Privacy Policy is published (D30). D20.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B1, B2, B13); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/16-f-026-policies-and-consent]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/16-f-026-policies-and-consent.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/26-f-049-approval-and-action-queue]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/26-f-049-approval-and-action-queue.md) (must be finished first); [[[default:anvil-docs/how-to/serving-ui-from-http-routes]]](C:/dev/project-library-global/anvil-docs/how-to/serving-ui-from-http-routes.md) (server-served chat page); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-044/specification]]](C:/dev/project-library-global/shared-features/shared-f-044/specification.md) (how it works); [[[default:shared-features/shared-f-044/screens]]](C:/dev/project-library-global/shared-features/shared-f-044/screens.md); [[[default:shared-features/shared-f-044/shared-f-044-schema]]](C:/dev/project-library-global/shared-features/shared-f-044/shared-f-044-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-044/tests]]](C:/dev/project-library-global/shared-features/shared-f-044/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** messages; website pages.

## Comments
