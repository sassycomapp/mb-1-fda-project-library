---
title: "22: AI key, layer and helper"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-7f3d4b09"
updated: "2026-12-28"
type: ticket
tags: ["AI and voice"]
aliases: ["mb-7f3d4b09"]
---

## Description

The client's own OpenRouter key, the AI layer with monthly ceiling and fallback, usage record without prompts or replies, and the assists and helper.

- **Feature:** f-022; folder `shared-features\shared-f-022\`
- **Forms:** settings.AiTab, components.AssistButton. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** list_assists, run_assist, get_ai_settings, save_ai_settings, test_ai_key, get_ai_usage
- **Tables:** ai_usage, config
- **Depends on:** 09, 15, 16

### Acceptance tests

f-022-AT-01, f-022-AT-04, f-022-AT-10, f-022-AT-12, f-022-AT-15, f-022-AT-16, f-022-AT-18, f-022-AT-19, f-022-AT-23, f-022-AT-24, f-022-AT-25, f-022-AT-26, f-022-AT-30, f-022-AT-32

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B8 AI provider: minimum context, spend cap, claim check, a person approves every reply the AI writes.
- B13 text to AI: message text marked as data, AI has no tools and no write access, output checked, a person approves.

### From the plan

Common. Data: `ai_usage` 90 days, no prompts or replies. Key in the Vault. Spend cap; no AI for a restricted contact (D23). Ceiling state clears on the new month (D22).

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2, B8, B13); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/09-f-002-vault]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/09-f-002-vault.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/16-f-026-policies-and-consent]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/16-f-026-policies-and-consent.md) (must be finished first); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-022/specification]]](C:/dev/project-library-global/shared-features/shared-f-022/specification.md) (how it works); [[[default:shared-features/shared-f-022/screens]]](C:/dev/project-library-global/shared-features/shared-f-022/screens.md); [[[default:shared-features/shared-f-022/shared-f-022-schema]]](C:/dev/project-library-global/shared-features/shared-f-022/shared-f-022-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-022/tests]]](C:/dev/project-library-global/shared-features/shared-f-022/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** AI and voice.

## Comments
