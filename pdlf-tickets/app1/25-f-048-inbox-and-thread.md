---
title: "25: Inbox and thread"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-8f994689"
updated: "2026-12-27"
---

## Description

The inbox, the thread with its timeline, releasing spam, redraft and channel settings.

- **Feature:** f-048; folder `shared-features\shared-f-048\`
- **Forms:** inbox.InboxForm, inbox.ThreadForm, settings.ChannelsTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** list_inbox, get_thread, release_spam, redraft, save_front_desk_settings
- **Tables:** messages, channel_status, config
- **Depends on:** 24

### Acceptance tests

f-048-AT-10, f-048-AT-11, f-048-AT-19, f-048-AT-24

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. Admin all, Staff own. Data: erased with the person (ticket 37).

## Comments
