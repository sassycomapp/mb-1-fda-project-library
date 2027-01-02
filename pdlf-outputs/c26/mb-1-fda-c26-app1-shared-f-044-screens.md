---
title: "shared-f-044-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-953b6d19"
type: record
aliases: ["mb-953b6d19"]
---
# shared-f-044 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## Page: ChatWidgetForm

Window texts follow the browser language when it is one of the five. It meets WCAG 2.2 AA: full keyboard use and new messages announced. The opening greeting is the business's own text.

A server-served page, not an Anvil form: it is built from these requirements as plain HTML, coloured from the saved palette, so it uses native HTML elements in place of theme components.

### 1. Form

| Item | Value |
|---|---|
| Page name | `webchat.ChatWidgetForm` |
| Purpose | The chat window visitors use on the business website, typing or speaking |
| Screen type and width | Modal form, 480px |
| Layout | None: a server-served page sits on no layout |
| Route | `/_/embed/chat` |

### 2. Elements

| Element | HTML element | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `txt_ai` | `<p>` | Says this is an AI assistant (f-044 rule 2) | body-small | — | — |
| `lnk_privacy` | `<a>` | Opens the published policy in a new tab, keeping the chat | — | — | `chat.privacy.tooltip` |
| `rp_messages` | `<ol role="log">` | New messages are read out by screen readers (WCAG 2.2 AA) | — | — | — |
| `txt_waiting` | `<p role="status">` | Read out when a person must reply | body-small | — | — |
| `txt_error` | `<p role="alert">` | Says what went wrong; read out by screen readers when it appears | body-small | — | — |
| `txt_message` | `<textarea>` | Several lines; Enter sends | — | — | `chat.message.tooltip` |
| `btn_send` | `<button type="submit">` | Sends on click or the Enter key | — | — | `chat.send.button.tooltip` |
| `card_details` | `<fieldset>` | Groups the short contact form under one label | — | — | — |
| `txt_name` | `<input type="text">` | One line of text | — | — | `chat.name.tooltip` |
| `txt_contact` | `<input type="text">` | Takes an email address or a phone number | — | — | `chat.contact.tooltip` |
| `btn_details` | `<button>` | Saves the contact details | — | — | `chat.details.button.tooltip` |
| `btn_skip` | `<button>`, styled as a link | A quieter choice than saving | — | — | `chat.skip.button.tooltip` |
| `btn_mic` | `<button>` with an icon and a text label | Reachable by keyboard and named for screen readers | — | — | `chat.mic.tooltip` |
| `dlg_voice` | `<dialog>` with a heading | The browser holds focus in it and closes it with Escape | — | — | — |
| `btn_voice_continue` | `<button>` | Accepts the voice notice and starts listening | — | — | `chat.voice.continue.tooltip` |
| `btn_voice_cancel` | `<button>` | Closes the notice without listening | — | — | `chat.voice.cancel.tooltip` |
| `sw_speak` | `<input type="checkbox" role="switch">` with a `<label>` | An on or off choice; the label names it | — | — | `chat.speak.tooltip` |
| `btn_play` | `<button>` | A click is what browsers need before playing sound | — | — | `chat.play.tooltip` |
| `lnk_help` | `<a>` | Opens the help video in a new tab; the theme's help menu cannot stand in a server-served page | — | — | `chat.help.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Open | `form_show` | `/_/api/webchat/start` | Greeting and earlier messages |
| Send | `btn_send_click` | `/_/api/webchat/send`, then `/_/api/webchat/poll` | Reply, or a team member will reply |
| Details | `btn_details_click` | `/_/api/webchat/details` | Contact and lead made |
| Speak | `btn_mic_click` | `/_/api/webchat/voice` | Text sent; reply read aloud |
| Play | `btn_play_click` | `/_/api/webchat/speak` | Reply heard |
| Watch the help video | `lnk_help_click` | none | The video opens in a new tab |
| Accept the voice notice | `btn_voice_continue_click` | none | The notice closes and listening starts |
| Refuse the voice notice | `btn_voice_cancel_click` | none | The notice closes; typing goes on |
| Continue without details | `btn_skip_click` | none | The form closes and the chat goes on |

Errors of this form:

