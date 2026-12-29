---
title: "mb-1-fda-design-doc-app1"
updated: "2026-12-26"
doc-id: "mb-e7e4ec8f"
type: record
aliases: ["mb-e7e4ec8f"]
---
# Mybizz-FDA — Design Doc, run app1

PDLF Step 12, route B (existing documents), scoped application. The project's documents stay the authority: this design doc names what they state and adds the decisions of section 14.11 that settle gaps and conflicts between them.

`C` = `docs-local/mb-1-fda-concept.md`; `AR` = `docs-local/mb-1-fda-architecture-reference.md`; `PLG` = `project-library-global`.

## 1. Problem Statement

A small consulting or service business loses work because enquiries arrive on several channels and wait hours or days for a reply; the person who should reply is busy delivering work; booking a first call takes several messages; quiet customers are not followed up; and the business has no figures on enquiries, reply speed, who handled them or meetings booked (C section 2).

## 2. Demand Evidence

The evidence recorded in the project's documents is the problem statement of C section 2 and the served groups of C section 3. No customer interview, market figure or paying prospect is recorded. Demand is tested after launch through Mybizz's own front desk on `mybizz.live` (f-014.2; C section 6, f-014).

## 3. Status Quo

The business reads each channel separately, replies by hand when free, agrees meeting times by exchanging messages and keeps follow-ups in memory or notes (C section 2).

## 4. Target User and Narrowest Wedge

- **First user:** the Owner of a business of one person to about ten, in the United Kingdom, United States, Canada or European Union: independent consultants and coaches, small agencies, fractional advisers, professional-service firms and appointment businesses (C section 3).
- **Smallest useful version:** an enquiry by email or web form is captured, drafted, approved in one click, sent, offered real meeting times, booked and followed up (C section 3 common workflow). The release is nevertheless the whole of C section 6; the build order of Step 19 starts with this path.

## 5. Stakeholders

| Stakeholder | Needs |
|---|---|
| David, developer and sole operator | Self-running service, automatic alerts, one release for all clients, margin at £45 |
| Client's Owner | No missed enquiry, fast replies in the business's voice, booking without back-and-forth, setup under 30 minutes, control over what is sent |
| Manager, Admin, Staff | One action queue, one-click approval, customer history, own calendar |
| Client's customers and website visitors | Quick accurate reply on their channel and language, to know it is AI, easy booking, immediate STOP, privacy |
| Prospective clients | Try the product on `mybizz.live` |
| Mybizz-Live Ltd (legal party) | Compliance, limited liability, no abuse of shared services |
| Suppliers with rules or approvals (Meta, Google, Amazon, Paddle, Groq, Hetzner, Ubicloud, Anvil, SMSGate, OpenRouter, Cloudflare) | Use within their policies; verification and production access before launch |

## 6. Constraints

- One app and one database per client; never multi-tenant.
- The server holds authority over identity, ownership and every rule.
- All client code and `theme/assets` are public.
- Every client instance runs in its own container with its own database.
- The UK GDPR applies: ICO registration before launch; data-subject rights of access, rectification, erasure, restriction, objection and portability.
- The client's own privacy law governs the data the client controls.
- GDPR applies when EU customers are served. PCI DSS applies when payments are taken; Mybizz-FDA takes none.
- The 12 hard rules of C section 5.
- Anvil, `m3-custom-theme`, five screen languages, one price of £45 a month, no new paid service (C sections 7, 10, 11).
- **Existing App 1:** a starter form (`Form1`), one layout (`Layouts/BaseLayout`), no server modules; tables `users` and `files`. No feature code exists, so the documents govern with nothing to remove; `layouts` of f-010 replaces the starter layout.

## 7. Common Aspects

| # | Aspect | Mybizz-FDA |
|---|---|---|
| 1 | Five apps, never multi-tenant | Shared |
| 2 | Client instance hosting | Shared |
| 3 | Configuration, never code | Shared |
| 4 | Schema up front, additive | Shared |
| 5 | Secrets in the Vault | Shared |
| 6 | Payments, webhooks, outbound calls | Deviating: no payments (Hard Rule 2); webhook and call rules shared (`adr-local/adr-no-payments-and-no-money-records`) |
| 7 | Email on Amazon SES | Deviating: forwarding and sending only, no mailboxes or marketing email (`adr-local/adr-conversation-only-email`) |
| 8 | Client storage and exit | Shared |
| 9 | Management and health | Shared |
| 10 | Background work and polling | Shared; one 12-second burst wait |
| 11 | Access, currency, time | Deviating on currency only: no money records, no system currency (`adr-local/adr-no-payments-and-no-money-records`) |
| 12 | Compliance | Shared; no PCI DSS, no cookie banner (no payments, no public website) |
| 13 | User interface | Shared |
| 14 | Reference platforms | Shared: the aspect is optional and none is taken |

## 8. Reference Platform

None is used (entry record).

## 9. Approaches Considered

| Approach | On Anvil | Judgement |
|---|---|---|
| A. Build to the documents: features in App 1, released to `master_template`; one client, one App Server container on Hetzner with its own database | Yes | Meets isolation, price and release rules |
| B. One Anvil.works app per client, hosted by Anvil | Yes | Each client needs its own Anvil plan and manual publishing; neither fits £45 or one-action release |
| C. One multi-tenant Anvil app for all clients | Yes | Refused: breaks the one-client-one-database rule |

## 10. Recommended Approach

Approach A, as AR sections 1 to 6 set it out. Build order rises from the common base (sign-in, Vault, profile, layouts) to the narrow path of section 4, then the other channels, then dashboard, backups and help.

## 11. Risks

The risks of C section 15 stand with their answers. Added (likelihood and impact are estimates):

| Risk | Likelihood | Impact | Response |
|---|---|---|---|
| Meta registration/verification delays WhatsApp | High | Medium | Build in full, switched off (f-046); sell on the other four (business plan §8) |
| Meta moves the follow-up template to marketing, or withdraws it | Medium | Medium | Template used only while approved and `utility`; YES opt-in (shared-f-046 research, scope rule 6) |
| Google sensitive-scope verification not finished at launch | Medium | Low | Calendar sync is optional; submit early (operations plan §4 step 3) |
| Client setup friction (Cloudflare account with R2 and a payment method, OpenRouter key and "ZDR only", SMSGate phone, mail forwarding) breaks the 30-minute target | High | Medium | Help video per step, skippable steps where allowed, time the wizard at the test client (concept §14) |
| Client's ZDR setting or preset model leaves no eligible provider, so AI calls fail | Medium | Medium | Wizard key test; failure goes to the action queue (shared-f-022 research) |
| Phone network blocks or restricts business SMS from a personal SIM, notably in the US | Medium | Medium | Client is bound by its network's rules (AUP 2.4); low hourly limits; other channels remain |
| Amazon SES access refused, or account reputation harmed | Low | High | Request production access before launch; tenant reputation policy, hourly limits (adr-fair-use-limits) |
| Sole operator unavailable during a fault or breach | Medium | High | Automatic limits, restart, failover, staged rollback, daily summary; incident plan and insurance (spec-security-architecture §3) |
| Voice audio processed in the United States (Groq) | Certain | Low | Zero Data Retention on Mybizz's Groq account (mb-5-mgmt f-079); SCCs/adequacy (DPA 4.8); chat notice (f-045 rule 2) |
| Ubicloud or Anvil account lost or suspended | Low | High | Rebuild from the clients' R2 copies, up to 24 h loss (spec-deployment §8) |
| Low price leaves thin margin when a client reaches fair-use caps | Low | Medium | Per-client caps (adr-fair-use-limits) |
| An email opt-out is missed behind a signature or quoted text | High | High | Decision D12 |
| A form or chat collects personal data with no privacy notice | Low | High | Decision D30 |
| EU sales without an Article 27 representative | Medium | High | Decide before the first EU sign-up (Q4) |
| Supplier behaviour not yet confirmed (Amazon SES, OpenRouter "ZDR only") | Medium | Medium | Checked before the first paying client (shared-f-018 and shared-f-022 research, section 3) |

