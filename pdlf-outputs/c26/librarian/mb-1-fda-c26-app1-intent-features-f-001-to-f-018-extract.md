---
title: "mb-1-fda-c26-app1-intent-features-f-001-to-f-018-extract"
doc-id: "mb-60153a8e"
updated: "2027-01-02"
type: record
aliases: ["mb-60153a8e"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: the approved scope of each feature of mb-1-fda (design-doc section 14, feature by feature)

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\design-doc.md` > 14. Specification

Lines 146 to 252. f-001 to f-018: rules, specification sections, tables, tests, decisions

~~~~
### f-001 Accounts, roles and sign-in — common
- Home: shared-features/shared-f-001. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 one account, one role (no Customer accounts, no guest booking/buying); 2 at least one Owner; 3 what each role may do (3.5 no); 4 permission flags; 5 server checks every call; 6 server creates accounts (6.3 no); 7 no password by email; 8 confirm email first; 9 password rules; 10 password plus second factor (demo sentence no); 11 Owner FIDO2 only; 12 user resets own factor; 13 five failures, 15-minute lock; 14 30-minute idle end; 15 fresh second factor (refunds, gateway, price actions no); 16 who manages whom; 17 deactivate, never delete; 18 Owner ends sessions; 19 co-owner appointment; 20 audit row per significant action; 21 audit holds no secrets; 22 30 days then R2; 23 `last_active` to Mgmt; 24 own sign-in email change (Customer part no).
  Not applied: 3.5, 6.3, Customer parts of 1 and 24: no f-025 / mb-2-subs f-051, and customers never sign in (concept §4). Demo sentence of 10: no demo app (f-014.2 only).
- Specification sections: 1.1 Anvil Users service settings; 1.2 Account states; 1.3 Creating an account (not `create_customer_account`); 1.4 Signing in (landing screen: see findings); 1.5 Every server call; 1.6 Managing users; 1.7 Appointing an Owner; 1.8 Audit trail; 1.9 Changing the sign-in email; 2 Server functions (not `create_customer_account`); 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages (not message 3).
- Tables ({folder}-schema.md): `users`, `activity_log` (uses `rate_limits` of f-009). Tests: tests.md f-001-AT-01 to 27; not AT-01 (guest booking), Customer halves of AT-09 and AT-25. Decisions: none.

### f-002 The Vault — common
- Home: shared-features/shared-f-002. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 holds the client's keys; 2 platform credentials stay in settings; 3 registered names only; 4 stored nowhere else; 5 instance `encryption_key`; 6 only `vault_service` reads secrets; 7 Owner, fresh factor, one-time code; 8 closes after 5 minutes; 9 five wrong codes lock; 10 email, audit, Mgmt on events; 11 monthly summary; 12 values never shown again; 13 add, replace, delete, check; 14 one-year maximum age; 15 enrol authenticator; 16 self-service code reset; 17 Mybizz never sees values; 18 yearly platform credential replacement. All rules apply (the Stripe examples in 1 and 13 are only examples). Limits: demo read-only does not apply.
- Specification sections: 1.1 Where each credential is held (not demo exception, `test_copy`); 1.2 Opening; 1.3 Enrolling; 1.4 Resetting; 1.5 Entries; 1.6 Every Vault event; 1.7 Scheduled tasks (`vault_monthly_summary`, `vault_age_check`); 1.8 Keeping credentials out of other tables; 2 Server functions; 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages.
- Tables ({folder}-schema.md): `vault`, `vault_codes`. Registered names mb-1-fda uses: `openrouter_api_key`, `google_calendar_refresh_token_{user id}`, `whatsapp_token`, `smsgate_username`, `smsgate_password`, `smsgate_signing_key`, `smsgate_passphrase` (not Stripe or Easyship names). Tests: f-002-AT-01 to 25; AT-23 and AT-25 (demo) no; AT-01, 05, 15, 16 are written on Stripe (see findings). Decisions: none (global adr-global/adr-payment-security-boundary-vault).

### f-003 Registration, onboarding and setup wizard — common
- Home: shared-features/shared-f-003. Parts used by mb-1-fda: f-003.1, f-003.2 (not f-003.3). f-003.1 runs in Mgmt (page, functions, `registrations`, `config` keys); App 1 builds the wizard side of f-003.2.
- Rules (scope.md): 1 registration page fields (no trade, no domain); 2 markets and instance name; 3 email confirmed, 24 hours; 4 Cloudflare account, R2, invitation (no DNS domain); 5 Paddle pays before New client (no assisted setup); 6 unpaid deleted after 7 days; 7 Owner-only wizard at first sign-in; 8 product's steps in order; 9 saves, skips, resumes; 10 help video, tooltip, progress; 11 "Return to setup"; 12 fixed confirmations never change (acknowledgement only); 13 complete then live, holding page before; 14 completion pushed to Mgmt; 15 Mybizz never signs in (no assisted setup); 19 `closed`/`rehearsal`/`open`; 20 closed refuses, paid honoured; 21 one-use rehearsal link; 22 needs completed release; 23 no `open` in Paddle sandbox.
  Not applied: 16, 17, 18 (f-003.3), f-034 part of 12.
- Specification sections: 1.1 Registration (no `find_zone`); 1.2 The wizard (step 6 platform-only actions no); 1.3 Going live; 1.4 Steps, column mb-1-fda: `language`, `business_profile`, `ai_line`, `tone`, `services`, `lead_rules`, `team` (S), `channels`, `storage`, `approval`, `follow_up`, `legal`, `website_code` (S), `contact_import` (S); finish screen mb-1-fda; 1.6 Opening registration (Mgmt); 2 Server functions (not `request_domain_records`, `check_domain_records`); 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages. Not 1.5.
- Tables ({folder}-schema.md): `onboarding_steps` (instance; writes `business_profile.onboarding_status`, `onboarding_completed_at`, `trade`, `app_language`); in Mgmt: `registrations`, `config` `registration_state`, `rehearsal_link`. Tests: f-003-AT-01 to 36; not AT-21 to 24 and 27 (f-003.3), AT-26 (demo); AT-25 is mb-1-fda's; AT-17 needs an mb-1-fda form (tax_country). Decisions: adr-onboarding-resumability, adr-onboarding-data-schema-alignment (global: adr-onboarding-vs-settings-boundary, adr-onboarding-finality).

### f-004 Settings hub and business profile — common
- Home: shared-features/shared-f-004. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 one form, one tab per feature; 2 product's tabs in order; 3 roles checked, no Admin/Staff Settings; 4 every save audited, no credentials; 5 "Return to setup"; 6 fixed values read-only; 8 what the profile holds; 9 required profile fields; 10 logo type and 2 MB; 11 keys registered in `config`; 12 Mgmt-only keys; 13 `mgmt_endpoint`. Not applied: 7 (mb-1-fda has no Feature switches tab).
- Specification sections: 1.1 Opening Settings; 1.2 Tabs, column mb-1-fda: `business_profile`, `palette`, `hours`, `legal_ack`, `users`, `email`, `channels`, `webchat`, `approval`, `voice`, `ai`, `legal_pages`, `data`, `plan_billing`, `vault`, `setup`; 1.3 Business profile tab; 1.5 Settings kept as keys; 2 Server functions (not `get_feature_switches`, `set_feature_switch`); 3 Data flow; 4 Integrations (none); 5 Security; 6 Text and languages. Not 1.4.
- Tables ({folder}-schema.md): `business_profile`, `config` (whole, all columns, per authoritative-schema "Authority"; keys of untaken features are never written). Tests: f-004-AT-01 to 18; not AT-07 (needs an mb-1-fda fixed value instead of System currency), 08, 13 (invoices), 16 (demo); AT-01 is written for mb-3-cs (run with mb-1-fda tabs). Decisions: none (global adr-onboarding-vs-settings-boundary).

### f-005 Dashboard and analytics — common
- Home: shared-features/shared-f-005. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 figures from summary tables; 2 hourly refresh, idempotent; 3 features write own figures; 5 recompute after imports (not sample clear); 6 cards per product and role; 7 period, change, trend; 8 Staff own, no Customers; 9 activity feed by role; 10 alerts, nightly 02:00, dismissable; 11 customer names link to record; 12 analytics to Owner, Manager; 13 PDF and CSV export, audited; 14 scheduled reports 06:00. Not applied: 4 (money figures: no f-032/f-034).
- Specification sections: 1.1 Summary task; 1.2 Cards: `bookings`, `show_rate`, `new_contacts`, `enquiries`, `response_time`, `follow_ups`, `stage_moves`, `approvals`, `ai_outcomes`, `errors`, `today`; 1.3 Alerts: `unanswered_enquiries`, `policy_values_changed`; 1.4 Analytics views: `revenue_by_service`, `revenue_by_practitioner` (bookings only), `channels`, `team_activity`; 2 Server functions; 3 Data flow; 4 Integrations (SES, Anvil PDF); 5 Security; 6 Text and languages.
- Tables ({folder}-schema.md): `daily_summary`, `dashboard_alerts`, `report_schedules` (whole; `total_revenue` stays empty). Tests: f-005-AT-01 to 21; not AT-06 (money), 07 (sample data), money part of 21; AT-13 needs an mb-1-fda alert in place of lapsed customers. Decisions: none (global adr-data-access-patterns, adr-real-time-and-background-tasks).

### f-006 Ease of use, tooltips, help videos and language — common
- Home: shared-features/shared-f-006. Parts used by mb-1-fda: f-006.1, f-006.2, f-006.3, f-006.4 (all).
- Rules (scope.md): 1 five languages; 2 business language; 3 each user's language; 4 offered only when complete; 5 phrase keys, no finished text; 6 always-available controls; 7 tooltips on everything actionable; 8 help video menu; 9 video pop-up, English fallback; 10 videos on `media.mybizz.live`, no cookies; 11 listed videos exist before release; 12 natural task order, way back; 13 40% longer text; 14 tooltip text and Watch; 15 own tooltips switch. All rules apply; the Customer, WhatsUp, invoice and website clauses of 2, 3 and 15 have no mb-1-fda case.
- Specification sections: 1.1 Which language is used (not WhatsUp, Stripe rows); 1.2 Changing a language; 1.3 Tooltips; 1.4 Help video menu and pop-up; 2 Server functions; 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages.
- Tables ({folder}-schema.md): none owned (`users.language`, `users.tooltips_on`, `business_profile.app_language`). Tests: f-006-AT-01 to 21; not 02, 04 as written (invoice, website, Customer), 19 (WhatsUp half), 21 (portal). Decisions: none (global adr-supported-languages).

### f-007 Help button, support tickets and feedback — common
- Home: shared-features/shared-f-007. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 Help button for every team member; 2 message types, screenshot, attached details; 3 no customer data unasked; 4 to Mgmt, outbox if unreachable; 5 Mgmt holds tickets; 6 own tickets, Owner all; 7 reply in app, email, notification; 8 response targets shown; 9 20 messages a day. Not applied: 10 (no demo app).
- Specification sections: 1.1 Sending a Help message; 1.2 The Help view; 2 Server functions (scheduled `send_help_outbox`); 3 Data flow; 4 Integrations (Mgmt via f-012); 5 Security; 6 Text and languages.
- Tables ({folder}-schema.md): `help_outbox` (tickets live in Mgmt, `mb-5-mgmt` f-078). Tests: f-007-AT-01 to 18; not AT-13, AT-18 (demo). Decisions: none.

### f-008 Data, backups and history — common
- Home: shared-features/shared-f-008. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 client's own R2 bucket; 2 only `r2_service`, fixed folders; 3 nightly locked daily and weekly copies; 4 copy before each release; 5 manifest, daily check, monthly drill; 6 Mybizz restores on request; 7 history moves and deletion; 8 webhook payloads 10 years (see findings); 9 Owner views history; 10 export all as CSV; 11 exit export. All apply; media-library clause of 3, sample rows of 10 and 11, accounting export of 11 do not (no f-029, f-015, f-035).
- Specification sections: 1.1 Bucket folders (mb-1-fda: `backups/`, `history/`, `audit/`, `webhooks/`, `email/`, `whatsapp/media/`, `consents/`, `legal/`, `captures/` only if f-020 serves files, `exports/`); 1.2 Nightly run (moves: `activity_log`, `webhook_log`, `consents`, `email_messages`); 1.3 Pre-release copy and restore; 1.4 History view and export; 2 Server functions; 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages.
- Tables ({folder}-schema.md): `storage_runs`, `data_exports` (uses `webhook_log`, `config` `r2_bucket`). Tests: f-008-AT-01 to 20; AT-13 and AT-19 are written on a Stripe webhook (use an mb-1-fda webhook); accounting export part of AT-17 no. Decisions: adr-client-r2-storage-and-exit-handover.

### f-009 Security and compliance — common
- Home: shared-features/shared-f-009. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 role check, tables closed to browser; 2 rate limits in `rate_limits`; 3 no card data; 4 no sensitive data in logs; 5 failures and breaches to Mgmt; 6 client controller, Mybizz processor; 7 data requests, one-month deadline; 8 access and portability export; 9 registered erasure, re-applied after restore; 10 restriction stops messages and AI; 11 rectification by editing; 13 fresh second factor. Not applied: 12 (no customer portal). 3 holds trivially (no payments, Hard Rule 2).
- Specification sections: 1.1 Rate limiting; 1.2 Events to Mgmt; 1.3 Data requests (step 7 no); 2 Server functions (not `request_my_data`); 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages.
- Tables ({folder}-schema.md): `rate_limits`, `data_requests` (uses `error_log`). Tests: f-009-AT-01 to 20; not AT-15 (portal); AT-05, 10, 11 are written on payments, invoices or sequences (use mb-1-fda records). Decisions: none (global: security-global, spec-security).

### f-010 Design system — common
- Home: shared-features/shared-f-010. Parts used by mb-1-fda: none defined; used whole (palettes, mode, `layouts` package, undescribed shared components).
- Rules (scope.md): 1 `m3` theme only, Roboto; 2 eight palettes; 3 client's palette, `professional_blue` default; 4 palette on every screen and embeds; 5 mode follows device; 6 WCAG 2.2 AA; 7 fixed status colours plus word; 8 selector preview; 9 admin compact, public generous, no CSS. All apply; public website and portal clauses of 4 and 9 have no mb-1-fda case (admin area, public Privacy/Terms pages, web form, webchat).
- Specification sections: 1.1 The palettes; 1.2 Applying the palette and mode; 1.3 Choosing a palette; 2 Server functions; 3 Data flow; 4 Integrations (none); 5 Security; 6 Text and languages; 7 Tone of text on shared screens (empty until Step 20).
- Tables ({folder}-schema.md): none owned (`business_profile.palette`, `palette_updated_at`). Tests: f-010-AT-01 to 13; AT-06 on embeds and public pages only. Decisions: adr-dark-mode (global adr-ui-customization-approach).

### f-011 Hosting on a shared Mybizz application server (f-011.1) — common
- Home: shared-features/shared-f-011. Parts used by mb-1-fda: f-011.1 only.
- Rules (scope.md, "Rules"): 1 own container, database, database user; 2 one release image, staged rollout; 3 provisioning runner on every server; 4 resources raised automatically, never reduced; 5 per-client fair-use limits; 6 security headers from web server; 7 failures recovered; no data only on server. Not applying: 8-11 (Enterprise plan, platform applications only).
- Specification sections (specification.md): 1 Behaviour (rows 1-7); 1.1 What the instance's own code does, step 1 (step 2 is the Enterprise test copy; see Findings B1); 2 Server functions (`is_test_copy`, B1); 4 Integrations; 5 Security (Isolation, Runner, Headers). Section 6 (test-copy banner) not needed. Design: [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) sections 1-11 (not 12).
- Tables ({folder}-schema.md): none (Mgmt holds server records). Tests: tests.md AT-01 to AT-09; not AT-10 to AT-15. Decisions: adr-automatic-resizing.md (also adr-global/adr-fair-use-limits, adr-client-instance-architecture).

### f-012 Mybizz management app (`mb-5-mgmt`) looks after the instance — common
- Home: shared-features/shared-f-012. Parts used by mb-1-fda: whole feature (instance side).
- Rules (scope.md, "Rules"): all apply: 1 four channels, no other; 2 bearer-token management endpoint; 3 features register actions; audit each; 4 suspension changes account state only; 5 event push through outbox; 6 event push token; Mgmt holds hash; 7 no credentials or customer data sent; 8 heartbeat every 15 minutes, daily usage; 9 instance requests, 10/30-second wait; 10 error threshold events.
- Specification sections (specification.md): 1.1 The management endpoint; 1.2 The event push; 1.3 Instance requests; 1.4 The error threshold; 1.5 The heartbeat; 2 Server functions; 3 Data flow; 4 Integrations; 5 Security. Not for mb-1-fda: demo-token sentence (1.3 step 5), `change_plan` (no annual or Enterprise plan), f-023 and f-033 mentions.
- Tables ({folder}-schema.md): `mgmt_outbox` (uses `config`, `error_log`, `activity_log`). Tests: tests.md AT-01 to AT-15. Decisions: adr-mybizz-management-visibility.md.

### f-013 Plan, billing and referrals (f-013.1) — common
- Home: shared-features/shared-f-013. Parts used by mb-1-fda: f-013.1 only (Monthly plan, with the Plan and billing tab). £45 a month (adr-tiers-model).
- Rules (scope.md, "Rules"): 1 Paddle Merchant of Record, market-currency prices; 2 Paddle takes payments; instance never calls it; 3 Mgmt acts on every notification; 4 7 days full, suspended day 7, exit day 37; 5 team page blocked; customer sending stops day 31; 6 Plan and billing tab, Owners only; 7 plan change needs fresh second factor (nothing to change to in mb-1-fda, B3); 14 test/own client shows no subscription. Not applying: 8-9 (annual plan), 10-13 (referrals).
- Specification sections (specification.md): 1.1 Prices in Paddle (monthly only, no assisted setup); 1.2 How a client pays; 1.3 Paddle's notifications to Mgmt; 1.4 Changing the plan (nothing offered, B3); 1.6 A client that does not pay; 1.7 The Plan and billing tab (steps 1 date only, 3, 4, 6); 1.8 The suspended pages; 2 Server functions (not `get_referral_kit`); 3 Data flow (not the referral switches); 4 Integrations; 5 Security; 6 Text and languages. Not: 1.5 Referral credits.
- Tables ({folder}-schema.md): `plan_summary` (uses `config.account_state`; referral keys of `business_profile` unused).
- Tests: tests.md AT-01 to AT-09, AT-13, AT-18, AT-19, AT-20, AT-22. Not: AT-10 to AT-12, AT-14 to AT-17, AT-21. Where a test names the public website and portal, mb-1-fda reads the channels (B2).
- Decisions: adr-client-billing-merchant-of-record.md; adr-plan-summary-display-text.md.

### f-014 Demo and trial (f-014.2) — common
- Home: shared-features/shared-f-014. Parts used by mb-1-fda: f-014.2 only (Trial on Mybizz's own front desk). No demo app, no sample data, no demo mode.
- Rules (scope.md, "Rules"): 1 no free trial or money-back guarantee (see B4); 11 `mybizz.fda.mybizz.live` normal instance, tried from `mybizz.live`; 12 Mybizz is controller of those enquiries. Not applying: 2-10, 13-15 (demo app, f-014.1).
- Specification sections (specification.md): 1.4 Mybizz's own front desk. Not: 1.1-1.3, 1.5, 2-6 (demo only; `is_demo` returns False in every instance, B1).
- Tables ({folder}-schema.md): none. Tests: tests.md AT-01, AT-15, AT-20; AT-06 (client instance refuses demo functions) only if those functions are built. Not: AT-02 to AT-05, AT-07 to AT-14, AT-16 to AT-19, AT-21 to AT-26.
- Decisions: adr-no-free-trial.md.
- No App 1 code of its own beyond what f-020, f-044 and f-026 give: it is an instance set-up.

### f-016 CRM: contacts, leads and lead stages (adapted) — common
- Home: shared-features/shared-f-016 plus adaptation mb-1-fda-project-library/features/mb-1-fda-f-016-a (read together; adaptation owns no table).
- Rules (scope.md, "Rules"): 1 one `contacts` row per person; 2 match by email, then phone; 3 status and lifecycle (bookings only here); 4 consent and `do_not_contact`; 5 one timeline, never edited; 6 every `contacts` link registered; 7 role access to contacts (no customer portal); 8 merge, strictest privacy wins; 9 delete only without linked records; 10 CSV import and export; 11 fixed lead stages; 12 team moves, assigns, archives leads. Not applying: 13-14 (segments; adaptation rule 1).
- Adaptation rules (f-016-a scope.md): 1 no segments; 2 front desk moves `responded`, `meeting_booked`, `stalled`; 3 email or telephone required; 4 `company` text column only; 5 all else unchanged.
- Specification sections (specification.md): 1.1 Finding and creating contacts; 1.2 Status, lifecycle and totals (steps 1 and 3, no payments or segment counts); 1.3 The timeline; 1.4 Links, merge and delete; 1.5 Import and export (no segment export); 1.6 Leads; 1.8 Personal data; 2 Server functions (not the segment functions, `record_contact_payment`, the f-022 assist or f-023 registrations); 3 Data flow; 5 Security; 6 Text and languages. Not: 1.7 Segments.
- Tables ({folder}-schema.md): `contacts`, `contact_counter`, `contact_events`, `leads`. Not `segments`. Columns linking to tables not applied are left out (`company_id` on both, `landing_page_id`; authoritative-schema "Rules").
- Tests: shared tests.md AT-01, 02, 03, 05, 06 (no receipt), 08, 09, 10, 12, 13, 15, 16 (by contact ids), 17, 19 (no payment records), 20; AT-14 with a booking in place of an invoice. Not: AT-04, 07, 11, 18, 21 (no marketing, see B6), 22, 23. Plus f-016-a tests.md AT-01 to AT-10.
- Decisions: none in the folder (adr-global/adr-single-contacts-table; shared-f-020 adr-lead-capture-simultaneous-creation).

### f-018 Email on Amazon SES (f-018.1 forwarding, f-018.2 sending) — common
- Home: shared-features/shared-f-018. Parts used by mb-1-fda: f-018.1 and f-018.2. Not f-018.3 (domain mailboxes, team inbox).
- Rules (scope.md, "Rules"): 1 all email through SES, one tenant each; 2 Mgmt creates SES resources and keys; 3 forwarding mode only; 4 SES endpoints check signature and topic; 5 one inbound address `{instance}@in.fda.mybizz.live`; 6 virus deleted, spam held, nothing silent; 7 forwarded email becomes an enquiry (f-048); 8 one `send_email`; domainless reply address (B7, B8); 9 stop checks before every send; 10 bounce/complaint suppression (no marketing unsubscribe); 12 fair-use pause; 13 90-day log, volume to Mgmt; 19 personal data, suppressed stays suppressed; 20 Owner/Manager edits automatic email wording. Not applying: 11 (no marketing, Hard Rule 1), 14-18 (f-018.3; but see B9 for 17 and 18).
- Specification sections (specification.md): 1.1 Set-up (not the MX/mailboxes steps); 1.2 Receiving; 1.3 Sending (no `team` or `marketing` kinds); 1.4 Sending events and unsubscribe (steps 1, 2, 4; not 3); 1.6 Storage; 1.7 Personal data and usage; 1.8 Email templates; 2 Server functions (`get_email_settings`, `set_email_mode`, templates, `send_email`, `get_template`, `/_/api/email/inbound`, `process_inbound`, `/_/api/email/events`, `email_pause`, `purge_trash_and_spam`, `retry_ses_events`); 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages. Not: 1.5 The team inbox, `register_assist("email_reply")` (decision 47), unsubscribe endpoint.
- Tables ({folder}-schema.md): `email_config`, `email_log`, `email_messages` (column `address_id` left out), `email_suppressions`; `email_templates` (authoritative schema). Not `email_addresses`.
- Tests: tests.md AT-01 to AT-08, AT-10, AT-11, AT-19, AT-21 to AT-26 (marketing and mailbox clauses dropped); AT-17 and AT-18 per B9. Not: AT-09, AT-12 to AT-16, AT-20.
- Decisions: none in the folder; adr-global/adr-amazon-ses-email-and-crm, adr-fair-use-limits; research.md section 3 (two checks to make in the AWS account).

~~~~