- Under `txt_contact`: neither an email nor a phone number, `chat.contact.error`.
- When the limit for speech is reached, `chat.limit.message` in `txt_error`; while the chat is closed, `chat.unavailable.message` in `txt_error`, in place of the message box.
- When a message cannot be sent, `chat.send.error` shows in `txt_error` and the text stays in the box.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:chat` |
| Heading | `chat.empty.heading` |
| Body text | `chat.empty.body` |
| Primary action | `btn_send` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | all |
| SignedOut | all |

### 7. Text

| Phrase key | English text |
|---|---|
| `chat.ai.body` | You are talking to our AI assistant. |
| `chat.privacy.tooltip` | Read how we use your details. |
| `chat.privacy.link` | See our Privacy Policy |
| `chat.waiting.message` | A team member will reply shortly. |
| `chat.message.tooltip` | Type and send. |
| `chat.message.label` | Your message |
| `chat.send.button.tooltip` | Send your message. |
| `chat.send.button` | Send |
| `chat.name.tooltip` | So we know who you are. |
| `chat.name.label` | Your name |
| `chat.contact.tooltip` | So we can reply to you. |
| `chat.contact.label` | Email or phone |
| `chat.details.button.tooltip` | Save your contact details. |
| `chat.details.button` | Save details |
| `chat.skip.button.tooltip` | Continue without details. |
| `chat.skip.button` | Skip |
| `chat.mic.tooltip` | Speak instead of typing. |
| `chat.mic.button` | Speak |
| `chat.voice.body` | Your speech is turned into text by an AI service. No recording is kept. |
| `chat.voice.continue.tooltip` | Start speaking. |
| `chat.voice.continue` | Continue |
| `chat.speak.tooltip` | Hear replies read aloud. |
| `chat.speak.label` | Read replies aloud |
| `chat.play.tooltip` | Play this reply. |
| `chat.play.button` | Play |
| `chat.help.tooltip` | Watch a short video about this chat. |
| `chat.help.link` | Help |
| `chat.empty.heading` | How can we help? |
| `chat.empty.body` | Type your question below. |
| `chat.limit.message` | Please type your question instead. |
| `chat.unavailable.message` | Temporarily unavailable. |
| `help.process.chat` | Ask a question in the chat |
| `chat.voice.title` | Speak to the assistant |
| `chat.voice.cancel` | Not now |
| `chat.voice.cancel.tooltip` | Close and keep typing. |
| `chat.contact.error` | Enter an email address or a phone number. |
| `chat.send.error` | Not sent. Try again. |
| `chat.details.label` | Your details |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.chat` | `public_chat` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-10 | The chat |

## WebchatTab

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.WebchatTab` |
| Purpose | Switch the chat on and set how it looks and greets |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `webchat` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `sw_enabled` | `Switch`, `label` `webchat.enabled.label`, beside a `Text` | An on or off setting; the `Text` shows its name and the `label` gives it to screen readers | — | — | `webchat.enabled.tooltip` |
| `text_enabled_error` | `Text` with icon `mi:error`, `live` True | Says why the chat cannot be switched on; hidden until then | body-medium | — | — |
| `hdg_position` | `Heading` | Names the two choices below it, `webchat.position.title` | title-medium | — | — |
| `rg_position` | `RadioGroupPanel` with `RadioButton` | One of two | — | — | `webchat.position.tooltip` |
| `txt_greeting` | `TextArea` (outlined) | “Greeting” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `webchat.greeting.tooltip` |
| `txt_days` | `TextBox` (outlined) | One line for “Keep unnamed chats, days”, with the label and `error` state built in; `type` number gives the number keyboard | — | — | `webchat.days.tooltip` |
| `text_code` | `Text` | The line of code and listed domains | body-medium | — | — |
| `ibtn_copy` | `IconButton`, `label` `common.copy.button` | Copies the line | — | — | `webchat.copy.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| settings | `config` | `key`, `value` (`webchat_enabled`, `webchat_position`, `webchat_greeting`, `webchat_anonymous_days`) |
| code line | `config` | `key`, `value` (`allowed_origins`) |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_website_code`, `get_webchat_settings` | Current values |
| Save | `btn_save_click` | `save_webchat_settings` | Saved, or the refused setting |
| Copy the line | `ibtn_copy_click` | none | The line is copied; `common.copied.message` shows |

Errors of this form:

- `invalid_setting`: `webchat.invalid.error` on the field it names; on `sw_enabled` without a published Privacy Policy, `webchat.policy.error` in `text_enabled_error`, and the switch goes back to off.
- After a save a `Snackbar` shows `webchat.saved.message`.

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
| `webchat.enabled.tooltip` | Needs a published Privacy Policy. |
| `webchat.enabled.label` | Chat on my website |
| `webchat.position.tooltip` | Which corner it sits in. |
| `webchat.position.right` | Bottom right |
| `webchat.position.left` | Bottom left |
| `webchat.greeting.tooltip` | At most 200 characters, in your business language. |
| `webchat.greeting.label` | Greeting |
| `webchat.days.tooltip` | From 30 to 365. |
| `webchat.days.label` | Keep unnamed chats, days |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `webchat.invalid.error` | Check this setting. |
| `webchat.policy.error` | Publish your Privacy Policy first. |
| `webchat.saved.message` | Saved. |
| `help.process.webchat` | Set up website chat |
| `webchat.position.title` | Position on your website |
| `common.copy.button` | Copy |
| `webchat.copy.tooltip` | Copy the line for your website. |
| `common.copied.message` | Copied. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.webchat` | `settings_webchat` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The Webchat tab |