## 12. Open Questions

Questions put to David at Step 12, with his answers.

| # | Question | Recommendation | Settled at |
|---|---|---|---|
| Q1 | Hard Rule 4 promises one opt-out confirmation on every channel; the shared design confirms on SMS and WhatsApp only | Answered, agreed: keep the shared design, confirm on screen in webchat, send no email; Hard Rule 4 corrected (D29) | 12 |
| Q2 | May the web form and webchat run before the client publishes a Privacy Policy? | Answered, agreed: both stay off until it is published; the wizard offers the ready clause (D30) | 12 |
| Q3 | From day 7 of non-payment the team area is blocked, so replies needing approval wait although channels run to day 30 | Answered, agreed: keep it and say so in Mybizz's terms (D31) | 12 |
| Q4 | Mybizz sells to EU businesses; no document covers an EU GDPR Article 27 representative, which normally costs a fee | Not decided: David asked what the law requires. EU GDPR Article 27 requires a representative where Article 3(2) applies, unless the processing is only occasional and low risk. Decision due before the first EU sign-up is accepted (`planned-work/eu-representative.md`); it does not hold up the build | 16 |

## 13. Success Criteria

| Criterion | Metric | Threshold | Method |
|---|---|---|---|
| Fast set-up | Minutes from the Owner's first sign-in to a live front desk | 30 or less | Timed run of the wizard on the test client instance |
| Draft ready | Time from an enquiry's arrival to its draft in the action queue | 95% within 2 minutes | Timestamps of the inbound and draft `messages` rows in load and end-to-end tests |
| Acknowledgement | Time to the approved acknowledgement in autonomous mode | 99% within 5 minutes | Same timestamps |
| Replies visible | Share of enquiries answered within 5, 15 and 60 minutes | All three shown on the dashboard | Dashboard test against seeded data |
| Opt-out | Automated messages sent to an opted-out contact after the confirmation | 0 | Security tests on every channel |
| No silent failure | Failure types of f-049 specification 1.3 step 3 that raise a queue item | 100% | One fault-injection test per type |
| Figures | Monthly figures shown: enquiries answered, meetings booked, activity by channel and by team member | 4 of 4 | Dashboard test |

## 14. Specification

Every feature of C section 6, with the rules, specification sections, tables, tests and decisions that apply to Mybizz-FDA, each in its own home. All are `common` except f-031 Booking (`trade`). Every feature has a feature folder in `PLG/shared-features/` (f-016 also adapted in `features/mb-1-fda-f-016-a/`). f-003.1 registration is built in Mgmt. f-012 and f-014 are Mgmt's and Mybizz's own instance work that the instance connects to. C sections 1, 5, 7, 9, 10, 11 and 12 and AR sections 1 to 15 apply whole: the 12 hard rules (C 5), price and sales (C 7; `adr-local/adr-no-annual-plan-and-no-referral-credit`), exclusions (C 9), design and operation (C 11, 12; `docs-local/DESIGN.md`), client notices (`legal-local/legal-policies.md` section 7).

### 14.0 Rules of the project's own documents

- Hard rules (C 5): 1 one to one only; 2 no payments; 3 approve before send by default; 4 opt-out is immediate; 5 nothing is overwritten; 6 every action has a name; 7 model proposes, application decides; 8 facts only from the client; 9 the AI says it is an AI; 10 failures are visible; 11 every inbound connection is verified; 12 no voice cloning. All `common`.
- Build standard (AR): 1 five apps; 2 no forms or server modules in App 3; 3 data isolation; 4 hosting; 5 provisioning, registration and exit; 6 development workflow; 7 package structure; 8 module architecture; 9 navigation; 10 startup and sign-in routing; 11 website embeds; 12 feature architecture; 13 technical stack; 14 platform constraints; 15 schema rules. All `common`.
- Project decisions: `adr-local/adr-no-annual-plan-and-no-referral-credit`, `adr-no-payments-and-no-money-records`, `adr-conversation-only-email`, `adr-front-desk-reads-booking-data`; adaptation `mb-1-fda-f-016-a` rules 1 no segments; 2 front desk moves lead stages; 3 email or telephone; 4 company as text; 5 other f-016 rules unchanged. All `common`.
- Library rules (`AGENTS.md`) 1 to 15 apply in every step.

### f-001 Accounts, roles and sign-in — common
- Home: shared-features/shared-f-001. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 one account, one role (no Customer accounts, no guest booking/buying); 2 at least one Owner; 3 what each role may do (3.5 no); 4 permission flags; 5 server checks every call; 6 server creates accounts (6.3 no); 7 no password by email; 8 confirm email first; 9 password rules; 10 password plus second factor (demo sentence no); 11 Owner FIDO2 only; 12 user resets own factor; 13 five failures, 15-minute lock; 14 30-minute idle end; 15 fresh second factor (refunds, gateway, price actions no); 16 who manages whom; 17 deactivate, never delete; 18 Owner ends sessions; 19 co-owner appointment; 20 audit row per significant action; 21 audit holds no secrets; 22 30 days then R2; 23 `last_active` to Mgmt; 24 own sign-in email change (Customer part no).
  Not applied: 3.5, 6.3, Customer parts of 1 and 24: no f-025 / mb-2-subs f-051, and customers never sign in (concept §4). Demo sentence of 10: no demo app (f-014.2 only).
- Specification sections: 1.1 Anvil Users service settings; 1.2 Account states; 1.3 Creating an account (not `create_customer_account`); 1.4 Signing in (landing screen: see findings); 1.5 Every server call; 1.6 Managing users; 1.7 Appointing an Owner; 1.8 Audit trail; 1.9 Changing the sign-in email; 2 Server functions (not `create_customer_account`); 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages (not message 3).
- Tables (schema.md): `users`, `activity_log` (uses `rate_limits` of f-009). Tests: tests.md f-001-AT-01 to 27; not AT-01 (guest booking), Customer halves of AT-09 and AT-25. Decisions: none.

### f-002 The Vault — common
- Home: shared-features/shared-f-002. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 holds the client's keys; 2 platform credentials stay in settings; 3 registered names only; 4 stored nowhere else; 5 instance `encryption_key`; 6 only `vault_service` reads secrets; 7 Owner, fresh factor, one-time code; 8 closes after 5 minutes; 9 five wrong codes lock; 10 email, audit, Mgmt on events; 11 monthly summary; 12 values never shown again; 13 add, replace, delete, check; 14 one-year maximum age; 15 enrol authenticator; 16 self-service code reset; 17 Mybizz never sees values; 18 yearly platform credential replacement. All rules apply (the Stripe examples in 1 and 13 are only examples). Limits: demo read-only does not apply.
- Specification sections: 1.1 Where each credential is held (not demo exception, `test_copy`); 1.2 Opening; 1.3 Enrolling; 1.4 Resetting; 1.5 Entries; 1.6 Every Vault event; 1.7 Scheduled tasks (`vault_monthly_summary`, `vault_age_check`); 1.8 Keeping credentials out of other tables; 2 Server functions; 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages.
- Tables (schema.md): `vault`, `vault_codes`. Registered names mb-1-fda uses: `openrouter_api_key`, `google_calendar_refresh_token_{user id}`, `whatsapp_token`, `smsgate_username`, `smsgate_password`, `smsgate_signing_key`, `smsgate_passphrase` (not Stripe or Easyship names). Tests: f-002-AT-01 to 25; AT-23 and AT-25 (demo) no; AT-01, 05, 15, 16 are written on Stripe (see findings). Decisions: none (global adr-global/adr-payment-security-boundary-vault).

