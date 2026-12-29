---
title: "mb-1-fda-f-016-a-tests"
updated: "2026-12-28"
doc-id: "mb-45917fb4"
type: test
tags: ["contacts", "testing"]
aliases: ["mb-45917fb4"]
---
# mb-1-fda-f-016-a — Acceptance tests

The tests this adaptation adds to those of `shared-f-016`. Rule numbers are those of this folder's `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-016-a-AT-01 | A Mybizz-FDA instance | Look for segments on every screen and in the menu | None exists | 1 | LG |
| f-016-a-AT-02 | A lead at `new_enquiry` | The first reply is sent | The lead is at `responded`; the move is on the contact's timeline | 2 | BR |
| f-016-a-AT-03 | A lead at `responded` | The contact books a meeting | The lead is at `meeting_booked` | 2 | BR |
| f-016-a-AT-04 | A lead whose final follow-up has been sent, with no answer | The follow-up run ends | The lead is at `stalled` | 2 | BR |
| f-016-a-AT-05 | A lead at `responded` | A team member moves the lead to `proposal_quote` | The lead is at `proposal_quote`; the move is on the timeline | 2 | LG |
| f-016-a-AT-06 | No contact holds the number | A first WhatsApp message arrives from a number, with no email address; then a second from the same number | One contact, with the number in E.164 form and no email address; both messages on it | 3 | DM |
| f-016-a-AT-07 | The contact form | Save a contact with neither an email address nor a telephone number | Refused; nothing saved | 3 | BR |
| f-016-a-AT-08 | A contact | Enter the company's name and save | Held in `contacts.company`; no companies screen exists | 4 | LG |
| f-016-a-AT-09 | A contact with `do_not_contact` set | A follow-up falls due | Nothing is sent on any channel | 5 | SC |
| f-016-a-AT-10 | A contact with a note | Try to change the note through any screen or server function | No function allows it; a further note is added beside it | 5 | SC |

## Links

- **Built from:** [[[mb-1-fda-project-library:features/mb-1-fda-f-016-a/scope]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/features/mb-1-fda-f-016-a/scope.md) (the adaptation's rules).
- **Varies:** [[[default:shared-features/shared-f-016/tests]]](C:/dev/project-library-global/shared-features/shared-f-016/tests.md).
- **Topics:** contacts; testing.
