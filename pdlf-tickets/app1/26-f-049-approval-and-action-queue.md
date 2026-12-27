---
title: "26: Approval and action queue"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-f25d2ac2"
updated: "2026-12-27"
---

## Description

The three approval modes, the pledge, the action queue as the team home screen (D4), one-click actions inside one transaction (D32), claim-then-send (D38), immediate notice email (D35), and draft supersede (D34). The two front desk settings (urgent notice recipient and high-value figure) sit on the Approval and follow-up tab. Builds the in-app notices and the management action `push_notification`; a booking message awaiting approval expires at the booking's start or cancellation (D15); Admin and Staff see their `booking_changed` items (D16).

- **Feature:** f-049; folder `shared-features\shared-f-049\`
- **Forms:** queue.ActionQueueForm, settings.ApprovalTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** list_items, save_front_desk_settings, approve, edit_and_send, reject, dismiss_item, snooze_item, give_pledge, push_notification (management action), decide, raise_item (server only), get_front_desk_settings
- **Tables:** action_queue, messages, notifications, config
- **Depends on:** 17, 24, 25

### Acceptance tests

f-049-AT-01, f-049-AT-02, f-049-AT-03, f-049-AT-04, f-049-AT-05, f-049-AT-06, f-049-AT-07, f-049-AT-08, f-049-AT-09, f-049-AT-10, f-049-AT-11, f-049-AT-12, f-049-AT-14, f-049-AT-15, f-049-AT-16, f-049-AT-17, f-049-AT-20, f-049-AT-21, f-049-AT-22, f-016-a-AT-02, f-022-AT-13, f-022-AT-14, f-043-AT-15, f-048-AT-02, f-048-AT-21, f-048-AT-22, f-048-AT-23

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B8 AI provider: minimum context, spend cap, claim check, a person approves every reply the AI writes.
- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.
- B13 text to AI: message text marked as data, AI has no tools and no write access, output checked, a person approves.

### From the plan

Common. D32, D35, D38. Data: queue Personal, contact life; Staff see own or unassigned. A send is never repeated by the system. Notice email holds no enquiry text.

## Comments