### f-003 Registration, onboarding and setup wizard — common
- Home: shared-features/shared-f-003. Parts used by mb-1-fda: f-003.1, f-003.2 (not f-003.3). f-003.1 runs in Mgmt (page, functions, `registrations`, `config` keys); App 1 builds the wizard side of f-003.2.
- Rules (scope.md): 1 registration page fields (no trade, no domain); 2 markets and instance name; 3 email confirmed, 24 hours; 4 Cloudflare account, R2, invitation (no DNS domain); 5 Paddle pays before New client (no assisted setup); 6 unpaid deleted after 7 days; 7 Owner-only wizard at first sign-in; 8 product's steps in order; 9 saves, skips, resumes; 10 help video, tooltip, progress; 11 "Return to setup"; 12 fixed confirmations never change (acknowledgement only); 13 complete then live, holding page before; 14 completion pushed to Mgmt; 15 Mybizz never signs in (no assisted setup); 19 `closed`/`rehearsal`/`open`; 20 closed refuses, paid honoured; 21 one-use rehearsal link; 22 needs completed release; 23 no `open` in Paddle sandbox.
  Not applied: 16, 17, 18 (f-003.3), f-034 part of 12.
- Specification sections: 1.1 Registration (no `find_zone`); 1.2 The wizard (step 6 platform-only actions no); 1.3 Going live; 1.4 Steps, column mb-1-fda: `language`, `business_profile`, `tone`, `services`, `lead_rules`, `team` (S), `channels`, `storage`, `approval`, `follow_up`, `legal`, `website_code` (S), `contact_import` (S), `ai_line`; finish screen mb-1-fda; 1.6 Opening registration (Mgmt); 2 Server functions (not `request_domain_records`, `check_domain_records`); 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages. Not 1.5.
- Tables (schema.md): `onboarding_steps` (instance; writes `business_profile.onboarding_status`, `onboarding_completed_at`, `trade`, `app_language`); in Mgmt: `registrations`, `config` `registration_state`, `rehearsal_link`. Tests: f-003-AT-01 to 36; not AT-21 to 24 and 27 (f-003.3), AT-26 (demo); AT-25 is mb-1-fda's; AT-17 needs an mb-1-fda form (tax_country). Decisions: adr-onboarding-resumability, adr-onboarding-data-schema-alignment (global: adr-onboarding-vs-settings-boundary, adr-onboarding-finality).

### f-004 Settings hub and business profile — common
- Home: shared-features/shared-f-004. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 one form, one tab per feature; 2 product's tabs in order; 3 roles checked, no Admin/Staff Settings; 4 every save audited, no credentials; 5 "Return to setup"; 6 fixed values read-only; 8 what the profile holds; 9 required profile fields; 10 logo type and 2 MB; 11 keys registered in `config`; 12 Mgmt-only keys; 13 `mgmt_endpoint`. Not applied: 7 (mb-1-fda has no Feature switches tab).
- Specification sections: 1.1 Opening Settings; 1.2 Tabs, column mb-1-fda: `business_profile`, `palette`, `hours`, `legal_ack`, `users`, `email`, `channels`, `webchat`, `approval`, `voice`, `ai`, `legal_pages`, `data`, `plan_billing`, `vault`, `setup`; 1.3 Business profile tab; 1.5 Settings kept as keys; 2 Server functions (not `get_feature_switches`, `set_feature_switch`); 3 Data flow; 4 Integrations (none); 5 Security; 6 Text and languages. Not 1.4.
- Tables (schema.md): `business_profile`, `config` (whole, all columns, per authoritative-schema "Authority"; keys of untaken features are never written). Tests: f-004-AT-01 to 18; not AT-07 (needs an mb-1-fda fixed value instead of System currency), 08, 13 (invoices), 16 (demo); AT-01 is written for mb-3-cs (run with mb-1-fda tabs). Decisions: none (global adr-onboarding-vs-settings-boundary).

### f-005 Dashboard and analytics — common
- Home: shared-features/shared-f-005. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 figures from summary tables; 2 hourly refresh, idempotent; 3 features write own figures; 5 recompute after imports (not sample clear); 6 cards per product and role; 7 period, change, trend; 8 Staff own, no Customers; 9 activity feed by role; 10 alerts, nightly 02:00, dismissable; 11 customer names link to record; 12 analytics to Owner, Manager; 13 PDF and CSV export, audited; 14 scheduled reports 06:00. Not applied: 4 (money figures: no f-032/f-034).
- Specification sections: 1.1 Summary task; 1.2 Cards: `bookings`, `show_rate`, `new_contacts`, `enquiries`, `response_time`, `follow_ups`, `stage_moves`, `approvals`, `ai_outcomes`, `errors`, `today`; 1.3 Alerts: `unanswered_enquiries`, `policy_values_changed`; 1.4 Analytics views: `revenue_by_service`, `revenue_by_practitioner` (bookings only), `channels`, `team_activity`; 2 Server functions; 3 Data flow; 4 Integrations (SES, Anvil PDF); 5 Security; 6 Text and languages.
- Tables (schema.md): `daily_summary`, `dashboard_alerts`, `report_schedules` (whole; `total_revenue` stays empty). Tests: f-005-AT-01 to 21; not AT-06 (money), 07 (sample data), money part of 21; AT-13 needs an mb-1-fda alert in place of lapsed customers. Decisions: none (global adr-data-access-patterns, adr-real-time-and-background-tasks).

### f-006 Ease of use, tooltips, help videos and language — common
- Home: shared-features/shared-f-006. Parts used by mb-1-fda: f-006.1, f-006.2, f-006.3, f-006.4 (all).
- Rules (scope.md): 1 five languages; 2 business language; 3 each user's language; 4 offered only when complete; 5 phrase keys, no finished text; 6 always-available controls; 7 tooltips on everything actionable; 8 help video menu; 9 video pop-up, English fallback; 10 videos on `media.mybizz.live`, no cookies; 11 listed videos exist before release; 12 natural task order, way back; 13 40% longer text; 14 tooltip text and Watch; 15 own tooltips switch. All rules apply; the Customer, WhatsUp, invoice and website clauses of 2, 3 and 15 have no mb-1-fda case.
- Specification sections: 1.1 Which language is used (not WhatsUp, Stripe rows); 1.2 Changing a language; 1.3 Tooltips; 1.4 Help video menu and pop-up; 2 Server functions; 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages.
- Tables (schema.md): none owned (`users.language`, `users.tooltips_on`, `business_profile.app_language`). Tests: f-006-AT-01 to 21; not 02, 04 as written (invoice, website, Customer), 19 (WhatsUp half), 21 (portal). Decisions: none (global adr-supported-languages).

### f-007 Help button, support tickets and feedback — common
- Home: shared-features/shared-f-007. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 Help button for every team member; 2 message types, screenshot, attached details; 3 no customer data unasked; 4 to Mgmt, outbox if unreachable; 5 Mgmt holds tickets; 6 own tickets, Owner all; 7 reply in app, email, notification; 8 response targets shown; 9 20 messages a day. Not applied: 10 (no demo app).
- Specification sections: 1.1 Sending a Help message; 1.2 The Help view; 2 Server functions (scheduled `send_help_outbox`); 3 Data flow; 4 Integrations (Mgmt via f-012); 5 Security; 6 Text and languages.
- Tables (schema.md): `help_outbox` (tickets live in Mgmt, `mb-5-mgmt` f-078). Tests: f-007-AT-01 to 18; not AT-13, AT-18 (demo). Decisions: none.

