---
title: "mb-1-fda-c26-app1-design-review-findings-5-extract"
doc-id: "mb-292d4c78"
updated: "2027-01-02"
type: record
aliases: ["mb-292d4c78"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: design review, the findings tables of f-026 to f-003 (part 5 of 5 of all findings tables)

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1265 to 1284. Findings of f-026

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-026-1 | `policies.PolicyListForm` | `dlg_confirm` | Deleting a draft asks first | High | Yes |
| f-026-2 | `policies.PolicyEditorForm` | `dlg_confirm` | Taking a page down warns that the web form and chat stop | High | Yes |
| f-026-3 | `public_pages.PolicyForm` | `hdg_title` | A policy that is not published shows a clear message | High | Yes: what the screen shows or does |
| f-026-4 | `settings.LegalPagesTab` | `dlg_confirm` | Deleting a draft asks first | High | Yes |
| — | `settings.LegalAckTab` | — | No finding of its own | — | — |
| f-026-5 | `policies.PolicyListForm` | `dlg_new` | The dialog has a headline and a button named for what it does | High | Yes |
| f-026-6 | `policies.PolicyListForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-026-7 | `policies.PolicyListForm` | `policies.name.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-026-8 | `policies.PolicyEditorForm` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-026-9 | `policies.PolicyEditorForm` | `sw_active` | The switch has its name for screen readers | High | Yes |
| f-026-10 | `policies.PolicyEditorForm` | `clause.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-026-11 | `settings.LegalPagesTab` | `dlg_new` | The dialog has a headline and a button named for what it does | High | Yes |
| f-026-12 | `settings.LegalPagesTab` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-026-13 | `settings.LegalPagesTab` | `policies.name.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-026-14 | `policies.PolicyListForm` | `text_state` | Draft or published is a text with an icon; a `Chip` is a button, and this one did nothing | High | Yes |
| f-026-15 | `settings.LegalPagesTab` | `text_state` | Draft or published is a text with an icon; a `Chip` is a button, and this one did nothing | High | Yes |
~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1326 to 1331. Findings of f-018

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-018-1 | `settings.EmailTab` | `dlg_confirm` | Going back to the standard wording asks first | High | Yes |
| f-018-2 | `settings.EmailTab` | `email.records.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1392 to 1402. Findings of f-022

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-022-1 | `settings.AiTab` | `dlg_vault` | The Vault code is asked for here, on the same screen | High | Yes |
| f-022-2 | `components.AssistButton` | `txt_result` | Each reason for no draft has its own message | High | Yes: what the screen shows or does |
| f-022-3 | `components.AssistButton` | `dlg_assist` | The dialog has a headline and a button named for what it does | High | Yes |
| f-022-4 | `components.AssistButton` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-022-5 | `settings.AiTab` | `text_paused` | The reason why AI is paused has its place, and is spoken | High | Yes |
| f-022-6 | `settings.AiTab` | `txt_ceiling` | The phone shows the number keyboard | Low | Yes |
| f-022-7 | `components.AssistButton` | `text_state` | The waiting message and the reasons for no draft have their place, and are spoken | High | Yes |
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1447 to 1454. Findings of f-043

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-043-1 | `knowledge.KnowledgeForm` | `dlg_confirm` | Taking an item out of use asks first | High | Yes |
| f-043-2 | `knowledge.KnowledgeForm` | `dlg_item` | The dialog has a headline and a button named for what it does | High | Yes |
| f-043-3 | `knowledge.KnowledgeForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-043-4 | `knowledge.KnowledgeForm` | `srch_items` | The titles found show while the search field is open; on a phone that field covers the list | Medium | Yes |
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1518 to 1532. Findings of f-048

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-048-1 | `inbox.InboxForm` | `rp_threads` | The newest shows first | Low | Yes |
| f-048-2 | `inbox.ThreadForm` | `btn_send_edit` | “Send my version” works only once the text is changed | Medium | Yes |
| f-048-3 | `inbox.ThreadForm` | `txt_draft` | When AI is paused, it says so | High | Yes: what the screen shows or does |
| f-048-4 | `inbox.ThreadForm` | `dlg_reason`, `dlg_faq` | The dialog has a headline and a button named for what it does | High | Yes |
| f-048-5 | `inbox.ThreadForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-048-6 | `inbox.ThreadForm` | `thread.too_long.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-048-7 | `inbox.ThreadForm` | `thread.faq.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
| f-048-8 | `inbox.InboxForm` | `text_flags` | Channel, urgency and waiting are a text with icons; a `Chip` is a button, and this one did nothing | High | Yes |
| f-048-9 | `inbox.InboxForm` | `btn_more` | The list loads 50 conversations at a time, with “Show more” | Medium | Yes |
| f-048-10 | `inbox.ThreadForm` | `li_reasons` | One line for each reason; the screen asked for marked words, which neither the data nor the component holds | High | Yes |
| f-048-11 | `inbox.ThreadForm` | `text_draft_state` | “There is no draft” has its place, and is spoken | High | Yes |
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1592 to 1603. Findings of f-049

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-049-1 | `queue.ActionQueueForm` | `ibm_snooze` | Two buttons did the same (“Later”); one is left | Medium | Yes |
| f-049-2 | `queue.ActionQueueForm` | `txt_note` | A rejection needs a reason | High | Yes: what the screen shows or does |
| f-049-3 | `settings.ApprovalTab` | `rg_mode` | Sending without approval cannot be chosen before the pledge is given | High | Yes |
| f-049-4 | `queue.ActionQueueForm` | `dlg_note` | The dialog has a headline and a button named for what it does | High | Yes |
| f-049-5 | `queue.ActionQueueForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-049-6 | `queue.ActionQueueForm` | `queue.until.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-049-7 | `queue.ActionQueueForm` | `text_priority` | Urgent or normal is a text with an icon; a `Chip` is a button, and this one did nothing | High | Yes |
| f-049-8 | `settings.ApprovalTab` | `txt_high`, `txt_delay`, `txt_attempts` | The phone shows the number keyboard | Low | Yes |
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1661 to 1668. Findings of f-020

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-020-1 | `capture.EnquiryForm` | `txt_email`, `txt_phone` | Errors show beside the field; what was typed stays | High | Yes: what the screen shows or does |
| f-020-2 | `settings.ChannelsTab` | `txt_domains` | A wrong website address is refused with an example | High | Yes: what the screen shows or does |
| f-020-3 | `capture.EnquiryForm` | `enquiry.rate.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
| f-020-4 | `capture.EnquiryForm` | `txt_error` | The messages for the whole form have their place, and are spoken | High | Yes |
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1730 to 1742. Findings of f-044

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-044-1 | `webchat.ChatWidgetForm` | `btn_voice_cancel` | The notice before speaking can be refused | High | Yes |
| f-044-2 | `webchat.ChatWidgetForm` | `txt_message` | A message that fails to send stays in the box | High | Yes: what the screen shows or does |
| f-044-3 | `settings.WebchatTab` | `ibtn_copy` | The line for the website can be copied here | Medium | Yes |
| f-044-4 | `webchat.ChatWidgetForm` | `chat.contact.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-044-5 | `settings.WebchatTab` | `sw_enabled` | The switch has its name for screen readers | High | Yes |
| f-044-6 | `webchat.ChatWidgetForm` | `txt_error` | A message that was not sent, a limit and a closed chat have their place, and are spoken | High | Yes |
| f-044-7 | `settings.WebchatTab` | `text_enabled_error` | The reason why the chat cannot be switched on has its place, and is spoken | High | Yes |
| f-044-8 | `settings.WebchatTab` | `hdg_position` | The two choices of position have their name above them | High | Yes |
| f-044-9 | `settings.WebchatTab` | `txt_days` | The phone shows the number keyboard | Low | Yes |
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1775 to 1780. Findings of f-045

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-045-1 | `settings.VoiceTab` | `sw_voice` | The switch has its name for screen readers | High | Yes |
| f-045-2 | `settings.VoiceTab` | `common.field.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
~~~~

### 10. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1818 to 1824. Findings of f-046

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-046-1 | `settings.WhatsAppTab` | `dlg_confirm` | Disconnecting asks first | High | Yes |
| f-046-2 | `settings.WhatsAppTab` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-046-3 | `settings.WhatsAppTab` | `whatsapp.not_available.error`, `whatsapp.not_connected.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
~~~~

### 11. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1863 to 1870. Findings of f-047

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-047-1 | `settings.SmsTab` | `dlg_confirm` | Disconnecting asks first | High | Yes |
| f-047-2 | `settings.SmsTab` | `dlg_vault` | The Vault code is asked for here, on the same screen | High | Yes |
| f-047-3 | `settings.SmsTab` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-047-4 | `settings.SmsTab` | `sms.not_connected.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
~~~~

### 12. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1931 to 1939. Findings of f-005

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-005-1 | `dashboard.DashboardForm` | `dp_start`, `dp_end` | The two dates show only for “Custom” | Low | Yes |
| f-005-2 | `analytics.AnalyticsForm` | `dp_end` | A wrong period is refused with a reason | High | Yes: what the screen shows or does |
| f-005-3 | `dashboard.DashboardForm` | Actions, Page load, period | The functions asked for at this point are named with the roles that may call them | High | Yes |
| f-005-4 | `analytics.AnalyticsForm` | `btn_cancel_report` | The secondary action is an outlined button, not a text button | High | Yes |
| f-005-5 | `dashboard.DashboardForm` | `text_change`, `plot_trend` | Each card shows the change in words and with an arrow, and the trend as a small line; no component was named for either | High | Yes |
~~~~

### 13. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1984 to 1991. Findings of f-007

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-007-1 | `help.HelpForm` | `fu_screenshot`, `btn_send` | A wrong screenshot or too many messages in a day is explained | High | Yes: what the screen shows or does |
| f-007-2 | `help.HelpForm` | `text_file_error`, `text_unavailable` | The messages on a refused screenshot and on unreadable messages have their place, and are spoken | High | Yes |
| f-007-3 | `help.HelpForm` | `li_ticket` | The whole row opens the message, in place of a small link inside it | High | Yes |
| f-007-4 | `help.HelpForm` | `btn_more` | Older messages can be loaded | Medium | Yes |
~~~~

### 14. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 2050 to 2060. Findings of f-008

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-008-1 | `settings.DataTab` | `btn_requests` | A button to “Data requests”, which nothing led to | High | Yes |
| f-008-2 | `settings.DataTab` | `btn_download` | An export that is not ready, or has ended, says so | High | Yes: what the screen shows or does |
| f-008-3 | `storage.ExitForm` | `lpi_export` | Shows that the export is running | High | Yes |
| f-008-4 | `settings.DataTab` | `data.range.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-008-5 | `storage.ExitForm` | `data.expired.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
| f-008-6 | `settings.DataTab` | `text_history_error` | The message that the storage cannot be reached has its place, and is spoken | High | Yes |
| f-008-7 | `settings.DataTab` | `data.fresh.message` | A text that nothing shows is gone; UI Standards section 8 item 10 gives that message | High | No |
~~~~

### 15. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 2104 to 2115. Findings of f-009

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-009-1 | `privacy.DataRequestsForm` | `dlg_extend` | “Extend deadline” had no place for the months and the reason; now it has | High | Yes |
| f-009-2 | `privacy.DataRequestsForm` | `dd_result` | Closing a request says done or refused | High | Yes |
| f-009-3 | `privacy.DataRequestsForm` | `dlg_request`, `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-009-4 | `privacy.DataRequestsForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-009-5 | `privacy.DataRequestsForm` | `sw_restrict` | The switch has its name for screen readers | High | Yes |
| f-009-6 | `privacy.DataRequestsForm` | `common.field.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-009-7 | `privacy.DataRequestsForm` | `btn_download` | The copy of a person's data has a button to download it; before, the link had no place | High | Yes |
| f-009-8 | `privacy.DataRequestsForm` | `privacy.fresh.message` | A text that nothing shows is gone; UI Standards section 8 item 10 gives that message | High | No |
~~~~

### 16. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 2165 to 2171. Findings of f-013

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-013-1 | `billing.PlanForm` | `btn_portal` | An account without a subscription shows no payment button | Medium | Yes |
| f-013-2 | `billing.SuspendedForm` | `btn_payment` | The payment button hides where there is no subscription | Medium | Yes |
| f-013-3 | `billing.SuspendedForm` | `plan.unavailable.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
~~~~

### 17. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 2224 to 2232. Findings of f-003

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-003-1 | `onboarding.WizardForm` | `btn_home` | The last screen has a button “Start work” | High | Yes |
| f-003-2 | `onboarding.WizardForm` | `text_step_error` | A step that is not complete says what it needs | High | Yes: what the screen shows or does |
| — | `public_pages.HoldingForm` | — | No finding of its own | — | — |
| f-003-3 | `onboarding.WizardForm` | `wizard.fixed.error`, `wizard.test.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
| f-003-4 | `onboarding.WizardForm` | `text_live` | “Your business is live” has its place on the last screen, and is spoken | High | Yes |
~~~~
