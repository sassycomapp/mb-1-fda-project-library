---
title: "shared-f-003-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-873de378"
type: record
aliases: ["mb-873de378"]
---
# shared-f-003 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## WizardForm

Every step shows its title, a short text, the button of its help video, and its own fields or the button to the page where it is done; section 10 sets them out step by step. On a page opened from a step, the Setup row of `layouts.AdminLayout` leads back. The legal step cannot be changed after it is confirmed.

### 1. Form

| Item | Value |
|---|---|
| Module path | `onboarding.WizardForm` |
| Purpose | Take the Owner through setup, one step at a time, until the business goes live |
| Screen type and width | Onboarding, 600px |
| Layout | `layouts.BlankLayout` |
| Route | `/setup` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `lpi_progress` | `LinearProgressIndicator` | Progress through the steps | — | — | — |
| `rp_steps` | `RepeatingPanel` (standard) of `ListItem` | Every step with its state; an earlier step can be opened | — | — | — |
| `li_step` | `ListItem`, `clickable` | One step with its state; a click opens an earlier step. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `wizard.step.tooltip` |
| `col_step` | `ColumnPanel` (standard) holding the step's own fields, or `btn_open_tab` | Each step belongs to its feature | — | mobile | — |
| `text_step_error` | `Text` with icon `mi:error`, `live` True | Says what the step still needs; hidden until then | body-medium | — | — |
| `text_live` | `Text`, `live` True | Says that the business is live, `wizard.live.message`, at the head of the finish screen | body-large | — | — |
| `btn_open_tab` | `Button` (outlined) | Outlined: “Open settings” ranks below the main action (on a step that sets a Settings value) | — | — | `wizard.open_tab.button.tooltip` |
| `btn_next` | `Button` (filled) | Filled: “Save and continue” is the main action | — | — | `wizard.next.button.tooltip` |
| `btn_back` | `Button` (text) | Text button: “Back” is a side action, kept quiet | — | — | `wizard.back.button.tooltip` |
| `btn_skip` | `Button` (text) | On steps that may be skipped | — | — | `wizard.skip.button.tooltip` |
| `btn_test` | `Button` (outlined) | Outlined: “Run a test enquiry” ranks below the main action on the finish screen | — | — | `wizard.test.button.tooltip` |
| `rp_finish` | `RepeatingPanel` (standard) of `ListItem` | Channel status, booking link, first draft, contact and follow-up state; one line each from `wizard.finish.*` | — | — | — |
| `btn_home` | `Button` (filled) | Filled: “Start work” is the main action of the finish screen | — | — | `wizard.home.button.tooltip` |
| `hdg_step` | `Heading` | Names the step in view, `wizard.step.*` | headline-small | — | — |
| `text_step` | `Text` | The short text of the step, `wizard.text.*` | body-medium | — | — |
| `btn_video` | `Button` (text) | Text button: “Watch” is a side action, kept quiet; plays the step's own help video | — | — | `wizard.video.button.tooltip` |
| `dd_language` | `DropdownMenu` (outlined) | Step `language`: one of the offered languages, picked in one field | — | — | `wizard.language.tooltip` |
| `dd_tone` | `DropdownMenu` (outlined) | Step `tone`: one of four tones, `wizard.tone.*`, picked in one field | — | — | `wizard.tone.tooltip` |
| `txt_signature` | `TextArea` (outlined) | Step `tone`: a signature can run to several lines | — | — | `wizard.signature.tooltip` |
| `txt_qualified` | `TextArea` (outlined) | Step `lead_rules`: the rule can run to several lines | — | — | `wizard.rules.qualified.tooltip` |
| `txt_urgent` | `TextArea` (outlined) | Step `lead_rules`: the rule can run to several lines | — | — | `wizard.rules.urgent.tooltip` |
| `txt_decline` | `TextArea` (outlined) | Step `lead_rules`: the rule can run to several lines | — | — | `wizard.rules.decline.tooltip` |
| `rg_mode` | `RadioGroupPanel` with `RadioButton` | Step `approval`: one of three, all visible, as on `settings.ApprovalTab` | — | — | `approval.mode.tooltip` |
| `text_pledge` | `Text` | Step `approval`: the one-to-one pledge, `approval.pledge.body` | body-medium | — | — |
| `cb_pledge` | `Checkbox` | Step `approval`: gives the pledge; never ticked in advance | — | — | `wizard.pledge.tooltip` |
| `text_statement` | `Text` | Step `legal`: the acknowledgement and the data governance statement, `ack.statement.body` | body-medium | — | — |
| `sw_legal` | `Switch`, `label` `wizard.legal.label`, beside a `Text` | Step `legal`: the one switch of f-026; off until the Owner turns it on | — | — | `wizard.legal.tooltip` |
| `btn_open_page` | `Button` (outlined) | Outlined: ranks below the main action; on a step that is done on a page outside Settings | — | — | `wizard.open_page.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| steps | `onboarding_steps` | `key`, `state`, `completed_at` |
| progress | `business_profile` | `onboarding_status`, `onboarding_completed_at` |
| `dd_language`, `dd_tone`, `txt_signature` | `business_profile` | `app_language`, `tone`, `signature` |
| `txt_qualified`, `txt_urgent`, `txt_decline` | `business_profile` | `lead_rules` |
| `cb_pledge` | `business_profile` | `one_to_one_pledge_at` |
| `rg_mode` | `config` | `key`, `value` (`approval_mode`) |
| `sw_legal` | `business_profile` | `legal_ack_accepted` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_wizard` | Steps and the first not done |
| Continue | `btn_next_click` | On the approval step `give_pledge`, on the legal step `acknowledge_legal`, each unless already given; then `complete_step` on every step, with the values of the step's own fields | Saved, or what is missing |
| Skip | `btn_skip_click` | `skip_step` | Marked skipped |
| Test enquiry | `btn_test_click` | `submit_enquiry` | The path shown |
| Back | `btn_back_click` | none | The step before shows |
| Open an earlier step | `li_step_click` | none | That step shows |
| Open a Settings tab | `btn_open_tab_click` | none | `settings.SettingsForm` opens at the step's tab, with "Return to setup" |
| Leave the setup | `btn_home_click` | none | The home screen of the team opens |
| Watch the step's video | `btn_video_click` | none | `components.VideoPlayer` opens with the video of the step in section 10 |
| Open the page of the step | `btn_open_page_click` | none | The page that section 10 names opens |

