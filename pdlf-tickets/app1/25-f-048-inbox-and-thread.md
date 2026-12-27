---
title: "25: Inbox and conversation"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-8f994689"
updated: "2026-12-27"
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

## Comments
