---
title: "mb-1-fda-c23-app1-task-04-screens-ai-email-extract"
doc-id: "mb-12bbc157"
updated: "2027-01-01"
type: record
aliases: ["mb-12bbc157"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 04: the screen requirements of f-022 (AiTab, AssistButton) and f-018 (EmailTab)

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-022\screens.md` > shared-f-022 — Screens

Lines 9 to 231. f-022, two forms

~~~~
# shared-f-022 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## AiTab

The key is held in the Vault. While AI is paused the tab says why (limit reached, or key problem). Saving a key is a Vault write, so it asks for the Vault code first.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.AiTab` |
| Purpose | The client's own AI key, model level, spending limit and usage |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `ai` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_key` | `Card` with `CardContentContainer` | Keeps everything about “Your AI key” together as one subject | — | — | — |
| `hdg_key` | `Heading` | Names the “Your AI key” panel, as `Card` has no title of its own | title-medium | — | — |
| `text_privacy` | `Text` | The instruction to set before testing | body-medium | — | — |
| `txt_key` | `TextBox` (outlined) | `hide_text` keeps “OpenRouter key” unreadable on screen | — | — | `ai.key.tooltip` |
| `btn_test` | `Button` (outlined) | Outlined: “Test key” ranks below the main action | — | — | `ai.test.button.tooltip` |
| `dd_preset` | `DropdownMenu` (outlined) | “Level”: one of three presets, picked in one field without taking screen space | — | — | `ai.preset.tooltip` |
| `txt_ceiling` | `TextBox` (outlined) | One line for “Monthly limit, US dollars”, with the label and `error` state built in | — | — | `ai.ceiling.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `card_usage` | `Card` with `CardContentContainer` | Keeps everything about “Use this month” together as one subject | — | — | — |
| `hdg_usage` | `Heading` | Names the “Use this month” panel, as `Card` has no title of its own | title-medium | — | — |
| `li_spend` | `ListItem` | Estimated spend against the limit | — | — | — |
| `lpi_spend` | `LinearProgressIndicator` | Spend as part of the limit | — | — | — |
| `dd_month` | `DropdownMenu` (outlined) | “Month”: one of the months held, picked in one field without taking screen space | — | — | `ai.month.tooltip` |
| `dg_usage` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| level and limit | `config` | `key`, `value` (`ai_preset`, `ai_monthly_ceiling`, `ai_fallback`) |
| usage | `ai_usage` | `purpose`, `model`, `outcome`, `cost`, `created_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_ai_settings`, `get_ai_usage` | Settings and this month |
| Save | `btn_save_click` | `vault_save` for a new key, `save_ai_settings` | Saved |
| Test | `btn_test_click` | `test_ai_key` | Works, or the reason it does not |
| Choose month | `dd_month_change` | `get_ai_usage` | That month |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:auto_awesome` |
| Heading | `ai.empty.heading` |
| Body text | `ai.empty.body` |
| Primary action | `btn_test` |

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
| `ai.key.title` | Your AI key |
| `ai.zdr.body` | In your OpenRouter account, set privacy to "ZDR only", for Google and for other models, before you test the key. |
| `ai.key.tooltip` | Stored encrypted; never shown again. |
| `ai.key.label` | OpenRouter key |
| `ai.test.button.tooltip` | Send one small test request. |
| `ai.test.button` | Test key |
| `ai.preset.tooltip` | Faster and cheaper, or better. |
| `ai.preset.label` | Level |
| `ai.ceiling.tooltip` | AI stops at this amount. OpenRouter bills in US dollars. |
| `ai.ceiling.label` | Monthly limit, US dollars |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `ai.usage.title` | Use this month |
| `ai.month.tooltip` | Which month to show. |
| `ai.month.label` | Month |
| `ai.grid.purpose.column` | Used for |
| `ai.grid.model.column` | Model |
| `ai.grid.outcome.column` | Result |
| `ai.grid.cost.column` | Estimated cost, US$ |
| `ai.empty.heading` | No AI use yet |
| `ai.empty.body` | Add and test your key to start. |
| `ai.paused.ceiling.message` | AI is paused: this month's limit is reached. |
| `ai.paused.error.message` | AI is paused: check your key and test it. |
| `ai.key.error` | That key did not work. |
| `ai.saved.message` | Saved. |
| `ai.preset.fast` | Fast |
| `ai.preset.balanced` | Balanced |
| `ai.preset.premium` | Premium |
| `help.process.ai_key` | Add your AI key |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.ai_key` | `settings_ai_key` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-02 | The wizard's AI step sets the same |
| UF-04 | The AI tab |

## AssistButton

Away from its own page an assist offers copy only. Only the assists the product's features register are offered.

### 1. Form

| Item | Value |
|---|---|
| Module path | `components.AssistButton` |
| Purpose | One button that opens the AI helper over the page |
| Screen type and width | Modal detail, 640px |
| Layout | A component placed on pages that have an assist |
| Route | None: a component |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `ibtn_assist` | `IconButton` | A small control beside the field or page title | — | — | `assist.open.tooltip` |
| `dlg_assist` | `Dialog` | A floating panel that keeps the page visible | — | — | — |
| `dd_assist` | `DropdownMenu` (outlined) | “Help with”: one of the assists the role allows, picked in one field without taking screen space | — | — | `assist.kind.tooltip` |
| `txt_hint` | `TextArea` (outlined) | “A few words from you” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `assist.hint.tooltip` |
| `btn_run` | `Button` (filled) | Filled: “Write” is the main action | — | — | `assist.run.button.tooltip` |
| `lpi_wait` | `LinearProgressIndicator` | Shows the request is working or waiting | — | — | — |
| `txt_result` | `TextArea` (outlined) | The draft must be editable | — | — | `assist.result.tooltip` |
| `btn_insert` | `Button` (outlined) | Outlined: “Insert” ranks below the main action | — | — | `assist.insert.button.tooltip` |
| `btn_replace` | `Button` (outlined) | Outlined: “Replace” ranks below the main action | — | — | `assist.replace.button.tooltip` |
| `btn_append` | `Button` (outlined) | Outlined: “Add to end” ranks below the main action | — | — | `assist.append.button.tooltip` |
| `ibtn_copy` | `IconButton` | Copies in one tap | — | — | `assist.copy.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Open | `ibtn_assist_click` | `list_assists` | The page's assist chosen |
| Write | `btn_run_click` | `run_assist` | A draft, or why not |
| Use the draft | `btn_insert_click`, `btn_replace_click`, `btn_append_click` | none | Raises the component's `x-` event for the page; nothing is saved until the page saves |
| Copy the draft | `ibtn_copy_click` | none | The draft is copied |
| Cancel | `btn_cancel_click` | none | The panel closes and the page is unchanged |

### 5. Empty State

No empty state: the form asks for input and lists no data.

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
| `assist.open.tooltip` | Get help writing with AI. |
| `assist.open.button` | AI helper |
| `assist.title` | AI helper |
| `assist.kind.tooltip` | What the helper should do. |
| `assist.kind.label` | Help with |
| `assist.hint.tooltip` | Anything it should include. |
| `assist.hint.label` | A few words from you |
| `assist.run.button.tooltip` | Ask the AI for a draft. |
| `assist.run.button` | Write |
| `assist.result.tooltip` | Change it before you use it. |
| `assist.result.label` | Draft |
| `assist.insert.button.tooltip` | Put it where the cursor is. |
| `assist.insert.button` | Insert |
| `assist.replace.button.tooltip` | Replace the field's text. |
| `assist.replace.button` | Replace |
| `assist.append.button.tooltip` | Add after the field's text. |
| `assist.append.button` | Add to end |
| `assist.copy.tooltip` | Copy the draft. |
| `assist.copy.button` | Copy |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `assist.paused.message` | AI is paused. Everything else works as before. |
| `assist.waiting.message` | Waiting a moment… |
| `assist.failed.message` | The AI could not answer. Nothing was changed. |
| `assist.needs_record.message` | Choose the customer or record first. |
| `assist.not_enough.message` | There is not enough history yet. |
| `help.process.assist` | Use the AI helper |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.assist` | `ai_helper` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | Drafting while working |
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-018\screens.md` > shared-f-018 — Screens

Lines 9 to 140. f-018, one form

~~~~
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
| `ibtn_copy` | `IconButton` | Copies the address | — | — | `email.copy.tooltip` |
| `text_forward` | `Text` | How to forward from your own mailbox | body-medium | — | — |
| `card_send` | `Card` with `CardContentContainer` | Keeps everything about “Sending” together as one subject | — | — | — |
| `hdg_send` | `Heading` | Names the “Sending” panel, as `Card` has no title of its own | title-medium | — | — |
| `li_from` | `ListItem` | The address your emails come from | — | — | — |
| `rp_records` | `RepeatingPanel` (standard) of `ListItem` | Each domain record with its state, as a word and icon | — | — | — |
| `btn_request` | `Button` (outlined) | Outlined: “Set up records” ranks below the main action (Owner only, shown with your own domain) | — | — | `email.records.button.tooltip` |
| `btn_check` | `Button` (text) | Text button: “Check again” is a side action, kept quiet (Owner only) | — | — | `email.check.button.tooltip` |
| `card_templates` | `Card` with `CardContentContainer` | Keeps everything about “Email wording” together as one subject | — | — | — |
| `hdg_templates` | `Heading` | Names the “Email wording” panel, as `Card` has no title of its own | title-medium | — | — |
| `dd_type` | `DropdownMenu` (outlined) | “Email”: one of the template types, picked in one field without taking screen space | — | — | `email.type.tooltip` |
| `dd_language` | `DropdownMenu` (outlined) | “Language”: one of five languages, picked in one field without taking screen space | — | — | `email.language.tooltip` |
| `txt_subject` | `TextBox` (outlined) | One line for “Subject”, with the label and `error` state built in | — | — | `email.subject.tooltip` |
| `txt_message` | `TextArea` (outlined) | “Message” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `email.message.tooltip` |
| `text_edited` | `Text` | Says whether the wording is yours or the standard one | body-small | — | — |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `btn_reset` | `Button` (text) | Text button: “Use standard” is a side action, kept quiet | — | — | `email.reset.button.tooltip` |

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
| Use standard | `btn_reset_click` | `reset_template` | Standard wording again |
| Copy the address | `ibtn_copy_click` | none | The address is copied |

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

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.email_forward` | `settings_email_forwarding` |
| `help.process.email_templates` | `settings_email_templates` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The Email tab |
~~~~
