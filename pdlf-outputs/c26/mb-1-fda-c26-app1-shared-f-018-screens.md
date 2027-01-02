---
title: "shared-f-018-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-c6750d99"
type: record
aliases: ["mb-c6750d99"]
---
# shared-f-018 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## EmailTab

Where the product only forwards email, there is no choice of email mode and `set_email_mode` has no control here. “Set up records” and “Check again” show to the Owner only. The auto-reply is edited as a saved reply on `knowledge.KnowledgeForm`. The legal lines and links of each email are added by the system and are not shown for editing.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.EmailTab` |
| Purpose | The sending address, the address to forward enquiries to, and the wording of automatic emails |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `email` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_receive` | `Card` with `CardContentContainer` | Keeps everything about “Receiving enquiries” together as one subject | — | — | — |
| `hdg_receive` | `Heading` | Names the “Receiving enquiries” panel, as `Card` has no title of its own | title-medium | — | — |
| `hdg_inbound` | `Heading` | Shows the forwarding address | title-medium | — | — |
| `ibtn_copy` | `IconButton`, `label` `email.copy.button` | Copies the address | — | — | `email.copy.tooltip` |
| `text_forward` | `Text` | How to forward from your own mailbox | body-medium | — | — |
| `card_send` | `Card` with `CardContentContainer` | Keeps everything about “Sending” together as one subject | — | — | — |
| `hdg_send` | `Heading` | Names the “Sending” panel, as `Card` has no title of its own | title-medium | — | — |
| `li_from` | `ListItem` | The address your emails come from | — | — | — |
| `rp_records` | `RepeatingPanel` (standard) of `ListItem` | Each domain record with its state, as a word and icon | — | — | — |
| `btn_request` | `Button` (outlined) | Outlined: “Set up records” ranks below the main action (Owner only, shown with your own domain) | — | — | `email.records.button.tooltip` |
| `btn_check` | `Button` (text) | Text button: “Check again” is a side action, kept quiet (Owner only) | — | — | `email.check.button.tooltip` |
| `card_templates` | `Card` with `CardContentContainer` | Keeps everything about “Email wording” together as one subject | — | — | — |
| `hdg_templates` | `Heading` | Names the “Email wording” panel, as `Card` has no title of its own | title-medium | — | — |
| `dd_type` | `DropdownMenu` (outlined) | “Email”: one of the template types, picked in one field without taking screen space; only the types the product sends | — | — | `email.type.tooltip` |
| `dd_language` | `DropdownMenu` (outlined) | “Language”: one of five languages, picked in one field without taking screen space | — | — | `email.language.tooltip` |
| `txt_subject` | `TextBox` (outlined) | One line for “Subject”, with the label and `error` state built in | — | — | `email.subject.tooltip` |
| `txt_message` | `TextArea` (outlined) | “Message” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `email.message.tooltip` |
| `text_edited` | `Text` | Says whether the wording is yours or the standard one | body-small | — | — |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `btn_reset` | `Button` (text) | Text button: “Use standard” is a side action, kept quiet; shown while the wording is yours | — | — | `email.reset.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `email.reset.button` | Asks before your wording is lost | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: the main action of the dialog, named for what it does | — | — | `email.reset.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| inbound and sender | `email_config` | `inbound_address`, `default_from`, `reply_to`, `domain`, `dns_verified`, `dkim_verified`, `mail_from_verified`, `last_checked_at` |
| wording | `email_templates` | `template_type`, `language`, `subject`, `body_text`, `is_active` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_email_settings`, `get_templates` | Addresses, record states, wording |
| Set up records | `btn_request_click` | `request_domain_records` | Records written |
| Check again | `btn_check_click` | `check_domain_records` | States updated |
| Choose email or language | `dd_type_change`, `dd_language_change` | `get_templates` | The wording in use |
| Save | `btn_save_click` | `save_template` | Saved, or the unknown placeholder named |
| Ask before the standard wording | `btn_reset_click` | none | `dlg_confirm` opens |
| Use standard | `btn_do_click` | `reset_template` | Standard wording again |
| Keep your wording | `btn_do_cancel_click` | none | The dialog closes and nothing changes |
| Copy the address | `ibtn_copy_click` | none | The address is copied; `common.copied.message` shows |

Errors of this form:

- On the field that holds it: `unknown_placeholder` `email.placeholder.error`.
- In a `Snackbar`: `mgmt_unavailable` and `zone_unavailable` `email.records.error`.
- `invalid_mode` and `confirmation_needed` do not arise here: the tab always asks for the records of the mode in use, `forwarding` where the product only forwards.
- After a save a `Snackbar` shows `email.saved.message`.

### 5. Empty State

No empty state: the form asks for input and lists no data.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `email.receive.title` | Receiving enquiries |
| `email.copy.tooltip` | Copy this address. |
| `email.copy.button` | Copy |
| `email.forward.body` | In your own mailbox, forward enquiries to this address. |
| `email.send.title` | Sending |
| `email.record.ok` | Found |
| `email.record.missing` | Not found yet |
| `email.records.button.tooltip` | Write the records for your domain. |
| `email.records.button` | Set up records |
| `email.check.button.tooltip` | Look for the records now. |
| `email.check.button` | Check again |
| `email.templates.title` | Email wording |
| `email.type.tooltip` | Which automatic email. |
| `email.type.label` | Email |
| `email.language.tooltip` | Which language to edit. |
| `email.language.label` | Language |
| `email.subject.tooltip` | The subject line. |
| `email.subject.label` | Subject |
| `email.message.tooltip` | Plain text. You may use {first_name} and {business_name}. |
| `email.message.label` | Message |
| `email.edited` | Your wording |
| `email.standard` | Standard wording |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `email.reset.button.tooltip` | Go back to the standard wording. |
| `email.reset.button` | Use standard |
| `email.placeholder.error` | Only {first_name} and {business_name} can be used. |
| `email.saved.message` | Wording saved. |
| `email.type.confirmation` | Booking confirmation |
| `email.type.reminder` | Booking reminder |
| `email.type.welcome` | Welcome |
| `email.type.review_request` | Review request |
| `email.type.quote` | Quote |
| `email.type.invoice` | Invoice |
| `email.type.receipt` | Receipt |
| `email.type.order_update` | Order update |
| `help.process.email_forward` | Forward your enquiries |
| `help.process.email_templates` | Change the wording of emails |
| `email.reset.body` | Replace your wording with the standard wording? Your wording is lost. |
| `email.records.error` | The records could not be written just now. Try again in a few minutes. |
| `common.copied.message` | Copied. |
| `common.cancel.button` | Cancel |
| `common.cancel.button.tooltip` | Close without saving. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.email_forward` | `settings_email_forwarding` |
| `help.process.email_templates` | `settings_email_templates` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The Email tab |
