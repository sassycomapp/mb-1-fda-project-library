---
title: "shared-f-002-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-0d670353"
type: record
aliases: ["mb-0d670353"]
---
# shared-f-002 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## VaultForm

One view shows at a time:

1. **Set-up:** `card_enrol` with the picture, the key in letters, `txt_code` and `btn_confirm_enrol`.
2. **Closed:** `txt_code`, `btn_open` and `btn_reset`.
3. **Open:** the list and `btn_close`. It closes by itself when its time ends, and `vault.closed.message` shows.

The icon of the "Set" state takes `theme:status-success` and that of "Not set" `theme:status-pending`.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.VaultForm` |
| Purpose | The Owner keeps the business's keys for outside services, behind a second code |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `vault` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `text_intro` | `Text` | Says what the Vault is | body-medium | — | — |
| `card_enrol` | `Card` with `CardContentContainer` | Keeps everything about “Set up your Vault code” together as one subject | — | — | — |
| `hdg_enrol` | `Heading` | Names the “Set up your Vault code” panel, as `Card` has no title of its own | title-medium | — | — |
| `text_qr` | `Text` | Says what to do with the picture | body-medium | — | — |
| `img_qr` | `Image` (standard), `alt_text` empty | The theme has no picture component; the text above it and the key below it say the same | — | — | — |
| `text_key` | `Text` | The same key in letters, for an authenticator app on this device; `hide_text` is not used, as it must be typed over | body-medium | — | — |
| `btn_copy_key` | `Button` (outlined) | Outlined: copies the key into the app | — | — | `auth.setpw.key.copy.button.tooltip` |
| `txt_code` | `TextBox` (outlined), `type` tel | One line for “6-digit Vault code”, with the label and `error` state built in; the number keyboard comes up | — | — | `vault.code.tooltip` |
| `btn_confirm_enrol` | `Button` (filled) | Filled: “Confirm code” is the main action while setting up the code | — | — | `vault.enrol.confirm.button.tooltip` |
| `btn_open` | `Button` (filled) | Filled: “Open Vault” is the main action while the Vault is closed | — | — | `vault.open.button.tooltip` |
| `btn_reset` | `Button` (text) | Text button: “Lost your authenticator?” is a side action, kept quiet | — | — | `vault.reset.button.tooltip` |
| `btn_close` | `Button` (outlined) | Outlined: “Close Vault” ranks below the main action while open | — | — | `vault.close.button.tooltip` |
| `dg_entries` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `text_state` | `Text` with icon | A short state with a word and an icon; `icon_color` carries the status colour, which `Chip` has no property for | body-medium | — | — |
| `ibm_row` | `IconButtonMenu`, `label` `vault.row.menu` | Row actions | — | — | `vault.row.menu.tooltip` |
| `mnu_set` | `MenuItem` | Menu row “Enter key” acts on its own row only | — | — | `vault.row.set.tooltip` |
| `mnu_delete` | `MenuItem` | Menu row “Delete” acts on its own row only | — | — | `vault.row.delete.tooltip` |
| `dlg_value` | `Dialog`, modal form 480px, headline `vault.value.dialog.title` | Keeps the list in view | — | — | — |
| `txt_value` | `TextBox` (outlined) | `hide_text` hides the value | — | — | `vault.value.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `btn_cancel` | `Button` (outlined) | Outlined: closes without doing anything | — | — | `common.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `vault.delete.title` | Confirms a deletion and names what stops working | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: “Delete” is the main action of the dialog | — | — | `vault.row.delete.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `common.cancel.button.tooltip` |
| `text_message` | `Text`, `live` True | Error or state, with an icon | body-medium | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| entry rows | `vault` | `name`, `feature`, `updated_at`, `updated_by`, `entered_by`; never `value` |
| enrolled, locked, open | `vault_codes` | `enrolled_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `vault_status` | The set-up, closed or open view |
| Start setting up | `form_show` | `vault_start_enrolment` | The QR picture shows |
| Confirm code | `btn_confirm_enrol_click` | `vault_confirm_enrolment` | The Vault opens |
| Open | `btn_open_click`, `txt_code_pressed_enter` | `vault_open`, `vault_list` | Entries show, or the code is refused |
| Store a key | `btn_save_click` | `vault_save` | Stored; the field is cleared |
| Ask before deleting | `mnu_delete_click` | none | `dlg_confirm` opens and names what stops working |
| Delete a key | `btn_do_click` | `vault_delete` | Removed |
| Keep the key | `btn_do_cancel_click` | none | The dialog closes and nothing changes |
| Copy the key for the app | `btn_copy_key_click` | none | The key is copied and `auth.setpw.key.copied.message` shows |
| Close | `btn_close_click`, `form_hide` | `vault_close` | Closed |
| Reset code | `btn_reset_click` | `vault_request_code_reset` | An email is sent |
| Open the reset link | `form_show` | `vault_complete_code_reset` | The code is cleared; set up again |
| Enter or replace a key | `mnu_set_click` | none | The dialog opens for that key |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

Errors of this form:

- On `txt_code`: `wrong_code` `vault.code.error`; `no_enrolment_started` `vault.enrol.restart.error`, and the set-up starts again.
- In `text_message`: `locked` `vault.locked.message`; `vault_closed` `vault.closed.message`, and the closed view shows; `link_invalid` and `link_expired` `vault.reset.link.error`; `email_not_sent` `vault.reset.not_sent.error`.
- On `txt_value`: `value_refused` `vault.value.refused.error`.
- `not_enrolled` and `already_enrolled`: the view that fits the true state shows, with no message.
- In a `Snackbar`: `unknown_name` and `not_owner_entry` `common.action.refused.error`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:key` |
| Heading | `vault.empty.heading` |
| Body text | `vault.empty.body` |
| Primary action | `btn_close` |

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
| `vault.intro.body` | Keys for your outside services are kept here, encrypted. A saved key is never shown again. |
| `vault.enrol.title` | Set up your Vault code |
| `vault.enrol.qr.label` | Scan this with your authenticator app |
| `vault.code.tooltip` | The code your authenticator shows for the Vault. |
| `vault.code.label` | 6-digit Vault code |
| `vault.enrol.confirm.button.tooltip` | Finish setting up your code. |
| `vault.enrol.confirm.button` | Confirm code |
| `vault.open.button.tooltip` | Open for five minutes. |
| `vault.open.button` | Open Vault |
| `vault.reset.button.tooltip` | Get an email to set a new Vault code. |
| `vault.reset.button` | Lost your authenticator? |
| `vault.close.button.tooltip` | Close it now. |
| `vault.close.button` | Close Vault |
| `vault.grid.name.column` | Key |
| `vault.grid.state.column` | State |
| `vault.grid.feature.column` | Used for |
| `vault.grid.updated.column` | Last changed |
| `vault.grid.by.column` | Changed by |
| `vault.state.set` | Set |
| `vault.state.empty` | Not set |
| `vault.row.menu.tooltip` | Enter or delete this key. |
| `vault.row.menu` | Actions |
| `vault.row.set.tooltip` | Enter a new value. |
| `vault.row.set` | Enter key |
| `vault.row.replace` | Replace key |
| `vault.row.delete.tooltip` | Remove this key. |
| `vault.row.delete` | Delete |
| `vault.value.dialog.title` | Enter key |
| `vault.value.tooltip` | Paste the key. It is hidden. |
| `vault.value.label` | Value |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `vault.empty.heading` | No keys to enter |
| `vault.empty.body` | Nothing in your setup needs a key yet. |
| `vault.code.error` | That code was not accepted. Enter the code your app shows for the Vault now. |
| `vault.locked.message` | Locked after five wrong codes. Wait 15 minutes, then try again. |
| `vault.closed.message` | The Vault closed after five minutes. Open it again. |
| `vault.reset.sent.message` | Check your email. The link lasts 10 minutes. |
| `vault.reset.link.error` | This link has expired or was used. Choose Lost your authenticator? to get a new one. |
| `vault.value.refused.error` | This key was not accepted by the service. Copy it again from the service and paste it here. |
| `vault.delete.body` | Delete this key? {feature} stops working until you enter a new one. |
| `common.delete.button` | Delete |
| `help.process.vault_setup` | Set up and open the Vault |
| `help.process.vault_key` | Store a key |
| `auth.setpw.key.label` | Or type this key into your app: |
| `auth.setpw.key.copy.button` | Copy key |
| `auth.setpw.key.copy.button.tooltip` | Copy the key. |
| `auth.setpw.key.copied.message` | Key copied. |
| `vault.delete.title` | Delete key |
| `vault.enrol.restart.error` | The set-up started again. Scan the new picture. |
| `vault.reset.not_sent.error` | Email not sent. Try again. |
| `vault.feature.f_008` | Storage |
| `vault.feature.f_018` | Email |
| `vault.feature.f_022` | AI |
| `vault.feature.f_031` | Calendars |
| `vault.feature.f_032` | Payments |
| `vault.feature.f_046` | WhatsApp |
| `vault.feature.f_047` | SMS |
| `vault.feature.other` | Another part of the application |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.vault_setup` | `vault_open` |
| `help.process.vault_key` | `vault_store_key` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-05 | The whole of storing a key |
