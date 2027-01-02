---
title: "shared-f-020-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-f461e38c"
type: record
aliases: ["mb-f461e38c"]
---
# shared-f-020 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## Page: EnquiryForm

The form is off until a Privacy Policy is published, and shows "Temporarily unavailable" while public pages are closed. There is no marketing consent box: the product sends no marketing (D18).

A server-served page, not an Anvil form: it is built from these requirements as plain HTML, coloured from the saved palette, so it uses native HTML elements in place of theme components.

### 1. Form

| Item | Value |
|---|---|
| Page name | `capture.EnquiryForm` |
| Purpose | The enquiry form shown inside the business's own website |
| Screen type and width | Modal form, 480px |
| Layout | None: a server-served page sits on no layout |
| Route | `/_/embed/form` |

### 2. Elements

| Element | HTML element | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `txt_title` | `<h1>` | The one heading of the page | headline-large | — | — |
| `txt_name` | `<input type="text">` | One line of text; the browser fills in the name | — | — | `enquiry.name.tooltip` |
| `txt_email` | `<input type="email">` | Brings up the email keyboard and checks the shape of the address | — | — | `enquiry.email.tooltip` |
| `txt_phone` | `<input type="tel">` | Brings up the number keyboard | — | — | `enquiry.phone.tooltip` |
| `txt_message` | `<textarea>` | Several lines of text | — | — | `enquiry.message.tooltip` |
| `txt_trap` | `<input type="text">`, moved off screen | Spam trap (f-020 rule 4); hidden from people and screen readers | — | — | — |
| `lnk_privacy` | `<a>` | Opens the published policy in a new tab, keeping what was typed | — | — | `enquiry.privacy.tooltip` |
| `btn_send` | `<button type="submit">` | Sends on click or the Enter key | — | — | `enquiry.send.button.tooltip` |
| `txt_error` | `<p role="alert">` | Says what went wrong; read out by screen readers when it appears | body-medium | — | — |
| `lnk_help` | `<a>` | Opens the help video in a new tab; the theme's help menu cannot stand in a server-served page | — | — | `enquiry.help.tooltip` |
| `txt_done` | `<p role="status">` | Read out by screen readers when it appears | headline-small | — | — |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Send | `btn_send_click` | `submit_enquiry` | Thank-you shown; contact and lead made |
| Watch the help video | `lnk_help_click` | none | The video opens in a new tab |

Errors of this form:

- `invalid_field`: `enquiry.invalid.error` beside the field it names, tied to it with `aria-describedby`; with neither an email nor a phone number, `enquiry.contact.error`. The first field with an error takes the focus.
- `form_inactive` and `unavailable`: `enquiry.unavailable.message` in `txt_error` takes the place of the form.
- `rate_limited`: `enquiry.rate.error` in `txt_error`, above the button; everything typed stays.

### 5. Empty State

No empty state: the form asks for input and lists no data.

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
| `enquiry.title` | Send us an enquiry |
| `enquiry.name.tooltip` | Who you are. |
| `enquiry.name.label` | Your name |
| `enquiry.email.tooltip` | Give an email or a phone number. |
| `enquiry.email.label` | Email |
| `enquiry.phone.tooltip` | With country code. |
| `enquiry.phone.label` | Phone |
| `enquiry.message.tooltip` | Up to 1,000 characters. |
| `enquiry.message.label` | Message |
| `enquiry.privacy.tooltip` | Read how we use your details. |
| `enquiry.privacy.link` | See our Privacy Policy |
| `enquiry.send.button.tooltip` | Send your enquiry. |
| `enquiry.send.button` | Send |
| `enquiry.help.tooltip` | Watch a short video about this form. |
| `enquiry.help.link` | Help |
| `enquiry.done.message` | Thank you. We will reply soon. |
| `enquiry.unavailable.message` | Temporarily unavailable. |
| `enquiry.contact.error` | Give an email or a phone number. |
| `enquiry.invalid.error` | Check this field. |
| `help.process.enquiry` | Send an enquiry |
| `enquiry.rate.error` | Too many tries. Wait a while and try again. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.enquiry` | `public_enquiry` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-10 | The web form |

## ChannelsTab

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.ChannelsTab` |
| Purpose | Where enquiries come from: the website code and the state of each channel |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `channels` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_web` | `Card` with `CardContentContainer` | Keeps everything about “Web form” together as one subject | — | — | — |
| `hdg_web` | `Heading` | Names the “Web form” panel, as `Card` has no title of its own | title-medium | — | — |
| `text_code` | `Text` | The one line of code to paste | body-medium | — | — |
| `ibtn_copy` | `IconButton`, `label` `channels.copy.button` | Copies the line | — | — | `channels.copy.tooltip` |
| `txt_domains` | `TextArea` (outlined) | “Your website domains” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `channels.domains.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `card_states` | `Card` with `CardContentContainer` | Keeps everything about “Channels” together as one subject | — | — | — |
| `hdg_states` | `Heading` | Names the “Channels” panel, as `Card` has no title of its own | title-medium | — | — |
| `rp_channels` | `RepeatingPanel` (standard) of `ListItem` | Each channel with its state | — | — | — |
| `slot_whatsapp` | `settings.WhatsAppTab` | Shown inside this tab, for the Owner | — | — | — |
| `slot_sms` | `settings.SmsTab` | Shown inside this tab, for the Owner | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| code line | `config` | `key`, `value` (`allowed_origins`) |
| state | `channel_status` | `channel`, `status`, `detail`, `last_checked_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_website_code`, `get_channel_settings` | Line, domains and states |
| Save domains | `btn_save_click` | `save_allowed_origins` | Saved |
| Copy the line | `ibtn_copy_click` | none | The line is copied and confirmed |

Errors of this form:

- On `txt_domains`: `invalid_setting` `channels.domains.error`.
- After a save a `Snackbar` shows `channels.saved.message`; after a copy, `channels.copied.message`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:hub` |
| Heading | `channels.empty.heading` |
| Body text | `channels.empty.body` |
| Primary action | `ibtn_copy` |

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
| `channels.web.title` | Web form |
| `channels.copy.tooltip` | Copy the line. |
| `channels.copy.button` | Copy |
| `channels.domains.tooltip` | One per line. Only these may show the form. |
| `channels.domains.label` | Your website domains |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `channels.states.title` | Channels |
| `channel.email` | Email |
| `channel.webform` | Web form |
| `channel.webchat` | Website chat |
| `channel.whatsapp` | WhatsApp |
| `channel.sms` | SMS |
| `channel.state.unconfigured` | Not set up |
| `channel.state.connected` | Connected |
| `channel.state.disconnected` | Disconnected |
| `channels.empty.heading` | Nothing connected yet |
| `channels.empty.body` | Paste the line into your website to start. |
| `channels.copied.message` | Copied. |
| `help.process.channels` | Connect your channels |
| `channels.domains.error` | Enter one domain on each line, such as example.com. |
| `channels.saved.message` | Saved. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.channels` | `settings_channels` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The Channels tab |
