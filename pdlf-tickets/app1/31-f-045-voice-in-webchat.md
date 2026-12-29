---
title: "31: Voice in webchat"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-ae78d1cb"
updated: "2026-12-28"
type: ticket
tags: ["AI and voice"]
aliases: ["mb-ae78d1cb"]
---

## Description

Spoken questions and replies in webchat with the chosen voice.

- **Feature:** f-045; folder `shared-features\shared-f-045\`
- **Forms:** settings.VoiceTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server-served pages:** the chat page `/_/embed/chat` (voice), built from its screen requirement
- **Server functions:** save_voice_settings, play_voice_sample, get_voice_settings
- **Tables:** webchat_sessions, ai_usage
- **Depends on:** 22, 30

### Acceptance tests

f-045-AT-01, f-045-AT-02, f-045-AT-03, f-045-AT-04, f-045-AT-05, f-045-AT-06, f-045-AT-07, f-045-AT-08, f-045-AT-09, f-045-AT-10, f-045-AT-11, f-045-AT-12, f-045-AT-13, f-045-AT-15, f-045-AT-16, f-045-AT-17, f-006-AT-19

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B1 public input: server validation, limit per address (D41), allowed domains, escaped output, signed links with expiry.
- B8 AI provider: minimum context, spend cap, claim check, a person approves every reply the AI writes.

### From the plan

Common. Visitor audio is not stored: discarded after transcription. Voice is paid by Mybizz and limited by the fair-use limits; the client's AI ceiling covers drafting only.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B1, B8); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/22-f-022-ai-key-layer-and-helper]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/22-f-022-ai-key-layer-and-helper.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/30-f-044-webchat]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/30-f-044-webchat.md) (must be finished first); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-045/specification]]](C:/dev/project-library-global/shared-features/shared-f-045/specification.md) (how it works); [[[default:shared-features/shared-f-045/screens]]](C:/dev/project-library-global/shared-features/shared-f-045/screens.md).
- **Tested by:** [[[default:shared-features/shared-f-045/tests]]](C:/dev/project-library-global/shared-features/shared-f-045/tests.md); [[[default:shared-features/shared-f-006/tests]]](C:/dev/project-library-global/shared-features/shared-f-006/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** AI and voice.

## Comments
