---
title: "22: AI key, layer and helper"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-7f3d4b09"
updated: "2026-12-27"
---

## Description

The client's own OpenRouter key, the AI layer with monthly ceiling and fallback, usage record without prompts or replies, and the assists and helper.

- **Feature:** f-022; folder `shared-features\shared-f-022\`
- **Forms:** settings.AiTab, components.AssistButton. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** list_assists, run_assist, get_ai_settings, save_ai_settings, test_ai_key, get_ai_usage
- **Tables:** ai_usage, config
- **Depends on:** 09, 15, 16

### Acceptance tests

f-022-AT-01, f-022-AT-04, f-022-AT-10, f-022-AT-12, f-022-AT-13, f-022-AT-14, f-022-AT-15, f-022-AT-16, f-022-AT-18, f-022-AT-19, f-022-AT-20, f-022-AT-23, f-022-AT-24, f-022-AT-25, f-022-AT-26, f-022-AT-27, f-022-AT-30, f-022-AT-32

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B8 AI provider: minimum context, spend cap, claim check, human approval of every reply.
- B13 text to AI: message text marked as data, AI has no tools and no write access, output checked, a person approves.

### From the plan

Common. Data: `ai_usage` 90 days, no prompts or replies. Key in the Vault. Spend cap; no AI for a restricted contact (D23). Ceiling state clears on the new month (D22).

## Comments