### f-008 Data, backups and history — common
- Home: shared-features/shared-f-008. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 client's own R2 bucket; 2 only `r2_service`, fixed folders; 3 nightly locked daily and weekly copies; 4 copy before each release; 5 manifest, daily check, monthly drill; 6 Mybizz restores on request; 7 history moves and deletion; 8 webhook payloads 10 years (see findings); 9 Owner views history; 10 export all as CSV; 11 exit export. All apply; media-library clause of 3, sample rows of 10 and 11, accounting export of 11 do not (no f-029, f-015, f-035).
- Specification sections: 1.1 Bucket folders (mb-1-fda: `backups/`, `history/`, `audit/`, `webhooks/`, `email/`, `whatsapp/media/`, `consents/`, `legal/`, `captures/` only if f-020 serves files, `exports/`); 1.2 Nightly run (moves: `activity_log`, `webhook_log`, `consents`, `email_messages`); 1.3 Pre-release copy and restore; 1.4 History view and export; 2 Server functions; 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages.
- Tables (schema.md): `storage_runs`, `data_exports` (uses `webhook_log`, `config` `r2_bucket`). Tests: f-008-AT-01 to 20; AT-13 and AT-19 are written on a Stripe webhook (use an mb-1-fda webhook); accounting export part of AT-17 no. Decisions: adr-client-r2-storage-and-exit-handover.

### f-009 Security and compliance — common
- Home: shared-features/shared-f-009. Parts used by mb-1-fda: none defined; used whole.
- Rules (scope.md): 1 role check, tables closed to browser; 2 rate limits in `rate_limits`; 3 no card data; 4 no sensitive data in logs; 5 failures and breaches to Mgmt; 6 client controller, Mybizz processor; 7 data requests, one-month deadline; 8 access and portability export; 9 registered erasure, re-applied after restore; 10 restriction stops messages and AI; 11 rectification by editing; 13 fresh second factor. Not applied: 12 (no customer portal). 3 holds trivially (no payments, Hard Rule 2).
- Specification sections: 1.1 Rate limiting; 1.2 Events to Mgmt; 1.3 Data requests (step 7 no); 2 Server functions (not `request_my_data`); 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages.
- Tables (schema.md): `rate_limits`, `data_requests` (uses `error_log`). Tests: f-009-AT-01 to 20; not AT-15 (portal); AT-05, 10, 11 are written on payments, invoices or sequences (use mb-1-fda records). Decisions: none (global: security-global, spec-security).

### f-010 Design system — common
- Home: shared-features/shared-f-010. Parts used by mb-1-fda: none defined; used whole (palettes, mode, `layouts` package, undescribed shared components).
- Rules (scope.md): 1 `m3` theme only, Roboto; 2 eight palettes; 3 client's palette, `professional_blue` default; 4 palette on every screen and embeds; 5 mode follows device; 6 WCAG 2.2 AA; 7 fixed status colours plus word; 8 selector preview; 9 admin compact, public generous, no CSS. All apply; public website and portal clauses of 4 and 9 have no mb-1-fda case (admin area, public Privacy/Terms pages, web form, webchat).
- Specification sections: 1.1 The palettes; 1.2 Applying the palette and mode; 1.3 Choosing a palette; 2 Server functions; 3 Data flow; 4 Integrations (none); 5 Security; 6 Text and languages; 7 Tone of text on shared screens (empty until Step 20).
- Tables (schema.md): none owned (`business_profile.palette`, `palette_updated_at`). Tests: f-010-AT-01 to 13; AT-06 on embeds and public pages only. Decisions: adr-dark-mode (global adr-ui-customization-approach).

### f-011 Hosting on a shared Mybizz application server (f-011.1) — common
- Home: shared-features/shared-f-011. Parts used by mb-1-fda: f-011.1 only.
- Rules (scope.md, "Rules"): 1 own container, database, database user; 2 one release image, staged rollout; 3 provisioning runner on every server; 4 resources raised automatically, never reduced; 5 per-client fair-use limits; 6 security headers from web server; 7 failures recovered; no data only on server. Not applying: 8-11 (Enterprise plan, platform applications only).
- Specification sections (specification.md): 1 Behaviour (rows 1-7); 1.1 What the instance's own code does, step 1 (step 2 is the Enterprise test copy; see Findings B1); 2 Server functions (`is_test_copy`, B1); 4 Integrations; 5 Security (Isolation, Runner, Headers). Section 6 (test-copy banner) not needed. Design: [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) sections 1-11 (not 12).
- Tables (schema.md): none (Mgmt holds server records). Tests: tests.md AT-01 to AT-09; not AT-10 to AT-15. Decisions: adr-automatic-resizing.md (also adr-global/adr-fair-use-limits, adr-client-instance-architecture).

### f-012 Mybizz management app (`mb-5-mgmt`) looks after the instance — common
- Home: shared-features/shared-f-012. Parts used by mb-1-fda: whole feature (instance side).
- Rules (scope.md, "Rules"): all apply: 1 four channels, no other; 2 bearer-token management endpoint; 3 features register actions; audit each; 4 suspension changes account state only; 5 event push through outbox; 6 event push token; Mgmt holds hash; 7 no credentials or customer data sent; 8 heartbeat every 15 minutes, daily usage; 9 instance requests, 10/30-second wait; 10 error threshold events.
- Specification sections (specification.md): 1.1 The management endpoint; 1.2 The event push; 1.3 Instance requests; 1.4 The error threshold; 1.5 The heartbeat; 2 Server functions; 3 Data flow; 4 Integrations; 5 Security. Not for mb-1-fda: demo-token sentence (1.3 step 5), `change_plan` (no annual or Enterprise plan), f-023 and f-033 mentions.
- Tables (schema.md): `mgmt_outbox` (uses `config`, `error_log`, `activity_log`). Tests: tests.md AT-01 to AT-15. Decisions: adr-mybizz-management-visibility.md.

### f-013 Plan, billing and referrals (f-013.1) — common
- Home: shared-features/shared-f-013. Parts used by mb-1-fda: f-013.1 only (Monthly plan, with the Plan and billing tab). £45 a month (adr-tiers-model).
- Rules (scope.md, "Rules"): 1 Paddle Merchant of Record, market-currency prices; 2 Paddle takes payments; instance never calls it; 3 Mgmt acts on every notification; 4 7 days full, suspended day 7, exit day 37; 5 team page blocked; customer sending stops day 31; 6 Plan and billing tab, Owners only; 7 plan change needs fresh second factor (nothing to change to in mb-1-fda, B3); 14 test/own client shows no subscription. Not applying: 8-9 (annual plan), 10-13 (referrals).
- Specification sections (specification.md): 1.1 Prices in Paddle (monthly only, no assisted setup); 1.2 How a client pays; 1.3 Paddle's notifications to Mgmt; 1.4 Changing the plan (nothing offered, B3); 1.6 A client that does not pay; 1.7 The Plan and billing tab (steps 1 date only, 3, 4, 6); 1.8 The suspended pages; 2 Server functions (not `get_referral_kit`); 3 Data flow (not the referral switches); 4 Integrations; 5 Security; 6 Text and languages. Not: 1.5 Referral credits.
- Tables (schema.md): `plan_summary` (uses `config.account_state`; referral keys of `business_profile` unused).
- Tests: tests.md AT-01 to AT-09, AT-13, AT-18, AT-19, AT-20, AT-22. Not: AT-10 to AT-12, AT-14 to AT-17, AT-21. Where a test names the public website and portal, mb-1-fda reads the channels (B2).
- Decisions: adr-client-billing-merchant-of-record.md; adr-plan-summary-display-text.md.

