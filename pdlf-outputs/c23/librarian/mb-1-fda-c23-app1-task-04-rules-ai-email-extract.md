---
title: "mb-1-fda-c23-app1-task-04-rules-ai-email-extract"
doc-id: "mb-81b9cd29"
updated: "2027-01-01"
type: record
aliases: ["mb-81b9cd29"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 04: what f-022 and f-018 ask of their screens in Mybizz-FDA

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-022\scope.md` > f-022.1 On Mybizz's keys

Lines 63 to 64. The one helper button and assists

~~~~
7. The AI helper is one button on every page where an assist applies. It opens a floating panel over the page, with the assist that fits the page already chosen; the result can be edited, copied, inserted or discarded.
8. Each feature registers its own assists. The assists are those of f-022.8 to f-022.25 and f-022.30; each product offers those the register gives it.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-022\scope.md` > f-022.2 On the client's own key

Lines 71 to 74. The client key, preset, ceiling, usage page

~~~~
12. A Mybizz-FDA client brings its own OpenRouter key, held in the Vault (f-002) and tested in the wizard (f-003); these calls never pass through Mgmt, and every call asks OpenRouter for providers that collect no data and keep none (zero data retention).
13. The Owner chooses a preset, Fast, Balanced (default) or Premium, which Mybizz maps to models at each release.
14. The Owner sets a monthly spending ceiling in US dollars, as OpenRouter bills. Each call's cost is read from OpenRouter and added to the month's total. At the ceiling, and when the key fails, the credit runs out or the AI keeps failing, no AI call is made: each enquiry waits in the action queue for a team member to write and send the reply, and a high-priority item says why (f-049).
15. A usage page shows each month's calls by purpose, model, outcome and estimated spend.
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-022\scope.md` > Every part

Lines 79 to 79. A failed AI call

~~~~
17. A failed AI call shows that the AI could not answer, leaves the user's work untouched, and is recorded with its reason; the dashboard shows successes and failures (f-005).
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-022\scope.md` > The AI helper (f-022.3 to f-022.7)

Lines 84 to 88. The AI helper

~~~~
19. The AI helper serves every product. The floating panel keeps the page underneath visible, so the team member never leaves the page. In Mybizz-FDA it runs on the client's own key: rules 7, 8, 10 and 12 to 15 apply to it.
20. The assist menu lists every assist the product has and the user's role allows. The team member can switch to any of them; an assist that needs a record (a customer, a quote, an invoice) asks for it when the page does not supply it.
21. The assist that fits the page is chosen when the helper opens: the invoice message generator on an invoice, the bio/profile writer on the business profile.
22. One tap copies the result.
23. The team member can edit the result, then insert it, replace the field's text with it, or append it to the field's text. Cancel changes nothing.
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-022\specification.md` > 1.2 The AI helper and assists

Lines 25 to 27. Assists, their pages, the draft and its use

~~~~
1. `register_assist(key, feature, label, host_pages, inputs, prompt_template, output_check, save_target)` is called by each feature at start-up. The assists and their features are: `bio` (f-004), `service_description` (f-031), `faq` (f-043), `quote_text` (f-017), `blog_draft` and `social_captions` (f-030), `email_reply` (f-018 team inbox, f-048), `invoice_message` (f-032), `terms_explained` (f-026), `customer_sentiment` (f-016), `booking_insights` and `availability_insights` (f-031), `website_text` (f-027, f-028), `product_description` (f-038).
2. The helper button sits on each page in an assist's `host_pages`; the panel opens over the page with that page's assist chosen, and lists the other assists as in 1.5 step 3.
3. `run_assist(key, inputs, context_ids)` composes the prompt from the template, the page's context and the inputs, calls `ai_request` with `audience` `team`, checks the output, and returns it; the user then edits it and chooses insert, replace, append, copy or cancel. `save_target` names the field an insert fills; nothing is saved until the host page saves.
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-022\specification.md` > 1.2 The AI helper and assists

Lines 31 to 32. Paused and demo limit messages

~~~~
6. When the gateway returns `capped`, the helper shows that AI is paused until the first day of next month, or in a demo that today's demo AI limit is reached; the page works as before.
7. In demo mode each call first passes `check_rate("ai_demo:" + user_id, 20, 1 day)` (f-009); at the limit the helper shows that today's demo AI limit is reached (f-014).
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-022\specification.md` > 1.3 The client's own key (f-022.2)

Lines 36 to 42. Key, ZDR, spend, fallback, usage

~~~~
1. Settings → AI (f-004 `ai`) holds the key (in the Vault), the preset (`ai_preset`) and the ceiling (`ai_monthly_ceiling`); `test_ai_key` sends one small request and shows the result (f-003 `ai_line`). The wizard step and Settings → AI tell the Owner to set the OpenRouter account's privacy setting to "ZDR only", for Google and for other models, before the key is tested; no request can set it.
2. The month's spend is the sum of the month's `ai_usage.cost`; each call reads its cost from OpenRouter's usage data for the generation.
3. The fallback: no AI call is made, and each enquiry waits in the action queue for a team member to write and send the reply (f-049). It starts:
   - when the month's spend reaches the ceiling (`ai_request` returns `capped`), with one high-priority `ai_ceiling_reached` item; it ends on the first day of the next month, when the first AI request or hourly run of that month clears it, or when the Owner raises the ceiling;
   - when OpenRouter answers 401 (key invalid or expired), 402 (no credit) or 403 with `limit_source` `openrouter_key_limit` (the key's own limit spent), or after 3 `provider_error` results in a row, with one high-priority `ai_error` item naming the cause; it ends when `test_ai_key` succeeds after the Owner's fix.
   `config.ai_fallback` (f-004) holds `none`, `ceiling` or `error` while the fallback lasts.
4. The usage page lists the month's calls by purpose, model and outcome with the estimated spend, against the ceiling.
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-022\specification.md` > 1.5 The assists of f-022.8 to f-022.18 and f-022.30

Lines 50 to 52. The four assists of Mybizz-FDA

~~~~
1. Each part and its key: f-022.8 `bio`; f-022.9 `service_description`; f-022.10 `faq`; f-022.11 `quote_text`; f-022.12 `blog_draft`; f-022.13 `email_reply`; f-022.14 `invoice_message`; f-022.15 `terms_explained`; f-022.16 `customer_sentiment`; f-022.17 `booking_insights`; f-022.18 `availability_insights`; f-022.30 `product_description` (f-038). A product registers only the assists the register gives it, so Mybizz-FDA registers `bio`, `service_description`, `faq` and `terms_explained`.
2. In Mybizz-FDA `run_assist` calls OpenRouter as in 1.1 step 3. When `config.ai_fallback` is not `none`, the helper says why AI is paused and the page works as before.
3. `list_assists(page)` returns every assist the product has and the user's role allows, the page's own assists first and the first of them chosen. An assist without its record returns `needs_record`, and the helper asks for the record. Away from its host page an assist offers copy only, because the page has no field for it.
~~~~

### 9. `C:\dev\project-library-global\shared-features\shared-f-022\specification.md` > 2. Server functions

Lines 74 to 80. Server functions

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_assists` | Team member | Page | The page's assists | — |
| `first_website_text` | Owner | — | Unpublished page texts | `not_allowed`, `needs_profile`, `capped`, `ai_failed` |
| `run_assist` | Team member, by the assist's feature roles | Key, inputs, context ids | Text | `not_allowed`, `needs_record`, `not_enough_data`, `capped`, `rate_limited`, `restricted`, `ai_failed` |
| `get_ai_settings`, `save_ai_settings`, `test_ai_key` | Owner (f-022.2) | Preset, ceiling | Settings, test result | `not_allowed`, `key_invalid` |
| `get_ai_usage` | Owner | Month | Calls and spend | `not_allowed` |
~~~~

### 10. `C:\dev\project-library-global\shared-features\shared-f-022\specification.md` > 5. Security

Lines 103 to 103. The key only in the Vault

~~~~
- No Mybizz AI key in a client instance; the client's key only in the Vault.
~~~~

### 11. `C:\dev\project-library-global\shared-features\shared-f-018\scope.md` > Rules

Lines 29 to 31. Mybizz-FDA uses forwarding only

~~~~
3. The client chooses the email mode in the wizard (f-003) and may change it in Settings → Email: forwarding (f-018.1) or domain mailboxes (f-018.3). Mybizz-FDA uses forwarding only.
4. Every endpoint that receives a notification from Amazon checks its signature and that it comes from the client's own topic before acting.

~~~~

### 12. `C:\dev\project-library-global\shared-features\shared-f-018\scope.md` > f-018.1 Forwarding

Lines 34 to 34. The inbound address

~~~~
5. Each instance has one inbound address, `{instance-name}@in.{product}.mybizz.live`, where `{product}` is `fda`, `subs`, `cs` or `ecom`; a client in a later AWS account has `in{n}.` in place of `in.` (specification 1.1 step 1). The client keeps its own mailbox and forwards enquiries to that address.
~~~~

### 13. `C:\dev\project-library-global\shared-features\shared-f-018\scope.md` > f-018.2 Sending

Lines 40 to 40. Sending with and without a domain

~~~~
8. Every email leaves through one function, `send_email`, signed with DKIM and aligned for DMARC. It is sent from the client's verified domain; a Mybizz-FDA client without a verified domain sends from `{instance-name}@reply.fda.mybizz.live`, with the business name as the sender name and the client's own address as the reply address.
~~~~

### 14. `C:\dev\project-library-global\shared-features\shared-f-018\scope.md` > Every part

Lines 58 to 58. Editing the wording of automatic emails

~~~~
20. In a client instance the Owner or a Manager changes the wording of the automatic emails in Settings → Email, per email type and language: the subject and the message. The links, amounts, attachments and legal lines are added by the sending feature and cannot be changed or removed. An email not edited uses the default from the phrase files, and an edit can be reset to it. Sign-in emails, campaigns, sequences and saved replies are not edited here.
~~~~

### 15. `C:\dev\project-library-global\shared-features\shared-f-018\specification.md` > 1.8 Email templates

Lines 84 to 87. Email templates

~~~~
1. Settings → Email lists the types of `email_templates.template_type`, except `auto_reply`, which is the front desk's acknowledgement and is edited as a saved reply (f-043). For each type and language it shows the subject and message in use.
2. `save_template(template_type, language, subject, message)` stores the row, with `body_text` the message and `body_html` built from it on the server, every character escaped. The message is plain text and may hold the placeholders `{first_name}` and `{business_name}`; any other placeholder is refused.
3. `reset_template(template_type, language)` sets the row's `is_active` false.
4. `get_template(template_type, language)` returns the active row, otherwise the default from the phrase files (f-006). Every feature that sends an email of one of these types takes its subject and message from it and adds its own links, amounts, attachments and legal lines.
~~~~

### 16. `C:\dev\project-library-global\shared-features\shared-f-018\specification.md` > 2. Server functions

Lines 93 to 97. Server functions of the Email tab

~~~~
| `get_email_settings` | Owner, Manager | — | Settings and record checks | `not_allowed` |
| `set_email_mode` | Owner | Mode | Settings and record checks | `not_allowed`, `confirm_mx_needed`, `demo_read_only` |
| `save_address`, `delete_address` | Owner, Manager | Address fields | The address | `not_allowed`, `address_taken`, `address_invalid` |
| `get_templates` | Owner, Manager | Language | Each type with the subject and message in use, and whether edited | `not_allowed` |
| `save_template`, `reset_template` | Owner, Manager | Type, language, subject, message | The template | `not_allowed`, `unknown_placeholder` |
~~~~

### 17. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 1.5 Domain step (f-003.3)

Lines 74 to 75. Writing and checking domain records

~~~~
4. `request_domain_records` asks Mgmt, through an instance request to Mgmt (f-012), to write the mode's records in the client's Cloudflare DNS (`mb-5-mgmt` f-071).
5. `check_domain_records` looks each record up in public DNS and asks SES for the domain identity's state; the form calls it every 30 seconds while open, and the Owner may leave and come back.
~~~~

### 18. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 2. Server functions

Lines 102 to 103. Who may write and check records

~~~~
| `request_domain_records` | Owner | `mode` (`forwarding` / `mailboxes`); confirmation when `mailboxes` and MX points elsewhere | — | `not_allowed`, `invalid_mode`, `confirmation_needed`, `mgmt_unavailable`, `zone_unavailable` |
| `check_domain_records` | Owner | — | Each record's state; SES state | `not_allowed` |
~~~~
