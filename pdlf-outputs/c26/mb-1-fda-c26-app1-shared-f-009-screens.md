---
title: "shared-f-009-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-571e1639"
type: record
aliases: ["mb-571e1639"]
---
# shared-f-009 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## DataRequestsForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `privacy.DataRequestsForm` |
| Purpose | Record and answer people's requests about their data, with each deadline |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/data-requests` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `btn_add` | `Button` (filled) | Filled: “Record request” is the main action | — | — | `privacy.add.button.tooltip` |
| `dd_status` | `DropdownMenu` (outlined) | “State”: one of three states, picked in one field without taking screen space | — | — | `privacy.status.tooltip` |
| `dg_requests` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `lnk_request` | `Link` | Opens the request | — | — | `privacy.open.tooltip` |
| `dlg_request` | `Dialog`, modal detail 640px, headline `privacy.add.button` for a new request, else `privacy.detail.title` | Keeps the list in place | — | — | — |
| `dd_kind` | `DropdownMenu` (outlined) | “Request”: one of six kinds, picked in one field without taking screen space | — | — | `privacy.kind.tooltip` |
| `txt_email` | `TextBox` (outlined) | One line for “Person's email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `privacy.email.tooltip` |
| `txt_name` | `TextBox` (outlined) | One line for “Person's name”, with the label and `error` state built in | — | — | `privacy.name.tooltip` |
| `dp_received` | `DatePicker` | “Received on” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `privacy.received.tooltip` |
| `dd_via` | `DropdownMenu` (outlined) | “How it came”: one of a fixed set, picked in one field without taking screen space | — | — | `privacy.via.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `btn_cancel` | `Button` (outlined) | Outlined: closes without doing anything | — | — | `common.cancel.button.tooltip` |
| `btn_find` | `Button` (outlined) | Outlined: “Find records” ranks below the main action | — | — | `privacy.find.button.tooltip` |
| `rp_rows` | `RepeatingPanel` (standard) of `ListItem` | The records found, by table | — | — | — |
| `btn_export` | `Button` (outlined) | Outlined: “Make copy” ranks below the main action (fresh sign-in check) | — | — | `privacy.export.button.tooltip` |
| `btn_download` | `Button` (outlined) | Outlined: “Download” ranks below the main action; shown once the copy is ready | — | — | `data.download.button.tooltip` |
| `btn_erase` | `Button` (text) | Text button: “Erase” is a side action, kept quiet (destructive, fresh sign-in check) | — | — | `privacy.erase.button.tooltip` |
| `sw_restrict` | `Switch`, `label` `privacy.restrict.label`, beside a `Text` | An on or off setting; the `Text` shows its name and the `label` gives it to screen readers | — | — | `privacy.restrict.tooltip` |
| `btn_extend` | `Button` (text) | Text button: “Extend deadline” is a side action, kept quiet | — | — | `privacy.extend.button.tooltip` |
| `txt_outcome` | `TextArea` (outlined) | “What was done” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `privacy.outcome.tooltip` |
| `dd_result` | `DropdownMenu` (outlined) | “Result”: done or refused; “Close request” is enabled once it is chosen | — | — | `privacy.result.tooltip` |
| `btn_close` | `Button` (outlined) | Outlined: “Close request” ranks below the main action | — | — | `privacy.close.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `privacy.erase.button` | Confirms erasure | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: the main action of the dialog, named for what it does | — | — | `privacy.erase.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `common.cancel.button.tooltip` |
| `dlg_extend` | `Dialog`, modal form 480px, headline `privacy.extend.button` | Asks for the months and the reason; it takes the place of `dlg_request` | — | — | — |
| `dd_months` | `DropdownMenu` (outlined) | “Months”: one or two | — | — | `privacy.months.tooltip` |
| `txt_extend_reason` | `TextBox` (outlined) | One line for “Reason”, with the label and `error` state built in | — | — | `privacy.extend_reason.tooltip` |
| `btn_extend_save` | `Button` (filled) | Filled: the main action of the dialog, named for what it does | — | — | `privacy.extend.button.tooltip` |
| `btn_extend_cancel` | `Button` (outlined) | Outlined: goes back and changes nothing | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| rows and detail | `data_requests` | `kind`, `subject_email`, `subject_name`, `received_at`, `received_via`, `due_at`, `status`, `outcome`, `restricted`, `extension_reason`, `subject_rows` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load, filter | `form_show`, `dd_status_change` | `list_data_requests` | Requests with deadlines |
| Record | `btn_save_click` | `record_data_request` | Added |
| Find | `btn_find_click` | `find_subject` | Records listed |
| Make copy | `btn_export_click` | `run_access_export` | `btn_download` appears |
| Download the copy | `btn_download_click` | none | The file downloads from the signed link, valid 24 hours |
| Ask before erasing | `btn_erase_click` | none | `dlg_confirm` opens |
| Erase | `btn_do_click` | `run_erasure` | Erased |
| Do not erase | `btn_do_cancel_click` | none | The first dialog shows again |
| Restrict | `sw_restrict_change` | `set_restriction` | Saved |
| Ask for the extension | `btn_extend_click` | none | `dlg_extend` opens |
| Extend | `btn_extend_save_click` | `extend_data_request` | New deadline |
| Do not extend | `btn_extend_cancel_click` | none | The first dialog shows again |
| Close | `btn_close_click` | `close_data_request` | Closed |
| Start a request | `btn_add_click` | none | The dialog opens empty |
| Open a request | `lnk_request_click` | none | The dialog opens with that request |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

Errors of this form:

- On the field it names: `field_invalid` `common.field.invalid.error`.
- On `dd_months`: `too_late` `privacy.extend.error`, `too_long` `privacy.extend.long.error`.
- A new request shows the fields of “Record” only; the rest shows once it is saved.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:privacy_tip` |
| Heading | `privacy.empty.heading` |
| Body text | `privacy.empty.body` |
| Primary action | `btn_add` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | none |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `privacy.title` | Data requests |
| `privacy.add.button.tooltip` | Note a new request. |
| `privacy.add.button` | Record request |
| `privacy.status.tooltip` | Filter by state. |
| `privacy.status.label` | State |
| `privacy.grid.who.column` | Person |
| `privacy.grid.kind.column` | Request |
| `privacy.grid.due.column` | Due |
| `privacy.grid.status.column` | State |
| `privacy.open.tooltip` | Work on this request. |
| `privacy.open` | Open |
| `privacy.detail.title` | Request |
| `privacy.kind.tooltip` | What the person asks for. |
| `privacy.kind.label` | Request |
| `privacy.email.tooltip` | Used to find their records. |
| `privacy.email.label` | Person's email |
| `privacy.name.tooltip` | Their name. |
| `privacy.name.label` | Person's name |
| `privacy.received.tooltip` | The day it arrived. |
| `privacy.received.label` | Received on |
| `privacy.via.tooltip` | Email, phone and so on. |
| `privacy.via.label` | How it came |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `privacy.find.button.tooltip` | Find the person's records. |
| `privacy.find.button` | Find records |
| `privacy.export.button.tooltip` | Make a copy of their data. |
| `privacy.export.button` | Make copy |
| `data.download.button.tooltip` | Download the export. |
| `data.download.button` | Download |
| `privacy.erase.button.tooltip` | Erase their data. |
| `privacy.erase.button` | Erase |
| `privacy.restrict.tooltip` | No marketing, automatic messages or AI. |
| `privacy.restrict.label` | Restrict use |
| `privacy.extend.button.tooltip` | Add one or two months. |
| `privacy.extend.button` | Extend deadline |
| `privacy.outcome.tooltip` | Or why it was refused. |
| `privacy.outcome.label` | What was done |
| `privacy.close.button.tooltip` | Mark it done or refused. |
| `privacy.close.button` | Close request |
| `privacy.empty.heading` | No requests |
| `privacy.empty.body` | Record a request as soon as it arrives. |
| `privacy.erase.body` | Erase this person's data? This cannot be undone. |
| `privacy.extend.error` | It is too late to extend. |
| `privacy.kind.access` | A copy of their data |
| `privacy.kind.rectification` | Correction |
| `privacy.kind.erasure` | Erasure |
| `privacy.kind.restriction` | Restriction |
| `privacy.kind.objection` | Objection |
| `privacy.kind.portability` | Data to take elsewhere |
| `help.process.data_request` | Answer a data request |
| `privacy.result.label` | Result |
| `privacy.result.tooltip` | Say whether it was done or refused. |
| `privacy.state.open` | Open |
| `privacy.state.done` | Done |
| `privacy.state.refused` | Refused |
| `privacy.via.email` | Email |
| `privacy.via.portal` | Customer account |
| `privacy.via.phone` | Phone |
| `privacy.via.letter` | Letter |
| `privacy.via.in_person` | In person |
| `privacy.months.label` | Months |
| `privacy.months.tooltip` | One or two months more. |
| `privacy.extend_reason.label` | Reason |
| `privacy.extend_reason.tooltip` | Why more time is needed. |
| `privacy.extend.long.error` | The law allows two months more at most. |
| `common.field.invalid.error` | This value was not accepted. Check it and try again. |
| `privacy.found.contacts` | Contact details |
| `privacy.found.contact_events` | Timeline |
| `privacy.found.leads` | Leads |
| `privacy.found.messages` | Messages |
| `privacy.found.email_messages` | Emails |
| `privacy.found.bookings` | Bookings |
| `privacy.found.webchat_sessions` | Website chats |
| `privacy.found.users` | Account |
| `privacy.found.activity_log` | Audit trail |
| `privacy.found.other` | Other records |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.data_request` | `privacy_request` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-30 | The whole of answering |