### f-014 Demo and trial (f-014.2) — common
- Home: shared-features/shared-f-014. Parts used by mb-1-fda: f-014.2 only (Trial on Mybizz's own front desk). No demo app, no sample data, no demo mode.
- Rules (scope.md, "Rules"): 1 no free trial or money-back guarantee (see B4); 11 `mybizz.fda.mybizz.live` normal instance, tried from `mybizz.live`; 12 Mybizz is controller of those enquiries. Not applying: 2-10, 13-15 (demo app, f-014.1).
- Specification sections (specification.md): 1.4 Mybizz's own front desk. Not: 1.1-1.3, 1.5, 2-6 (demo only; `is_demo` returns False in every instance, B1).
- Tables (schema.md): none. Tests: tests.md AT-01, AT-15, AT-20; AT-06 (client instance refuses demo functions) only if those functions are built. Not: AT-02 to AT-05, AT-07 to AT-14, AT-16 to AT-19, AT-21 to AT-26.
- Decisions: adr-no-free-trial.md.
- No App 1 code of its own beyond what f-020, f-044 and f-026 give: it is an instance set-up.

### f-016 CRM: contacts, leads and lead stages (adapted) — common
- Home: shared-features/shared-f-016 plus adaptation mb-1-fda-project-library/features/mb-1-fda-f-016-a (read together; adaptation owns no table).
- Rules (scope.md, "Rules"): 1 one `contacts` row per person; 2 match by email, then phone; 3 status and lifecycle (bookings only here); 4 consent and `do_not_contact`; 5 one timeline, never edited; 6 every `contacts` link registered; 7 role access to contacts (no customer portal); 8 merge, strictest privacy wins; 9 delete only without linked records; 10 CSV import and export; 11 fixed lead stages; 12 team moves, assigns, archives leads. Not applying: 13-14 (segments; adaptation rule 1).
- Adaptation rules (f-016-a scope.md): 1 no segments; 2 front desk moves `responded`, `meeting_booked`, `stalled`; 3 email or telephone required; 4 `company` text column only; 5 all else unchanged.
- Specification sections (specification.md): 1.1 Finding and creating contacts; 1.2 Status, lifecycle and totals (steps 1 and 3, no payments or segment counts); 1.3 The timeline; 1.4 Links, merge and delete; 1.5 Import and export (no segment export); 1.6 Leads; 1.8 Personal data; 2 Server functions (not the segment functions, `record_contact_payment`, the f-022 assist or f-023 registrations); 3 Data flow; 5 Security; 6 Text and languages. Not: 1.7 Segments.
- Tables (schema.md): `contacts`, `contact_counter`, `contact_events`, `leads`. Not `segments`. Columns linking to tables not applied are left out (`company_id` on both, `landing_page_id`; authoritative-schema "Rules").
- Tests: shared tests.md AT-01, 02, 03, 05, 06 (no receipt), 08, 09, 10, 12, 13, 15, 16 (by contact ids), 17, 19 (no payment records), 20; AT-14 with a booking in place of an invoice. Not: AT-04, 07, 11, 18, 21 (no marketing, see B6), 22, 23. Plus f-016-a tests.md AT-01 to AT-10.
- Decisions: none in the folder (adr-global/adr-single-contacts-table; shared-f-020 adr-lead-capture-simultaneous-creation).

### f-018 Email on Amazon SES (f-018.1 forwarding, f-018.2 sending) — common
- Home: shared-features/shared-f-018. Parts used by mb-1-fda: f-018.1 and f-018.2. Not f-018.3 (domain mailboxes, team inbox).
- Rules (scope.md, "Rules"): 1 all email through SES, one tenant each; 2 Mgmt creates SES resources and keys; 3 forwarding mode only; 4 SES endpoints check signature and topic; 5 one inbound address `{instance}@in.fda.mybizz.live`; 6 virus deleted, spam held, nothing silent; 7 forwarded email becomes an enquiry (f-048); 8 one `send_email`; domainless reply address (B7, B8); 9 stop checks before every send; 10 bounce/complaint suppression (no marketing unsubscribe); 12 fair-use pause; 13 90-day log, volume to Mgmt; 19 personal data, suppressed stays suppressed; 20 Owner/Manager edits automatic email wording. Not applying: 11 (no marketing, Hard Rule 1), 14-18 (f-018.3; but see B9 for 17 and 18).
- Specification sections (specification.md): 1.1 Set-up (not the MX/mailboxes steps); 1.2 Receiving; 1.3 Sending (no `team` or `marketing` kinds); 1.4 Sending events and unsubscribe (steps 1, 2, 4; not 3); 1.6 Storage; 1.7 Personal data and usage; 1.8 Email templates; 2 Server functions (`get_email_settings`, `set_email_mode`, templates, `send_email`, `get_template`, `/_/api/email/inbound`, `process_inbound`, `/_/api/email/events`, `email_pause`, `purge_trash_and_spam`, `retry_ses_events`); 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages. Not: 1.5 The team inbox, `register_assist("email_reply")` (decision 47), unsubscribe endpoint.
- Tables (schema.md): `email_config`, `email_log`, `email_messages` (column `address_id` left out), `email_suppressions`; `email_templates` (authoritative schema). Not `email_addresses`.
- Tests: tests.md AT-01 to AT-08, AT-10, AT-11, AT-19, AT-21 to AT-26 (marketing and mailbox clauses dropped); AT-17 and AT-18 per B9. Not: AT-09, AT-12 to AT-16, AT-20.
- Decisions: none in the folder; adr-global/adr-amazon-ses-email-and-crm, adr-fair-use-limits; research.md section 3 (two checks to make in the AWS account).

### f-020 Lead capture forms (f-020.1 enquiry form) — common
- Home: shared-features/shared-f-020. Parts used by mb-1-fda: f-020.1 only (the Mybizz-website contact page does not exist in mb-1-fda).
- Rules (scope.md, "Rules"): 1 contact and lead in one call; 2 source recorded; 3 unticked consent box, Privacy Policy link (consent box conflicts with Hard Rule 1, B6); link needs a published policy (B10); 4 hidden field, 3 seconds, 5 an hour; 5 name, email or telephone, 1,000-character message; 6 one line of code, listed domains only; 7 enquiry reaches f-048 as web form message; 12 daily views, submissions, spam; 13 "Temporarily unavailable" when closed; 14 business language, five languages. Not applying: 8-11 (f-020.2, capture forms and landing pages).
- Specification sections (specification.md): 1.1 The line of code; 1.2 Submitting (`submit_enquiry`; not steps 1's `submit_capture` or 5); 1.4 Figures; 1.5 Personal data and sample rows; 2 Server functions (`submit_enquiry`, `get_website_code`, `/_/api/embed.js`, `/_/embed/form`); 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages. Not: 1.3 Capture forms.
- Tables (schema.md): `capture_metrics` (column `capture_id` left out: it links to `lead_captures`). Not `lead_captures`. Uses `contacts`, `leads`, `messages`, `rate_limits`, `config.allowed_origins`.
- Tests: tests.md AT-01, AT-03 to AT-07, AT-12, AT-14, AT-15 (consent clauses per B6), AT-17. Not: AT-02, AT-08 to AT-11, AT-13, AT-16.
- Decisions: adr-lead-capture-simultaneous-creation.md.

### f-021 Tasks, follow-up and automation (f-021.1 follow-up) — common
- Home: shared-features/shared-f-021. Parts used by mb-1-fda: f-021.1 only. No tasks, no automation rules.
- Rules (scope.md, "Rules"): 1 quiet open lead gets drafted follow-up (B12); 2 stops on reply, opt-out, restriction, attempts, then `stalled`; 3 no marketing consent needed; never while closed; 4 WhatsApp template outside 24 hours, after YES; 5 post-meeting draft for assigned team member; 17 user, business or customer language, five languages. Not applying: 6-9 (f-021.2 tasks), 10-15 (f-021.3 automation), 16 and 18 (tasks and runs only; mb-1-fda holds neither).
- Specification sections (specification.md): 1.1 Follow-up (with the `follow_up` setup-step check; see B11, B12); 1.3 Business events, steps 3-4 only (`fire_event` does nothing beyond 1.1 step 6); 2 Server functions, server-only `reset_followup`, `start_followup`, `run_followups`, `register_event`/`fire_event`; 3 Data flow (`leads`, `config` rows); 4 Integrations; 6 Text and languages. Not: 1.2, 1.4, 1.5.
- Tables (schema.md): none; uses `leads.next_action_at`, `leads.followup_count` (B11), `config.followup_delay_hours`, `config.followup_max_attempts`. Not `tasks`, `automation_rules`, `automation_runs`.
- Tests: tests.md AT-01 to AT-06 (no sample or demo cases). Not: AT-07 to AT-22. Plus f-016-a-AT-04 and AT-09.
- Decisions: none.

### f-022 AI layer and assists, client's own key (f-022.2 to .10, .15) — common
- Home: shared-features/shared-f-022. Parts used by mb-1-fda: f-022.2 to f-022.10 and f-022.15 (own OpenRouter key, helper, menu, preselection, copy, insert, bio, service description, FAQ, terms explainer).
- Rules (scope.md, "Rules"): 1 one AI layer, every call recorded; 2 no restricted people; minimum fields; 3 nothing saved or sent without action, except f-049; 7 one helper button, floating panel; 8 features register assists; 10 business language or user's language; 12 client's key in Vault, zero data retention; 13 Fast, Balanced, Premium presets; 14 monthly US-dollar ceiling; fallback to team; 15 usage page; 16 no sample rows publicly (no f-015 here); 17 failed call shown and recorded; 18 daily counts, no content; 19 helper on client's key; 20 assist menu; 21 preselection; 22 copy; 23 edit, insert, replace, append; 24 bio writer; 25 service description; 26 FAQ drafts; 31 terms explainer. Rules 4-6: only for f-045 voice calls through Mgmt's gateway. Not applying: 9, 11, 27-30, 32-45 (parts not taken; no demo).
- Specification sections (specification.md): 1.1 The AI layer (OpenRouter branch); 1.2 The AI helper and assists (steps 1-3, 5, for `bio`, `service_description`, `faq`, `terms_explained`); 1.3 The client's own key; 1.4 Figures; 1.5 The assists (steps 1-3); 2 Server functions (not `first_website_text`); 3 Data flow; 4 Integrations (OpenRouter); 5 Security; 6 Text and languages. Not: 1.6, 1.7, 1.8.
- Tables (schema.md): `ai_usage` (uses `config.ai_preset`, `ai_monthly_ceiling`, `ai_fallback`; the Vault).
- Tests: tests.md AT-01, AT-04, AT-10, AT-12 to AT-16, AT-18 to AT-20, AT-23 to AT-27, AT-30 (absence half), AT-32. Not: AT-02, 03, 05 to 09, 11, 17, 21, 22, 28, 29, 31, 33 to 46. Restriction (rule 2) then has no mb-1-fda test (B19).
- Decisions: none in the folder; research.md section 3 (B18). Server tasks `front_desk_draft` and `followup` use `ai_request` (f-048, f-021).

### f-026 Clause Builder, legal acknowledgement and consent records — common
- Home: shared-features/shared-f-026. Parts used: f-026.1, .2, .3. Not .4 (cookie banner).
- Rules: 1 client owns optional policies; 2 create named or standard policy (Privacy, Terms only); 3 pick, copy, edit clauses; 4 read-only suggestions, five languages, values alert; 6 publish raises version, keeps copy; 7 public page per published policy; 8 Owner acknowledgement, once, instance and Mgmt; 9 one unticked acceptance box; 10 new version accepted again (next agreement only); 11 forms link Privacy Policy, record shown; 12 record every acceptance and notice; 17 five languages.
  - Not: 5 (cookie clause suggestion; no Cookie Policy), 13 to 16 (f-026.4). Also not: the portal half of 10, the cookie records of 12.
  - mb-1-fda agreement point (specification 1.4 step 3 asks each product to list them): booking (f-031 rule 16). Enquiry form and webchat details form are rule 11 notices.
- Specification: 1.1 Policies and clauses (not step 4); 1.2 Publishing and the public pages (no f-027 footer); 1.3 Legal acknowledgement; 1.4 Acceptance and notices (not step 4); 1.6 The consent record (not record_cookie_choice); 2 Server functions; 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages; Appendix B. Not 1.5, not Appendix A.
- Tables: policies, policy_clauses, clause_library, consents.
- Tests: AT-01 to 04, 06 to 12, 14, 15, 21 (not cookie files), 23 to 25. Not 05, 13, 16 to 20, 22.
- Decisions: decisions/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture.md.
- Product content: [[[mb-1-fda-project-library:legal-local/legal-policies]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/legal-local/legal-policies.md) section 7 (7.1 Privacy clause, 7.2 AI line, 7.3 consent line).

### f-031 Booking and scheduling — trade
- Home: shared-features/shared-f-031. Parts used: f-031.1, .2, .6. Not .3, .4, .5.
- Rules: 1 server computes free times; 2 assigned member first, becomes assigned; 3 meeting types, video links; 4 no double booking; 5 statuses, never deleted; 6 free booking confirmed at once; 7 invite, manage link, two reminders; 8 reschedule or cancel by link; 10 calendar, Staff own only; 11 optional Google busy-time sync; 14 recurring, at most 12 months; 16 acceptance, source, contact.
  - Not: 9 (refunds; no payments), 12 (.3), 13 (.4), 15 (price rules of other products). Also not: room/equipment/places wording in 1 and 4, paid path in 6 and 14, portal in 8.
- Specification: 1.1 Set-up; 1.2 Free times; 1.3 Booking (no payment, f-037, voice form, "Create your account"); 1.5 Statuses; 1.6 Reschedule and cancel (manage link only, no refunds); 1.7 Reminders; 1.8 Google Calendar; 1.9 step 3 Recurring; 1.11 The calendar; 1.12 Figures (summaries, f-012 usage, f-016, f-009, f-003 `team` check, f-021 events, f-026; not f-023, f-025, f-029, f-036, f-037, sample rows; of the assists only service_description); 2 to 6. Not 1.4, 1.10, 1.9 steps 1 and 2.
- Tables: services, availability_rules, availability_exceptions, booking_metadata_schemas, bookings, service_performance, practitioner_performance, calendar_connections, recurring_series. Not group_sessions, resources. Link columns to tables mb-1-fda does not apply are left out (authoritative-schema.md rule).
- Tests: AT-01 to 09, 13 to 16, 20 to 24, 28, 30 to 32, 36, 38. Not 10 to 12, 17 to 19, 25 to 27, 29, 33 to 35, 37.
- Decisions: no folder (suite decisions 13 and 26). Open provider checks: research.md section 3 (Meet link on an app-made calendar; watch on a moved event).
- Design note: the nav (architecture reference section 9) has no "Services" item; put service set-up under Knowledge or Settings.

### f-043 Knowledge, FAQs and saved replies — common
- Home: shared-features/shared-f-043. Parts: .1 knowledge pack, .2 FAQs, .3 saved replies (all).
- Rules: 1 pack from approved records only; 2 independent claim check; 3 FAQ draft, approved, archived; 4 approved saved replies, placeholders; 5 one-click Save to FAQs; 6 faq assist saves drafts; 7 business language, answer in customer's; 8 who approves and proposes. All apply.
- Specification: 1.1 The knowledge pack (no sample rows clause); 1.2 FAQs; 1.3 Saved replies; 2 to 6.
- Tables: faqs, saved_replies (reads business_profile, services).
- Tests: AT-01, 02, 04 to 19. Not 03.
- Decisions: none in folder (suite 17, 26).
- Marking note: reads f-031 `services` and free times (trade). Under adr-common-and-trade-modules decision 4, mb-1-fda records this plug-in point in its own ADR.

### f-044 Webchat channel — common
- Home: shared-features/shared-f-044. Parts: .1, .2, .3 (all).
- Rules: 1 one line of code, allowed domains; 2 AI line and Privacy link; 3 window language; 4 session key, 30 days; 5 f-048 answers under approval mode; 6 ask contact details, no marketing consent; 7 team reply ends autonomy; 8 rate limits, quiet refusal; 9 purge anonymous chats; 11 WCAG 2.2 AA. Not 10 (sample rows).
- Specification: 1.1 Chat bubble and window; 1.2 Conversation; 1.3 Contact details and follow-up; 2 to 6.
- Tables: webchat_sessions; config keys webchat_*, allowed_origins (f-004).
- Tests: AT-01 to 15, 17 to 19. Not 16.
- Decisions: none in folder. Relies on spec-client-instance-hosting (embed path headers).

### f-045 Voice in webchat — common
- Home: shared-features/shared-f-045. Parts: .1, .2.
- Rules: 1 Owner/Manager switches voice on; 2 notice before first recording; 3 Groq through Mgmt gateway, no audio; 4 Polly in reply's language, browser fallback; 5 visitor toggles speech, Play button; 6 60 seconds, rate limits; 7 no microphone, typing works; 8 no voice cloning. All apply except the demo-mode part of 6.
- Specification: 1.1 Settings; 1.2 Speaking to the chat (no demo check); 1.3 Spoken replies; 2 to 6.
- Tables: none (webchat_sessions.voice_used, messages.metadata.voice, ai_usage, config webchat_voice_enabled and natural_voice_name).
- Tests: AT-01 to 13, 15 to 17. Not 14.
- Decisions: none in folder (suite 17, 21, 26, 50).
- Design note: default voices are in f-023 specification 1.8, a feature mb-1-fda does not take; the design doc carries that voice table as part of f-045.

### f-046 WhatsApp channel — common
- Home: shared-features/shared-f-046. Parts: .1, .2, .3.
- Rules: 1 hidden until Mgmt switches on; 2 Embedded Signup, client's account; 3 app secret stays in Mgmt; 4 all inbound via f-048, media; 5 24-hour window, four utility templates; 6 YES consent, STOP ends all; 7 business questions only; 8 failures raise high-priority item; 9 disconnect deletes token. All apply.
- Specification: 1.1 Connecting the number; 1.2 Receiving messages; 1.3 Sending replies; 1.4 Templates; 2 to 6.
- Tables: whatsapp_templates (also channel_status, messages of f-048).
- Tests: AT-01 to 21. Depends on mb-5-mgmt f-070, f-074, f-077, f-079.
- Decisions: none in folder. research.md section 3: Embedded Signup and template categories to confirm.

### f-047 SMS channel — common
- Home: shared-features/shared-f-047. Parts: .1, .2, .3.
- Rules: 1 client's Android phone, Vault details; 2 encrypted send, signed time-checked webhooks; 3 inbound via f-048; 4 one number, 640 characters; 5 STOP ends all texts; 6 15-minute health check; 7 carrier and install notice; 8 disconnect. All apply.
- Specification: 1.1 Connecting the phone; 1.2 Receiving and sending; 1.3 Phone health; 2 to 6.
- Tables: none (channel_status, messages, Vault smsgate_*).
- Tests: AT-01 to 17.
- Decisions: none in folder. research.md section 3: event signatures and install to confirm.

### f-048 Enquiry handling — common
- Home: shared-features/shared-f-048. Parts: .1 to .4.
- Rules: 1 store first, ignore repeats; 2 12-second burst; 3 opt-out words, immediate; 4 match or create contact, lead; 5 AI proposes, application validates; 6 five languages else English; 7 no AI when restricted or capped; 8 spam list, release; 9 urgent and high-value notify; 10 same channel, 40/hour, AI line; 11 timeline, erased with person. Not 12 (sample rows).
- Specification: 1.1 Intake; 1.2 Customer and lead (not step 5); 1.3 Understanding and drafting (step 7: mb-1-fda redraft runs draft_enquiry); 1.4 Routing and sending; 1.5 Timeline and personal data; 2 to 6.
- Tables: channel_status, messages, pending_bursts.
- Tests: AT-01 to 24, 26. Not 25.
- Decisions: none in folder (suite 17, 26, 47).
- Marking note: passes `service_id` (trade) into leads; record under the same ADR as f-043.

### f-049 Approval modes and action queue — common
- Home: shared-features/shared-f-049. Parts: .1, .2.
- Rules: 1 three modes, approve-before-send default; 2 mode and one-to-one pledge; 3 autonomy: approved fixed texts only; 4 review-marked never auto-sent; 5 one-click actions, edits kept separate; 6 queue holds everything, nothing silent; 7 high priority after 24 hours; 8 role visibility. Not 9 (sample rows).
- Specification: 1.1 Approval modes; 1.2 The approval screen; 1.3 The action queue (home screen); 2 to 6 (no f-023 briefing line).
- Tables: action_queue.
- Tests: AT-01 to 17, 19, 20. Not 18.
- Decisions: none in folder (suite 17).

### 14.11 Decisions settled in this run

Technical decisions that close the gaps and conflicts found. Where one changes a `PLG`, Mgmt or `data-mybizz-mgt` document, the change is listed in `planned-work/design-corrections.md`. D13, D15 and D16 are `trade`; all others are `common`.

| # | Decision |
|---|---|
| D1 | Own email domain: a Settings, Email section (Owner) asks Mgmt to create the Amazon SES identity, shows the records to add at the client's DNS provider and checks them |
| D2 | Domainless sender: Mgmt creates the shared `reply.fda.mybizz.live` identity once; each client's key sends only from its own address |
| D3 | `front_desk_high_value` is a plain number compared with the budget figure as written, with no currency; "from" prices are the client's own text |
| D4 | The home screen of a team member is the action queue |
| D5 | The wizard step `ai_line` follows `business_profile`, so the AI helper can write the profile, services and FAQs |
| D6 | Message-channel webhook payloads are not kept; the `messages` row is the record |
| D7 | The restore drill uses a scratch instance on the client's own server; AR 4.5 is corrected |
| D8 | Mybizz-FDA clients grant Cloudflare R2 access only |
| D9 | Registration names and links the Terms, Privacy Policy, Acceptable Use Policy and Data Processing Agreement |
| D10 | Tables with no feature folder that Mybizz-FDA applies: `webhook_log`, `error_log`, `notifications`, `email_templates`, `delivery_logs`; `user_preferences` when a feature it takes uses it (schema step confirms each) |
| D11 | Tests of parts not taken are replaced by equivalents on Mybizz-FDA's own entries (OpenRouter, SMSGate, WhatsApp webhook, `unanswered_enquiries`); sample, demo and test-copy checks are not built |
| D12 | Email opt-out is read from the subject and the first line of new text, with quoted text and signature removed |
| D13 | Public booking pages are `/book` and `/book/{team member}`; a reply carries a signed link holding lead and channel; `bookings` records that channel. The link is signed by the server, expires, is checked server-side and discloses no contact data |
| D14 | The instance's public pages are Privacy Policy, Terms, booking, manage-booking and holding pages, with their own footer linking the published policies |
| D15 | A booking message awaiting approval expires at the booking's start or cancellation |
| D16 | Admin and Staff see `booking_changed` items assigned to them |
| D17 | Only the Privacy Policy text is offered as an editable clause (with one sentence on the stored chat key); the AI line and consent line are fixed screen texts in five languages |
| D18 | No marketing consent box: the product sends no marketing |
| D19 | `leads.followup_due_at` times follow-ups, separate from the team's `next_action_at`; only `new_enquiry`, `responded` and `proposal_quote` leads are followed up |
| D20 | The embed endpoint sets its own `Content-Security-Policy`; Caddy leaves it off `/_/embed/*` |
| D21 | The heartbeat also reports channel status and the AI fallback state |
| D22 | The AI monthly ceiling state clears on the first AI request or hourly run of a new month |
| D23 | A restricted contact's enquiry is never sent to the AI, with a test for it |
| D24 | Email purge and archive rules (f-018 rules 16 to 18) apply to forwarding mode |
| D25 | `change_plan` answers `plan_not_offered`; no button is shown |
| D26 | Package set adds `auth` and the server and client modules of Vault, data, help, billing and policy pages to AR 7 |
| D27 | `authoritative-schema.md` is the suite file in `PLG/docs-platform/`; table detail is in each feature's `schema.md` |
| D28 | Mybizz-FDA's Data Processing Agreement names Ubicloud (database) and Cloudflare (DNS, proxy and firewall); client records are kept 10 years |
| D29 | Webchat shows the opt-out confirmation on screen; no confirmation email is sent |
| D30 | The web form and webchat stay off until the client has published a Privacy Policy |
| D31 | Mybizz's terms state that replies needing approval wait while the team area is suspended for non-payment |

## 15. Canonical Sources

Read in this step. Project documents, in full: `C`, `AR`, `docs-local/mb-1-fda-architecture-explainer.md` (plain account), `docs-local/DESIGN.md` (look), `legal-local/legal-policies.md` (client notices), `AGENTS.md` and `README.md` (library rules), `adr-local/`, `features/mb-1-fda-f-016-a/` (the adaptation). Feature and standards files, by reading group, with what the design takes:

### 15.1

- p/docs-local/mb-1-fda-concept.md: intent, hard rules, feature list. p/docs-local/mb-1-fda-architecture-reference.md: build standard.
- g/docs-platform/project-suite-scope/mybizz-feature-register.md: parts per feature. g/adr-global/adr-common-and-trade-modules.md: marking (all ten common).
- g/shared-features/shared-f-001 to f-010: scope, specification, schema, tests, decisions, readme (f-001, f-002, f-003 research too): the sections above.
- g/docs-platform/authoritative-schema.md (rules, table list): whole tables, non-feature tables.
- g/specifications-global/spec-client-app-and-deploy §6: common scheduled tasks. spec-regulatory-compliance-baseline: retention, offboarding. spec-ui-standards §12: always-available controls. Line searches only: spec-client-activation-runbook, spec-observability, spec-client-instance-hosting.
- Checked for findings (searches or short parts): shared-f-018, f-021, f-022, f-026, f-031, f-043 to f-048; m/concept, m/features f-070, f-071, f-073, f-076; fda-legal-policies.md.

### 15.2

- mb-1-fda-concept.md — intent, hard rules, feature wording.
- mb-1-fda-architecture-reference.md — build standard, scheduled tasks, hosting, limits.
- mb-1-fda-architecture-explainer.md — searched for domain wording only.
- features/mb-1-fda-f-016-a (readme, scope, tests) — the adaptation.
- [[[mb-1-fda-project-library:adr-local/adr-no-annual-plan-and-no-referral-credit]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/adr-local/adr-no-annual-plan-and-no-referral-credit.md); [[[mb-1-fda-project-library:wip/context-migration-map]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/wip/context-migration-map.md).
- adr-common-and-trade-modules.md — common/trade marking (all nine are common).
- mybizz-feature-register.md — parts taken.
- shared-f-011, 012, 013, 014, 016, 018, 020, 021, 022: scope, specification, schema, tests, decisions, research where present.
- spec-client-instance-hosting.md — f-011 design. spec-client-app-and-deploy.md section 6 — common scheduled tasks.
- adr-fair-use-limits.md, adr-tiers-model.md — limits and price.
- authoritative-schema.md (Rules) — unapplied link columns, money and column rules.
- fda-legal-policies.md (searched: 1.6, 6) — non-payment and cancellation wording.
- Parts of shared-f-003, 026, 031, 044, 045, 048, 049 and mb-5-mgmt f-070, f-071, f-073 — to verify findings.

### 15.3

- mb-1-fda-concept.md: hard rules, feature wording, public pages, context list.
- mb-1-fda-architecture-reference.md: build standard, scheduled tasks, packages, navigation.
- [[[mb-1-fda-project-library:legal-local/legal-policies]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/legal-local/legal-policies.md) (section 7 and searches): client legal texts.
- [[[mb-1-fda-project-library:features/mb-1-fda-f-016-a/scope]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/features/mb-1-fda-f-016-a/scope.md) (opt-out line only): no change to do-not-contact.
- mybizz-feature-register.md: parts taken.
- adr-common-and-trade-modules.md: marking.
- authoritative-schema.md (rules section only): omitted link columns.
- shared-f-026: scope, specification, schema, tests, decision ADR, readme, research: policies, acknowledgement, consents.
- shared-f-031: scope, specification, schema, tests, research, readme: booking design.
- shared-f-043, 044, 045, 046, 047, 048, 049: scope, specification, schema (where present), tests, readme, research (where present).
- Excerpts only: f-003 specification 1.3 to 1.6 (go-live, steps); f-004 specification 1.2 and schema keys (tabs, config); f-016 scope rule 4; f-018 specification (searches); f-022 schema and scope (ai_usage); f-023 specification 1.8 (voices); f-027 specification (routes).

### 15.4

- LIB docs-local\mb-1-fda-concept, mb-1-fda-architecture-reference: intent, stakeholders, build standard.
- LIB adr-local\adr-no-annual-plan...; legal-local\legal-policies: local decision; customer notices.
- PLG policy-global: common-aspects (§1), security-and-data-governance, anvil-first-development, documentation-and-decisions, testing-and-quality (binding rules).
- PLG adr-global: all in §4; adr-shared-selling-module opening only; other skipped ADRs by name only, except adr-onboarding-vs-settings-boundary, adr-payment-security-boundary-vault, adr-strict-one-way-schema-dependency (read to confirm skip).
- PLG specifications-global: regulatory-compliance-baseline (§3), security-architecture, security, client-instance-hosting, client-app-and-deploy, client-activation-runbook, deployment, five-app model, api-specification, observability, integration, translation, notification-system (first part).
- PLG docs-platform\authoritative-schema (table rules; `webhook_log`, `notifications` and log tables), feature register (parts).
- PLG docs-standard-global\docstd-business-requirements-document: stakeholder and risk form.
- PLG shared-features (parts): f-002, f-009, f-026 scopes; f-003 spec 1.4; f-043, f-045, f-046 (research), f-048, f-049, f-044, f-022 lines checked.
- data-mybizz-mgt business\mybizz-fda: business plan, operations plan, legal policies; mybizz-live adr-company-compliance, business-setup (ICO).
- mb-5-mgmt library: f-080 scope, f-070 rule 7, f-079 ZDR, f-071 DNS (lines).
- GBrain: two queries; readiness-audit\report-mb-1-fda (READY, no open questions).
