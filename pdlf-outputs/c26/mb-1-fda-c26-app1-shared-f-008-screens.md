---
title: "shared-f-008-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-091915ab"
type: record
aliases: ["mb-091915ab"]
---
# shared-f-008 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## DataTab

The rows come from files in the business's own storage, not from a table. While an export runs the form asks `get_export_status` every few seconds (a `Timer`).

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.DataTab` |
| Purpose | See the history kept in your storage and export all your data |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `data` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_export` | `Card` with `CardContentContainer` | Keeps everything about “Export your data” together as one subject | — | — | — |
| `hdg_export` | `Heading` | Names the “Export your data” panel, as `Card` has no title of its own | title-medium | — | — |
| `text_export` | `Text` | What the export holds | body-medium | — | — |
| `btn_export` | `Button` (filled) | Filled: “Export all data” is the main action (needs a fresh sign-in check) | — | — | `data.export.button.tooltip` |
| `lpi_export` | `LinearProgressIndicator` | Shows the export is running | — | — | — |
| `tmr_export` | `Timer` (standard) | Asks every 5 seconds while an export runs; the theme has none | — | — | — |
| `btn_download` | `Button` (outlined) | Outlined: “Download” ranks below the main action when ready | — | — | `data.download.button.tooltip` |
| `btn_requests` | `Button` (outlined) | Outlined: “Data requests” ranks below the main action; the one way to that screen | — | — | `data.requests.button.tooltip` |
| `card_history` | `Card` with `CardContentContainer` | Keeps everything about “History” together as one subject | — | — | — |
| `hdg_history` | `Heading` | Names the “History” panel, as `Card` has no title of its own | title-medium | — | — |
| `dd_kind` | `DropdownMenu` (outlined) | “What”: one of three kinds, picked in one field without taking screen space | — | — | `data.kind.tooltip` |
| `dp_start` | `DatePicker` | “From” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `data.from.tooltip` |
| `dp_end` | `DatePicker` | “To” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `data.to.tooltip` |
| `dg_history` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `text_history_error` | `Text` with icon `mi:error`, `live` True | Says that the storage cannot be reached; hidden until then | body-medium | — | — |
| `btn_more` | `Button` (text) | Text button: “Show more” is a side action, kept quiet | — | — | `data.more.button.tooltip` |
| `btn_year` | `Button` (outlined) | The empty state's action; outlined, as the form keeps its one main action | — | — | `data.year.button.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_export_status`, `list_history` | Any export and the history |
| Start export | `btn_export_click` | `start_export` | Running; one at a time |
| Download | `btn_download_click` | `get_export_link` | A link valid 24 hours |
| Choose kind or period | `dd_kind_change`, `dp_start_change`, `dp_end_change`, `btn_more_click` | `list_history` | Rows from your storage |
| Follow the export | `tmr_export_tick` | `get_export_status` | “Download” shows once it is ready, and the timer stops |
| Show a longer period | `btn_year_click` | `list_history` | “From” is set 12 months back and “To” to today, and the rows load again |
| Open the data requests | `btn_requests_click` | none | `privacy.DataRequestsForm` opens |

Errors of this form:

- On `dp_end`: `bad_range` `data.range.error`.
- In `text_history_error`, in place of the rows: `storage_unavailable` `data.storage.error`.
- In a `Snackbar`: `export_running` `data.running.message`, `not_ready` `data.not_ready.message`, `expired` `data.expired.error`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:history` |
| Heading | `data.empty.heading` |
| Body text | `data.empty.body` |
| Primary action | `btn_year` |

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
| `data.export.title` | Export your data |
| `data.export.body` | Every table as a spreadsheet file in one archive, without sample records. The download works for 24 hours. |
| `data.export.button.tooltip` | Make an export of your data. |
| `data.export.button` | Export all data |
| `data.download.button.tooltip` | Download the export. |
| `data.download.button` | Download |
| `data.history.title` | History |
| `data.kind.tooltip` | Audit trail, webhook records or backups. |
| `data.kind.label` | What |
| `data.from.tooltip` | Start of the period. |
| `data.from.label` | From |
| `data.to.tooltip` | End of the period. |
| `data.to.label` | To |
| `data.grid.when.column` | When |
| `data.grid.item.column` | Item |
| `data.grid.who.column` | Who |
| `data.more.button.tooltip` | Load more rows. |
| `data.more.button` | Show more |
| `data.empty.heading` | No history in this period |
| `data.empty.body` | Try an earlier period. |
| `data.storage.error` | Your storage cannot be reached just now. |
| `data.running.message` | An export is already being made. |
| `data.kind.audit` | Audit trail |
| `data.kind.webhooks` | Webhook records |
| `data.kind.backups` | Backups |
| `help.process.export` | Export your data |
| `help.process.history` | Look at your history |
| `data.range.error` | Choose a start before the end. |
| `data.not_ready.message` | The export is not ready yet. |
| `data.expired.error` | This export has ended. Make a new one. |
| `data.requests.button` | Data requests |
| `data.requests.button.tooltip` | Answer people who ask about their data. |
| `data.year.button` | Show the last 12 months |
| `data.year.button.tooltip` | Look at the whole year. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.export` | `settings_export` |
| `help.process.history` | `settings_history` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-31 | The export |

## ExitForm

As f-008 specification, "The closing page". The exit export itself is made at Mybizz's request, not from this form.

### 1. Form

| Item | Value |
|---|---|
| Module path | `storage.ExitForm` |
| Purpose | Tell the Owner the account is closing, where the data is and what to change |
| Screen type and width | Editor, 900px |
| Layout | `layouts.BlankLayout` |
| Route | `/closing` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `text_where` | `Text` | Where the data goes (f-013 1.8, f-008) | body-medium | — | — |
| `text_keys` | `Text` | The keys warning (f-008 security) | body-medium | — | — |
| `text_images` | `Text` | What is not included | body-medium | — | — |
| `btn_export` | `Button` (filled) | Filled: “Export all data” is the main action (needs a fresh sign-in check) | — | — | `exit.export.button.tooltip` |
| `lpi_export` | `LinearProgressIndicator` | Shows the export is running | — | — | — |
| `tmr_export` | `Timer` (standard) | Asks every 5 seconds while an export runs; the theme has none | — | — | — |
| `btn_download` | `Button` (outlined) | Outlined: “Download” ranks below the main action when ready | — | — | `exit.download.button.tooltip` |
| `btn_help` | `Button` (text) | Text button: “Help” is a side action, kept quiet | — | — | `exit.help.button.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_export_status` | Any export already made |
| Start export | `btn_export_click` | `start_export` | Running |
| Download | `btn_download_click` | `get_export_link` | A link valid 24 hours |
| Help | `btn_help_click` | none | `help.HelpForm` opens |
| Follow the export | `tmr_export_tick` | `get_export_status` | “Download” shows once it is ready, and the timer stops |

Errors of this form:

- In a `Snackbar`: `export_running` `data.running.message`, `not_ready` `data.not_ready.message`, `expired` `data.expired.error`.

### 5. Empty State

No empty state: the form asks for input and lists no data.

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
| `exit.title` | This account is closing |
| `exit.where.body` | Your data is copied into your business's own Cloudflare storage, in the exports folder. |
| `exit.keys.body` | The copy holds your saved keys. Change them once this account is closed. |
| `exit.images.body` | Website images are not included; you have the originals. |
| `exit.export.button.tooltip` | Make an export of your data. |
| `exit.export.button` | Export all data |
| `exit.download.button.tooltip` | Download the export. |
| `exit.download.button` | Download |
| `exit.help.button.tooltip` | Ask Mybizz for help. |
| `exit.help.button` | Help |
| `help.process.exit` | When your account closes |
| `data.running.message` | An export is already being made. |
| `data.not_ready.message` | The export is not ready yet. |
| `data.expired.error` | This export has ended. Make a new one. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.exit` | `account_exit` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-31 | Taking the data away |
