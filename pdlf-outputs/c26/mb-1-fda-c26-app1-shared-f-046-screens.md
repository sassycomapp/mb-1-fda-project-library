---
title: "shared-f-046-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-7aa23ea2"
type: record
aliases: ["mb-7aa23ea2"]
---
# shared-f-046 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## WhatsAppTab

Shown inside `settings.ChannelsTab`, only while `whatsapp_available` is on.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.WhatsAppTab` |
| Purpose | Connect the business's own WhatsApp number and watch its templates |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `channels` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_wa` | `Card` with `CardContentContainer` | Keeps everything about “WhatsApp” together as one subject | — | — | — |
| `hdg_wa` | `Heading` | Names the “WhatsApp” panel, as `Card` has no title of its own | title-medium | — | — |
| `li_number` | `ListItem` | The connected number and its state | — | — | — |
| `text_cost` | `Text` | Who pays Meta, and the payment method reminder | body-medium | — | — |
| `btn_connect` | `Button` (outlined) | Outlined: “Connect number” ranks below the one main action of the Channels tab that holds this form (while not connected) | — | — | `whatsapp.connect.button.tooltip` |
| `btn_test` | `Button` (outlined) | Outlined: “Send test” ranks below the main action | — | — | `whatsapp.test.button.tooltip` |
| `btn_disconnect` | `Button` (text) | Text button: “Disconnect” is a side action, kept quiet (destructive) | — | — | `whatsapp.disconnect.button.tooltip` |
| `dg_templates` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table; the message is `whatsapp.template.*` and the status `whatsapp.state.*` | — | mobile | — |
| `btn_resubmit` | `Button` (text) | Text button: a side action on a rejected or paused template | — | — | `whatsapp.resubmit.tooltip` |
| `dlg_confirm` | `Dialog`, headline `whatsapp.disconnect.button` | Confirms disconnecting | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: the main action of the dialog, named for what it does | — | — | `whatsapp.disconnect.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| state | `channel_status` | `channel`, `status`, `detail`, `last_checked_at` |
| templates | `whatsapp_templates` | `template_key`, `language`, `status`, `status_reason` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_whatsapp_settings` | State and templates |
| Connect | `btn_connect_click` | `start_whatsapp_connect`, then `connect_whatsapp` | Meta's sign-up opens; connected |
| Test | `btn_test_click` | `send_whatsapp_test` | Sent |
| Ask before disconnecting | `btn_disconnect_click` | none | `dlg_confirm` opens |
| Disconnect | `btn_do_click` | `disconnect_whatsapp` | Disconnected |
| Stay connected | `btn_do_cancel_click` | none | The dialog closes and nothing changes |
| Send again | `btn_resubmit_click` | `resubmit_template` | Submitted |

Errors of this form:

- In a `Snackbar`: `connect_failed` `whatsapp.failed.error`, `not_available` `whatsapp.not_available.error`, `not_connected` `whatsapp.not_connected.error`; after a test `whatsapp.sent.message`.
- After `not_connected` the state loads again, and only “Connect number” shows.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:chat` |
| Heading | `whatsapp.empty.heading` |
| Body text | `whatsapp.empty.body` |
| Primary action | `btn_connect` |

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
| `whatsapp.title` | WhatsApp |
| `channel.state.unconfigured` | Not set up |
| `channel.state.connected` | Connected |
| `channel.state.disconnected` | Disconnected |
| `whatsapp.cost.body` | Meta bills you directly. Add a payment method to your WhatsApp Business account. |
| `whatsapp.connect.button.tooltip` | Sign in with Meta to connect your number. |
| `whatsapp.connect.button` | Connect number |
| `whatsapp.test.button.tooltip` | Send a test message to you. |
| `whatsapp.test.button` | Send test |
| `whatsapp.disconnect.button.tooltip` | Stop using this number. |
| `whatsapp.disconnect.button` | Disconnect |
| `whatsapp.grid.template.column` | Message |
| `whatsapp.grid.language.column` | Language |
| `whatsapp.grid.status.column` | Status |
| `whatsapp.resubmit.tooltip` | Send it to Meta again. |
| `whatsapp.resubmit.button` | Send again |
| `whatsapp.empty.heading` | No number connected |
| `whatsapp.empty.body` | Connect your own number to take enquiries. |
| `whatsapp.failed.error` | Could not connect. Try again. |
| `whatsapp.disconnect.body` | Disconnect this number? No more messages are sent. |
| `whatsapp.sent.message` | Test sent. |
| `help.process.whatsapp` | Connect WhatsApp |
| `whatsapp.not_available.error` | WhatsApp cannot be connected just now. |
| `whatsapp.not_connected.error` | No number is connected. Connect it first. |
| `common.cancel.button` | Cancel |
| `common.cancel.button.tooltip` | Close without saving. |
| `whatsapp.template.reply_waiting` | A reply is waiting |
| `whatsapp.template.enquiry_follow_up` | Enquiry follow-up |
| `whatsapp.template.booking_confirmation` | Booking confirmation |
| `whatsapp.template.booking_reminder` | Booking reminder |
| `whatsapp.state.pending` | Waiting for Meta |
| `whatsapp.state.approved` | Approved |
| `whatsapp.state.rejected` | Refused by Meta |
| `whatsapp.state.paused` | Paused by Meta |
| `whatsapp.state.disabled` | Switched off by Meta |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.whatsapp` | `settings_whatsapp` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-02 | The wizard's channels step |
| UF-04 | The Channels tab |
