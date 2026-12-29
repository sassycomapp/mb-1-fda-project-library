---
title: "23: Knowledge and saved replies"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-8721e02b"
updated: "2026-12-28"
type: ticket
tags: ["AI and voice"]
aliases: ["mb-8721e02b"]
---

## Description

FAQs and saved replies with approval, prohibited claims, the knowledge pack the drafting reads, and Admin and Staff drafts.

- **Feature:** f-043; folder `shared-features\shared-f-043\`
- **Forms:** knowledge.KnowledgeForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** list_faqs, list_saved_replies, save_faq, save_saved_reply, approve_faq, archive_faq, approve_saved_reply, archive_saved_reply, save_to_faqs, insert_saved_reply, preview_knowledge
- **Tables:** faqs, saved_replies
- **Depends on:** 15, 22

### Acceptance tests

f-043-AT-01, f-043-AT-02, f-043-AT-04, f-043-AT-05, f-043-AT-06, f-043-AT-08, f-043-AT-09, f-043-AT-10, f-043-AT-11, f-043-AT-12, f-043-AT-13, f-043-AT-14, f-043-AT-16, f-043-AT-18, f-043-AT-19, f-022-AT-20, f-022-AT-27

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B8 AI provider: minimum context, spend cap, claim check, a person approves every reply the AI writes.
- B13 text to AI: message text marked as data, AI has no tools and no write access, output checked, a person approves.

### From the plan

Common. Data: internal, life of instance. Export duty: CSV (ticket 36).

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2, B8, B13); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/22-f-022-ai-key-layer-and-helper]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/22-f-022-ai-key-layer-and-helper.md) (must be finished first); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-043/specification]]](C:/dev/project-library-global/shared-features/shared-f-043/specification.md) (how it works); [[[default:shared-features/shared-f-043/screens]]](C:/dev/project-library-global/shared-features/shared-f-043/screens.md); [[[default:shared-features/shared-f-043/shared-f-043-schema]]](C:/dev/project-library-global/shared-features/shared-f-043/shared-f-043-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-043/tests]]](C:/dev/project-library-global/shared-features/shared-f-043/tests.md); [[[default:shared-features/shared-f-022/tests]]](C:/dev/project-library-global/shared-features/shared-f-022/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** AI and voice.

## Comments
