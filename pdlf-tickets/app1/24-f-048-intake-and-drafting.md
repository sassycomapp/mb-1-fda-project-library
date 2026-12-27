---
title: "24: Enquiry intake and drafting"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-4522765a"
updated: "2026-12-27"
---

## Description

One intake module for every channel: store first, ignore repeats in one transaction, claim before processing, 12-second burst, opt-out words, contact and lead matching, classification, drafting with claim check, urgent and high-value notices, and the sweep.

- **Feature:** f-048; folder `shared-features\shared-f-048\`
- **Forms:** none
- **Server functions:** intake and drafting tasks, sweep every 5 minutes (server only, `server_shared/intake`)
- **Tables:** messages, pending_bursts, channel_status, leads, contacts, contact_events
- **Depends on:** 13, 17, 22, 23

### Acceptance tests

f-048-AT-01, f-048-AT-02, f-048-AT-03, f-048-AT-04, f-048-AT-05, f-048-AT-06, f-048-AT-07, f-048-AT-08, f-048-AT-09, f-048-AT-12, f-048-AT-13, f-048-AT-14, f-048-AT-15, f-048-AT-16, f-048-AT-17, f-048-AT-18, f-048-AT-20, f-048-AT-21, f-048-AT-22, f-048-AT-23, f-048-AT-26

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B1 public input: server validation, limit per address (D41), allowed domains, escaped output, signed links with expiry.
- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B4 email: signature and topic check, one intake (D42), de-duplication (D39), send caps.
- B13 text to AI: message text marked as data, AI has no tools and no write access, output checked, a person approves.

### From the plan

Common. D33, D34, D39, D40, D42, D43, D12, D23. No connection held in the burst wait. Data: messages Personal, contact life. Export duty: CSV (ticket 36).

## Comments