Errors of this form:

- In `text_step_error`: `check_failed` with the message of the step's feature, or `wizard.failed.error` where it gives none; `step_fixed` `wizard.fixed.error`. “Save and continue” with `cb_pledge` not ticked shows `wizard.pledge.error`, and with `sw_legal` off `wizard.legal.error`; neither calls the server. `already_given` and `already_acknowledged` count as done.
- In a `Snackbar`: `unknown_step` and `not_skippable` `common.action.refused.error`, and the steps load again.
- The test enquiry: `form_inactive` and `invalid_field` `wizard.test.error`.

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
| `wizard.title` | Set up your business |
| `wizard.step.tooltip` | Go to this step. |
| `wizard.step.language` | Language |
| `wizard.step.business_profile` | Your business |
| `wizard.step.ai_line` | AI key and spending limit |
| `wizard.step.tone` | Tone and signature |
| `wizard.step.services` | Services |
| `wizard.step.lead_rules` | Lead rules |
| `wizard.step.team` | Team and calendars |
| `wizard.step.channels` | Channels |
| `wizard.step.storage` | Storage |
| `wizard.step.approval` | Approval |
| `wizard.step.follow_up` | Follow-ups |
| `wizard.step.legal` | Legal |
| `wizard.step.website_code` | Website line |
| `wizard.step.contact_import` | Import contacts |
| `wizard.done` | Done |
| `wizard.skipped` | Skipped |
| `wizard.open` | To do |
| `wizard.next.button.tooltip` | Save this step and go on. |
| `wizard.next.button` | Save and continue |
| `wizard.back.button.tooltip` | Go to the step before. |
| `wizard.back.button` | Back |
| `wizard.skip.button.tooltip` | Do this later. |
| `wizard.skip.button` | Skip for now |
| `wizard.open_tab.button.tooltip` | Set this up in Settings, then return here. |
| `wizard.open_tab.button` | Open settings |
| `wizard.test.button.tooltip` | Try your web form end to end. |
| `wizard.test.button` | Run a test enquiry |
| `wizard.failed.error` | This step is not complete yet. |
| `wizard.return.button` | Return to setup |
| `wizard.live.message` | Your business is live. |
| `help.process.setup` | Set up your business |
| `wizard.fixed.error` | This step is confirmed and cannot be changed. |
| `wizard.test.error` | The test did not run. Check your web form in Settings, Channels. |
| `wizard.home.button` | Start work |
| `wizard.home.button.tooltip` | Open the screen that shows what needs you today. |
| `wizard.finish.channel` | Web form |
| `wizard.finish.channel.connected` | Connected |
| `wizard.finish.channel.failed` | Not connected |
| `wizard.finish.booking_link` | Your booking link |
| `wizard.finish.draft` | First reply draft |
| `wizard.finish.draft.ready` | Ready for you to read |
| `wizard.finish.contact` | Contact added |
| `wizard.finish.follow_up` | Follow-up |
| `wizard.finish.follow_up.planned` | Planned |
| `wizard.finish.follow_up.off` | Switched off |
| `wizard.finish.waiting` | Waiting |
| `wizard.finish.none` | Not yet |
| `wizard.video.button` | Watch |
| `wizard.video.button.tooltip` | See how this step is done. |
| `wizard.open_page.button` | Open the page |
| `wizard.open_page.button.tooltip` | Do this step on its own page, then come back. |
| `wizard.text.language` | Choose the language of your business. Your public pages and messages use it. |
| `wizard.text.business_profile` | Give your name, address and contact details. |
| `wizard.text.tone` | Choose how your replies sound and how they end. |
| `wizard.text.services` | Add what you offer, with a price it starts from. |
| `wizard.text.lead_rules` | Say which enquiries matter most to you. |
| `wizard.text.team` | Add the people who work with you and connect their calendars. |
| `wizard.text.channels` | Connect the ways customers reach you. |
| `wizard.text.storage` | We check that your storage works. Choose Save and continue. |
| `wizard.text.approval` | Choose how replies are sent, and give the pledge. |
| `wizard.text.follow_up` | Choose when a quiet enquiry is followed up. |
| `wizard.text.legal` | Read the statement and accept it. This cannot be changed later. |
| `wizard.text.website_code` | Put one line on your website to receive enquiries from it. |
| `wizard.text.contact_import` | Bring in the customers you already have. |
| `wizard.text.ai_line` | Add your AI key and a monthly limit. |
| `wizard.language.label` | Language |
| `wizard.language.tooltip` | The language of your business. |
| `wizard.tone.label` | Tone |
| `wizard.tone.tooltip` | How your replies sound. |
| `wizard.tone.warm` | Warm |
| `wizard.tone.formal` | Formal |
| `wizard.tone.concise` | Short and clear |
| `wizard.tone.technical` | Technical |
| `wizard.signature.label` | Signature |
| `wizard.signature.tooltip` | The lines that end every reply. |
| `wizard.rules.qualified.label` | A good enquiry |
| `wizard.rules.qualified.tooltip` | What makes an enquiry worth your time. |
| `wizard.rules.urgent.label` | An urgent enquiry |
| `wizard.rules.urgent.tooltip` | What needs an answer at once. |
| `wizard.rules.decline.label` | Politely decline |
| `wizard.rules.decline.tooltip` | What you do not take on. |
| `approval.mode.tooltip` | Choose how replies are sent. |
| `approval.mode.draft` | Draft only: you write or change every reply |
| `approval.mode.approve` | Approve before sending |
| `approval.mode.auto` | Send fixed, safe messages on their own |
| `approval.pledge.body` | The front desk is used only for one-to-one replies, never for bulk or unwanted messages. |
| `wizard.pledge.label` | I give this pledge |
| `wizard.pledge.tooltip` | Needed before replies can be sent. |
| `wizard.pledge.error` | Tick the pledge to continue. |
| `ack.statement.body` | Your business is responsible for its own policies and legal duties. Mybizz holds only what it needs to run your account; your business's data stays in your own system. |
| `wizard.legal.label` | I accept this statement |
| `wizard.legal.tooltip` | Needed before you go live. |
| `wizard.legal.error` | Accept the statement to continue. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.setup` | `wizard_overview` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-02 | The whole wizard |

### 10. Steps

| Step | Own fields | Page it opens | Help video |
|---|---|---|---|
| `language` | `dd_language` | — | `wizard_overview` |
| `business_profile` | — | `btn_open_tab`: tab `business_profile` | `settings_business_profile` |
| `tone` | `dd_tone`, `txt_signature` | — | `wizard_overview` |
| `services` | — | `btn_open_page`: `services.ServicesForm` | `services_add` |
| `lead_rules` | `txt_qualified`, `txt_urgent`, `txt_decline` | — | `wizard_overview` |
| `team` | — | `btn_open_page`: `settings.UsersForm` | `team_invite` |
| `channels` | — | `btn_open_tab`: tab `channels` | `settings_channels` |
| `storage` | None: `complete_step` makes the check | — | `wizard_overview` |
| `approval` | `rg_mode`, `text_pledge`, `cb_pledge` | — | `settings_approval` |
| `follow_up` | — | `btn_open_tab`: tab `approval` | `settings_follow_up` |
| `legal` | `text_statement`, `sw_legal` | — | `settings_legal_ack` |
| `website_code` | — | `btn_open_tab`: tab `channels` | `settings_channels` |
| `contact_import` | — | `btn_open_page`: `crm.ImportForm` | `contacts_import` |
| `ai_line` | — | `btn_open_tab`: tab `ai` | `settings_ai_key` |

## HoldingForm

The footer links the published policies (D14).

### 1. Form

| Item | Value |
|---|---|
| Module path | `public_pages.HoldingForm` |
| Purpose | What the public sees before the business goes live |
| Screen type and width | Public page, 900px |
| Layout | `layouts.CustomerLayout` |
| Route | `/` until setup is complete |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `hdg_name` | `Heading` | The business name | headline-small | — | — |
| `text_body` | `Text` | The holding message | body-medium | — | — |
| `btn_sign_in` | `Button` (text) | For the team | — | — | `holding.sign_in.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| business name | `business_profile` | `business_name` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_public_header` | The name |
| Sign in | `btn_sign_in_click` | none | `auth.LoginForm` opens |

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
| `holding.title` | Opening soon |
| `holding.body` | We are getting ready. Please come back soon. |
| `holding.sign_in.button.tooltip` | Sign in to finish setting up. |
| `holding.sign_in.button` | Team sign in |
| `help.process.holding` | Before your business opens |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.holding` | `public_holding` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-02 | Before go-live |
