---
title: "mb-1-fda-f-016-a-tests"
updated: "2026-12-22"
doc-id: "mb-6d8b05fd"
---
# mb-1-fda-f-016-a — Acceptance tests

Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md). The shared tests of f-016 apply as well, except those of rules this adaptation sets aside.

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-016-a-AT-01 | A Mybizz-FDA instance | Open contacts and leads | No segment screen or function exists | 1 | SC |
| f-016-a-AT-02 | A new enquiry | Send the first reply, book a meeting on a second lead, finish the follow-ups on a third | The stages become `responded`, `meeting_booked` and `stalled`; a team member can move them | 2 | BR |
| f-016-a-AT-03 | A WhatsApp enquiry with no email address | Receive a second from the same number | One contact holds both | 3 | BR |
| f-016-a-AT-04 | A contact | Enter a company name | It is held as text on the contact | 4 | LG |
| f-016-a-AT-05 | A contact marked `do_not_contact` | A follow-up falls due | Nothing is sent; the timeline entry cannot be edited | 5 | SC |
