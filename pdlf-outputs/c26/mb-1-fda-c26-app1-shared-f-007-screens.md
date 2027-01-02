---
title: "shared-f-007-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-2e467603"
type: record
aliases: ["mb-2e467603"]
---
# shared-f-007 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## HelpForm

Every admin page has the Help button that opens this form (a BaseLayout part). Tickets are read from Mybizz and not kept in the instance. The Owner sees all of them.

### 1. Form

| Item | Value |
|---|---|
| Module path | `help.HelpForm` |
| Purpose | Send Mybizz a problem or a comment and follow the replies |
| Screen type and width | Editor, 900px |
| Layout | `layouts.AdminLayout` |
| Route | `/help` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `text_targets` | `Text` | Response targets (rule 8) | body-medium | — | — |
| `text_privacy` | `Text` | Said before sending (rule 3) | body-small | — | — |
| `rg_type` | `RadioGroupPanel` with `RadioButton` | One of two | — | — | `help.type.tooltip` |
| `cb_stops` | `Checkbox` | Shown only for a problem | — | — | `help.stops.tooltip` |
| `txt_subject` | `TextBox` (outlined) | One line for “Subject”, with the label and `error` state built in | — | — | `help.subject.tooltip` |
| `txt_message` | `TextArea` (outlined) | “Message” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `help.message.tooltip` |
| `fu_screenshot` | `FileLoader`, `file_types` `image/png, image/jpeg` | One PNG or JPEG, at most 5 MB | — | — | `help.screenshot.tooltip` |
| `text_file_error` | `Text` with icon `mi:error`, `live` True | Says why a screenshot was refused; hidden until then | body-medium | — | — |
| `btn_send` | `Button` (filled) | Filled: “Send” is the main action | — | — | `help.send.button.tooltip` |
| `card_tickets` | `Card` with `CardContentContainer` | Keeps everything about “My messages” together as one subject | — | — | — |
| `hdg_tickets` | `Heading` | Names the “My messages” panel, as `Card` has no title of its own | title-medium | — | — |
| `rp_tickets` | `RepeatingPanel` (standard) of `ListItem` | Reference, subject and status; the status is `help.status.*` | — | — | — |
| `li_ticket` | `ListItem`, `clickable` | One message; the whole row opens its thread. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `help.open.tooltip` |
| `btn_more` | `Button` (text) | Text button: “Show more” is a side action, kept quiet; shown while there are more | — | — | `help.more.button.tooltip` |
| `text_unavailable` | `Text`, `live` True | Says that earlier messages cannot be read now; hidden until then | body-medium | — | — |
| `rp_thread` | `RepeatingPanel` (standard) of `Card` | Messages of the thread | — | — | — |
| `txt_reply` | `TextArea` (outlined) | “Reply” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `help.reply.tooltip` |
| `btn_reply` | `Button` (outlined) | Outlined: “Send reply” ranks below the main action | — | — | `help.reply.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| waiting messages | `help_outbox` | `type`, `subject`, `message`, `screenshot`, `stops_business` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `list_my_tickets` | My messages, or a note that they cannot be read now |
| Send | `btn_send_click` | `send_help_message` | Reference shown, or kept to send later |
| Open | `li_ticket_click` | `get_ticket` | The thread |
| Show more | `btn_more_click` | `list_my_tickets` | Older messages |
| Reply | `btn_reply_click` | `reply_to_ticket` | Sent, or kept to send later |

Errors of this form:

- On `txt_subject`, `txt_message` or `txt_reply`: `field_invalid` `common.field.invalid.error`.
- In `text_file_error`: `file_type` and `file_too_large` `help.file.error`.
- In a `Snackbar`: `daily_limit` `help.limit.error`; what was typed stays. After sending `help.sent.message`, or `help.waiting.message` when Mybizz cannot be reached.
- `mgmt_unavailable`: `help.unavailable.message` in `text_unavailable`, in place of the list or the thread.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:help` |
| Heading | `help.empty.heading` |
| Body text | `help.empty.body` |
| Primary action | `btn_send` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `help.title` | Help |
| `help.targets.body` | We answer within 24 hours. For a problem that stops your business we acknowledge within 4 business hours (09:00 to 17:00 UK time). |
| `help.privacy.body` | No customer information is sent unless you type it or show it in a screenshot. |
| `help.type.tooltip` | A problem or a comment. |
| `help.type.problem` | A problem |
| `help.type.feedback` | Feedback |
| `help.stops.tooltip` | Tick if you cannot work. |
| `help.stops` | This stops my business |
| `help.subject.tooltip` | A short title. |
| `help.subject.label` | Subject |
| `help.message.tooltip` | What happened, or what you think. |
| `help.message.label` | Message |
| `help.screenshot.tooltip` | Add one screenshot. |
| `help.screenshot` | Add screenshot |
| `help.send.button.tooltip` | Send to Mybizz. |
| `help.send.button` | Send |
| `help.tickets.title` | My messages |
| `help.open.tooltip` | Read this message. |
| `help.more.button.tooltip` | Load older messages. |
| `help.more.button` | Show more |
| `help.reply.tooltip` | Add to this message. |
| `help.reply.label` | Reply |
| `help.reply.button.tooltip` | Send your reply. |
| `help.reply.button` | Send reply |
| `help.empty.heading` | No messages yet |
| `help.empty.body` | Send us your first message above. |
| `help.waiting.message` | We will send this as soon as we can. |
| `help.sent.message` | Sent. Your reference is {reference}. |
| `help.unavailable.message` | Your earlier messages cannot be read just now. |
| `help.file.error` | Use a PNG or JPEG of at most 5 MB. |
| `help.limit.error` | You have sent the most for today. |
| `help.process.help` | Ask Mybizz for help |
| `common.field.invalid.error` | This value was not accepted. Check it and try again. |
| `help.status.open` | Open |
| `help.status.answered` | Answered |
| `help.status.closed` | Closed |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.help` | `help_send` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-24 | The Help form |
