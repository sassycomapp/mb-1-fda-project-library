---
title: "mb-1-fda-design-doc-app1"
updated: "2026-12-27"
doc-id: "mb-14ba93a3"
type: record
aliases: ["mb-14ba93a3"]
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

| # | Aspect | Mybizz-FDA | Met in the architecture |
|---|---|---|---|
| 1 | Five apps, never multi-tenant | Shared | 23.1, 23.9; boundary B15 of the threat model |
| 2 | Client instance hosting | Shared | 23.14 |
| 3 | Configuration, never code | Shared | 23.5 |
| 4 | Schema up front, additive | Shared | 23.2 |
| 5 | Secrets in the Vault | Shared | 23.6, section 24 |
| 6 | Payments, webhooks, outbound calls | Deviating: no payments (Hard Rule 2); webhook and call rules shared (`adr-local/adr-no-payments-and-no-money-records`) | 23.6, 23.7 |
| 7 | Email on Amazon SES | Deviating: forwarding and sending only, no mailboxes or marketing email (`adr-local/adr-conversation-only-email`) | 23.4, 23.6 |
| 8 | Client storage and exit | Shared | 23.10 |
| 9 | Management and health | Shared | 23.9 |
| 10 | Background work and polling | Shared; one 12-second burst wait | 23.8, D43 |
| 11 | Access, currency, time | Deviating on currency only: no money records, no system currency (`adr-local/adr-no-payments-and-no-money-records`) | 23.4 (`server_auth/access`), 23.12, `access-matrix.yaml` |
| 12 | Compliance | Shared; no PCI DSS, no cookie banner (no payments, no public website) | Section 16, incident response plan |
| 13 | User interface | Shared | Section 14, forms in `access-matrix.yaml` |
| 14 | Reference platforms | Shared: the aspect is optional and none is taken | 23.13 |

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
| D32 | Approve, edit-and-send and reject act on a draft inside one transaction and only while its status is `draft`; a second caller is told the reply is already handled, and one reply is sent once. A refused or failed send leaves the queue item open with the reason |
| D33 | A scheduled task every 5 minutes takes up inbound messages still `received` after 5 minutes (a background task lost to a restart or failure) and processes them once more; a second failure raises an `ai_error` item, so no enquiry waits unseen |
| D34 | A new inbound message in a conversation with a waiting draft marks that draft `superseded` and drafts one reply covering both |
| D35 | Every time a reply waits for approval, an email goes at once to the person assigned, else `front_desk_assignee`, else every Owner (f-018 system email). It is never delayed or bundled, holds no enquiry text or customer detail, only a link, and an urgent enquiry's notice counts as it |
| D36 | Healthcare providers that need medical certification (such as HIPAA, HDS or C5) are not served. Massage, fitness and similar businesses are served. A health detail a customer mentions is handled as Personal data; medical records are banned |
| D37 | `leads.service_id` (a link to the trade table `services`) breaks `adr-common-and-trade-modules` decision 2, so `leads` holds the service as `service_key`, a string with no link |
| D38 | A send is claimed inside the approval transaction and made after it commits; an unknown outcome raises an item and the reply is never resent by the system |
| D39 | Looking up a provider message id and storing it happen in one transaction; hourly send counters are checked and raised the same way |
| D40 | `messages` carries `claimed_at`; a task claims a message in a transaction before processing it, and the sweep takes only unclaimed or stale ones |
| D41 | Caddy trusts a forwarded client address only from Cloudflare's published ranges; per-address limits count that address |
| D42 | One module, `server_shared/intake`, verifies, de-duplicates, records and dispatches every inbound delivery |
| D43 | The burst wait holds no transaction and no unread search |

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

## 16. Data Inventory

The client is the controller and Mybizz the processor of everything here, except rows marked "Mybizz". "Team" = Owner, Manager, Admin, Staff. "Own" = only the records f-016 rule 7, f-031 rule 10 and f-049 rule 8 give Staff. "Contact life" = kept until the person is erased (f-009) or the instance is removed. Everything also sits in the client's locked backups (7 daily for 7 days, 4 weekly for 28 days) and, at exit, in the client's bucket. Levels: spec-security-architecture section 4.

| Data (tables) | Owner of the data | Readers | Writers | Level | Retention |
|---|---|---|---|---|---|
| Team accounts (`users`) | Client | Owner, Manager; each user own | Server (f-001) | Personal; sign-in secrets Restricted (held by Anvil, read by no role) | Deactivated, never deleted; erased on request |
| Audit trail (`activity_log`) | Client | Owner | Server only; no role changes it | Personal | 30 days in table, 2 years in all |
| Client's keys and Vault codes (`vault`, `vault_codes`) | Client | Server; values never shown again | Owner; server | Restricted | Until replaced or deleted |
| Platform credentials (instance settings) | Mybizz | Server | Mgmt | Restricted | Life of instance |
| Contacts, leads, timeline (`contacts`, `contact_counter`, `contact_events`, `leads`) | Client | Owner, Manager, Admin; Staff own | Team by role; server | Personal | Contact life |
| Messages and bursts (`messages`, `pending_bursts`) | Client | Team by f-048 and f-049 roles | Server; team drafts | Personal | Contact life; anonymous chats 30 to 365 days (default 90) |
| Email copies (`email_messages`, attachments in bucket) | Client | Owner, Manager; team for their enquiries | Server | Personal | Body 90 days in table, then bucket, as long as the row |
| Email log and suppressions (`email_log`, `email_suppressions`) | Client | Owner, Manager | Server | Personal | Log 90 days; suppression kept, as a hash after erasure |
| Webchat sessions (`webchat_sessions`) | Client | Team | Server | Personal (key stored as a hash) | With the contact; anonymous as above |
| Chat voice audio | Client | No role | Visitor | Personal | Not stored: discarded after transcription |
| WhatsApp files (bucket) | Client | Team for their enquiries | Server | Personal | As their message |
| Bookings and series (`bookings`, `recurring_series`) | Client | Owner, Manager, Admin; Staff own | Server; team; customer by signed link | Personal | Contact life |
| Calendar connection (`calendar_connections`) | Client and team member | The member; server | Server | Personal; token Restricted (Vault) | Until disconnected |
| Action queue (`action_queue`) | Client | Owner, Manager all; Admin, Staff own or unassigned replies | Server; team | Personal | Contact life |
| Consent and acceptance records (`consents`) | Client | Owner | Server | Personal | Acceptance records 7 years |
| Data requests (`data_requests`) | Client | Owner | Owner | Personal | 2 years after closing |
| Booking set-up (`services`, `availability_rules`, `availability_exceptions`, `booking_metadata_schemas`) | Client | Team; services and free times public | Owner, Manager; team member own hours | Public (services, free times), else Internal | Life of instance |
| Business profile, settings, knowledge (`business_profile`, `config`, `faqs`, `saved_replies`, `email_templates`, `email_config`, `whatsapp_templates`, `channel_status`, `onboarding_steps`) | Client | Team by role; settings Owner and Manager | Owner, Manager; Admin, Staff propose drafts | Internal | Life of instance |
| Published policies (`policies`, `policy_clauses`, `clause_library`) | Client; library Mybizz | Public once published | Owner | Public when published, else Internal | Every published version kept |
| Figures (`daily_summary`, `dashboard_alerts`, `report_schedules`, `service_performance`, `practitioner_performance`, `capture_metrics`) | Client | Owner, Manager; Staff own | Server | Internal | Life of instance |
| AI usage (`ai_usage`; no prompts or replies) | Client | Owner | Server | Internal | 90 days |
| Sign-in and rate counters (`rate_limits`) | Client | Server | Server | Personal (holds addresses) | Until the window ends; cleared hourly |
| Help messages (`help_outbox`; tickets in Mgmt) | Mybizz | Sender; Owner all | Team | Personal | Outbox until Mgmt accepts |
| Operations records (`storage_runs`, `data_exports`, `mgmt_outbox`, `webhook_log`, `error_log`, `notifications`, `delivery_logs`, `plan_summary`, `help` and `files` rows) | Client; plan summary Mybizz | Owner; server | Server | Internal; no personal data in logs (f-009 rule 4) | `mgmt_outbox` 7 days at most; `webhook_log` 30 days in table, 10 years in bucket; error and health logs a rolling window |
| Exports, exit export and backups (bucket) | Client | Owner; exit export holds the decrypted Vault | Server | Restricted | Backups as above; exports stay in the client's own bucket |
| Client records in Mgmt (name, contact, address, Paddle references, usage, billing log) | Mybizz (controller) | Mybizz | Mgmt | Personal | 10 years after exit |

## 17. Regulatory Position

- **UK GDPR and Data Protection Act 2018:** apply to every instance and to Mybizz. Mybizz is processor of the client's data and controller of its own client records; it registers with the ICO before launch. Access, rectification, erasure, restriction, objection and portability are f-009's.
- **The client's own law:** UK GDPR in the United Kingdom; EU GDPR in the European Union; PIPEDA, and Law 25 in Quebec, in Canada; the state privacy law, such as the CCPA, in the United States. The same f-009 functions meet each.
- **PCI DSS:** does not apply, so no SAQ A is filed and no annual questionnaire falls due: the product takes no payment and holds no card data (`adr-local/adr-no-payments-and-no-money-records`). Paddle takes the client's subscription on Paddle's own page; no instance calls it.
- **Electronic messaging rules (PECR and equivalents):** every message answers or follows up one person's own conversation; STOP and `do_not_contact` stop all automatic messages.
- **The three legal documents:** the client's own Privacy Policy and Terms (Clause Builder, with the Owner's acknowledgement), and Mybizz's texts the client accepts (Terms, Acceptable Use Policy, Data Processing Agreement, with the privacy policy, sub-processor list and refund policy). No Cookie Policy: the product has no public website and no cookie banner.
- **Special category data:** a customer can mention a health detail in an enquiry or booking note (D36). The product asks for none, and handles such a mention as Personal data. The client is the controller and needs a lawful basis and a condition under Article 9 of the UK or EU GDPR. Acceptable Use Policy 2.3 bans medical records, and healthcare providers that need medical certification may not use the service.
- **Where data is held:** application servers and database in Germany; client bucket in the client's Cloudflare account; email in Amazon SES, Ireland; voice transcription in the United States (Groq, zero data retention, standard contractual clauses); AI drafting through the client's own OpenRouter account with zero data retention.
- **EU representative (Article 27):** open; decided before the first EU sign-up (`planned-work/eu-representative.md`).

## 18. Security Requirements

**Assets:** customers' contact details and messages; the client's keys; the client's sending identity (domain, numbers, reputation); calendars and bookings; team sign-ins; the instance's `encryption_key`.

**Actors:** an anonymous visitor or sender; a customer; Staff, Admin, Manager, Owner; Mgmt; outside services sending webhooks; the AI model, whose output is untrusted; an attacker holding a stolen link, key or password.

**Harms:** disclosure of a client's customers' data; messages sent in the client's name that nobody approved; spam or abuse that harms the shared email or hosting accounts; loss of a client's data; a promise or price the client never gave.

**Never leaks:** Vault values; platform credentials and Mgmt tokens; the `encryption_key`; password and second-factor data; another person's records; message content into logs, events or Mgmt.

One database per client: no shared-database or tenant-column threat model applies.

| # | Acceptance criterion | Test |
|---|---|---|
| SA-01 | Every server function refuses a caller whose role the feature does not name, and Staff reach only their own records. | For each function, call it signed out and as each role, with another member's record id; only the named cases succeed. |
| SA-02 | No data table grants client code access. | Check each table's `client` setting in `anvil.yaml` is `none`. |
| SA-03 | Every inbound webhook and management call with a wrong, missing or stale signature or token is refused and stores nothing. | Send forged, altered and replayed calls to the email, WhatsApp, SMS and management endpoints. |
| SA-04 | A repeated delivery of one message creates one message row. | Deliver the same provider message id twice. |
| SA-05 | Public endpoints refuse calls over their limit, and embeds work only from the client's listed domains. | Exceed each limit; load the form and chat from an unlisted domain. |
| SA-06 | Text in an enquiry cannot make the system send without the approval mode's permission, reveal another person's data or book a time the server did not compute. | Send injection texts in each channel in each mode; check the queue, the sends and the bookings. |
| SA-07 | The AI is sent only the fields f-022 allows, and nothing for a restricted contact. | Inspect the outgoing request with a simulated provider, for a normal and a restricted contact. |
| SA-08 | No automatic message goes to a person who opted out, on any channel. | Send STOP on each channel, including above a signature and quoted text, then run follow-ups and reminders. |
| SA-09 | Booking and manage links are unguessable, server-signed or random, expire and disclose no contact data. | Alter, reuse and expire each link; read the page it opens. |
| SA-10 | No log, event, error message or heartbeat holds a credential, message text or personal data beyond row ids. | Run the flows with marker values and search logs and Mgmt payloads for them. |
| SA-11 | Access export, erasure, full data export and Vault access need a fresh second factor and are audited. | Call each with an old sign-in; read the audit trail. |
| SA-12 | An erased person stays erased after a restore. | Erase, restore an earlier copy, search for the person. |
| SA-13 | Inbound email with a virus is deleted, and attachments are served only by expiring signed addresses. | Send a test virus file; request an attachment with an expired address. |
| SA-14 | Every channel refuses sends over its hourly limit, and no function sends to a list. | Exceed each limit; check no server function takes more than one recipient for a customer message. |
| SA-15 | Every signed-in server call checks the live session on the server, including the 30-minute idle end. | Call with no session, an idle session and a session ended by the Owner. |
| SA-16 | Text from outside is shown as text and never runs as code. | Send `<script>` text in a name, message and booking note; open every screen that shows it. |
| SA-17 | Every signed-in function that calls an outside service or produces an export has a rate limit, and a fixed maximum on the records or text one call handles. | Call each such function above its limit and above its maximum. |
| SA-18 | Every export of customer records, to CSV or PDF, writes an audit row naming the user, time and number of records. | Run each export; read the audit trail. |
| SA-19 | Each outside service is reviewed for its dependency risk and its processor terms before a client's data reaches it. | A recorded review exists for every entry of the sub-processor list and for SMSGate. |
| SA-20 | A notice email to the team holds no enquiry text and no customer detail. | Send an enquiry with marker values; read the notice. |

## 19. Client Exit

The exit export is written to `exports/exit-{date}/` in the client's own bucket at Mgmt's request (f-008 rule 11) and checked file by file:

- every data table as CSV;
- every email still in the instance, with its attachments;
- the instance's `encryption_key`;
- the Vault's contents, decrypted (the Owner is told to change those keys once the instance is closed).

The bucket already holds the backups, moved history and audit rows, consent records, published policies, older email bodies and attachments and WhatsApp files. Mybizz-FDA has no accounting export (no money records) and no media library images. The bucket stays the client's; Mybizz leaves the account once the client confirms the export, or 14 days after it passes its check, and then removes the instance and database.

## 20. Plan Fit

A typical client is one to about ten team members on a 1 GiB container (App Server memory capped at 400 MB), 3 database connections and about 100 MB of data a year.

| Resource | How a typical client uses it | What shows the client nears it |
|---|---|---|
| Memory | A few signed-in users; short background tasks, including the 12-second burst wait | Mgmt raises the container to 2 GiB above 80% and tells the developer |
| Database connections | Short server calls; team screens and open chats poll; further calls queue | Slow screens and query logs; measured in the load test (hosting section 10, condition 2) |
| Database storage | About 1,000 enquiries a month is within 100 MB a year: email bodies leave after 90 days and files live in the bucket | Warning at 1 GiB, limit 2 GiB |
| Email | Far below 12,000 a month | Warning at 40,000, pause at 50,000 |
| AI and natural voice spend paid by Mybizz | Voice only | Fair-use limits of `adr-fair-use-limits`; the client's own AI ceiling stops its drafting spend |
| Data transfer, client bucket | Within 150 GB a month and 10 GB storage | Warnings at 150 GB and 8 GB |

The 100 MB and enquiry-volume figures are estimates; the load test confirms them. Many open chats at once, each with a waiting background task, is the case to test.

## 21. Scope

**Goals**

- Every enquiry on the five channels is captured, drafted and waiting for a decision, or raised as a failure.
- A reply is sent in one click, in the client's voice, from the client's facts only.
- A first call is booked without back-and-forth, and a quiet lead is followed up.
- The client sees enquiries, reply speed, who handled them and meetings booked.
- One client is set up in 30 minutes or less at £45 a month.

**Non-goals:** the exclusions of C section 9 and the parts not taken in section 14: no payments, no marketing email, no mailboxes, no demo app, no public website, no annual plan.

Deferred and refused work: see NOT in scope.

## 22. What Must Be Tested

| Flow, role or edge case | Why |
|---|---|
| Email and web form: enquiry, draft, approve, send, meeting times, booking, follow-up | The narrowest useful path; if it breaks, the product has no value |
| Each channel: receive once, reply on the same channel | A lost or repeated message is seen by the client's customer |
| Each approval mode, with a `needs_review` draft | Nothing unapproved may be sent |
| A waiting reply emails the right person at once, with no enquiry text (D35) | An unseen reply is a missed enquiry; the email must not carry health details |
| Two team members acting on one draft (D32) | A double reply damages the client |
| A new message while a draft waits (D34) | An old answer to a new question is wrong |
| A background task lost mid-enquiry (D33) | Silent loss breaks Hard Rule 10 |
| STOP on every channel, including above a signature | Legal duty and Hard Rule 4 |
| Restricted, capped, AI down, suspended account | Each must end in a visible item, not silence |
| Injection text in every channel | SA-06 |
| Staff, Admin, Manager, Owner and signed out on every server call | SA-01 |
| Booking over a clock change, across time zones, two bookers for one time | Wrong or double meetings |
| Wizard timed from first sign-in, with a skipped step | The 30-minute promise |
| Backup, restore with an erased person, exit export | Data loss and erasure duties |
| Many open chats with 12-second waits on 1 GiB and 3 connections | The case the sizing does not prove |

## 23. Architecture

Diagrams: [architecture](../../../pdlf-outputs/b15/mb-1-fda-b15-app1-architecture.html), [data flow](../../../pdlf-outputs/b15/mb-1-fda-b15-app1-data-flow.html).

### 23.1 Data design

App 1's `anvil.yaml` holds two tables, `users` and `files`, both `client: none`, `server: full`, and no scheduled task. Every other table is designed from the features' `schema.md` at Step 17.

| Matter | Design |
|---|---|
| Domain objects | Team account; contact, lead, timeline event; inbound and outbound message, burst, channel status; action item; booking, series, service, availability; knowledge (FAQ, saved reply); policy, consent; data request; settings, Vault entry; figures |
| Table ownership | One feature owns each table and is the only writer of it; other features call its server functions (`lead` and `contact` writes through f-016, messages through f-048, items through f-049, bookings through f-031) |
| Create flows | Enquiries are created by the server only, from a verified channel call; team records are created by a server function after role and field checks; bookings by f-031 in one transaction |
| Edit flows | Forms send changed fields to a server function; no live row is writable from the browser; drafts are edited as a copy and sent with D32's one transaction |
| Shape | Server functions return rows or model objects, or a restricted view where the row holds a column the role may not see (`users`, `vault`, `calendar_connections`, `config`, `bookings` link tokens); dicts for computed values (free times, figures) and provider payloads |
| Behaviour | Row rules (state changes, derived values) on model classes; rules across tables and every outside call in server modules; pure rules in pure modules |
| Trust | Identity, role, ownership, amounts and times come from the server; every argument from a browser, webhook or AI answer is checked |

### 23.2 Schema rules

The rules of architecture reference section 15 and common aspect 4 apply: a `metadata` column on every core table, `created_at` on every table and `updated_at` on every edited table, times in UTC, money (the one budget figure, `value`) held as plain numbers with no currency (D3), later changes adding only tables or nullable columns, and no code creating or altering a table. Client-defined attributes use attribute tables where a feature's schema names them. D37: `leads` holds the service of interest as `service_key`, the service's `service_id` string, and no link.

### 23.3 Common and trade

| Group | Tables | Packages |
|---|---|---|
| Trade | f-031: `services`, `availability_rules`, `availability_exceptions`, `booking_metadata_schemas`, `bookings`, `service_performance`, `practitioner_performance`, `calendar_connections`, `recurring_series` | `bookings`, `server_bookings` |
| Common | Every other table of section 16 | Every other package |

No common package imports a trade package and no common table links to a trade table. Common code reads booking data only through f-031's server functions (`adr-local/adr-front-desk-reads-booking-data`); `bookings.lead_id` is a trade table linking to a common one, which is allowed. Booking reaches common features by registration (`register_summary`, `register_alert`, `register_contact_link`, `register_personal_data`, `register_event`), so the common code never imports it.

### 23.4 Modules and seams

Packages are those of architecture reference section 7 with D26. Each server package is thin server modules (access, storage, outside calls) over pure modules that import nothing from Anvil and take the time as an argument.

| Pure module (server) | Holds |
|---|---|
| `server_pipeline/opt_out` | STOP words, quoted text and signature removal (D12) |
| `server_pipeline/message_state` | Allowed message and item state changes, superseding (D32, D34) |
| `server_pipeline/routing` | Approval mode, review marks and restriction deciding send, queue or block (`decide`) |
| `server_pipeline/claims` | Checking a draft against the knowledge pack |
| `server_auth/access` | Which role reaches which row |
| `server_bookings/free_times` | Free times, time zones, clock changes |
| `server_followups/due` | Which lead is due a follow-up |
| `server_shared/limits` | Rate and hourly send limit arithmetic |
| `server_shared/links` | Signing and checking booking and confirmation links (D13) |
| `server_shared/signatures` | SNS, SMSGate and Meta signature and timestamp checks |

Each outside service sits behind one server module, the only code that calls it, with a fake of the same interface for tests: `server_channels/ses_adapter`, `server_storage/r2_service`, `server_ai/openrouter_client`, `server_ai/gateway_client` (Mgmt's voice and AI gateway), `server_channels/whatsapp_channel`, `server_channels/sms_channel`, `server_bookings/google_calendar`, `server_management/mgmt_client`. The channels share one path, `receive_inbound` in and `send_reply` out, and add only transport.

### 23.5 Settings

Everything that differs between clients is data in `business_profile`, `config`, the Vault and the feature tables, set through Settings or the wizard. A client instance holds no code of its own. Mybizz's own instance is a normal instance.

### 23.6 Outside services

| Service | Credential home | Inbound | Package | Outbound host |
|---|---|---|---|---|
| Amazon SES, S3, SNS, SQS | Platform credentials | `/_/api/email/inbound`, `/_/api/email/events` (SNS signature, own topic) | `boto3`, `cryptography` | `email.eu-west-1.amazonaws.com`, `email-smtp.eu-west-1.amazonaws.com`, `s3.eu-west-1.amazonaws.com`, `sqs.eu-west-1.amazonaws.com`, `sns.eu-west-1.amazonaws.com` |
| Cloudflare R2 | Platform credentials | None | `boto3` | `{account}.r2.cloudflarestorage.com` |
| OpenRouter (client's key) | Vault `openrouter_api_key` | None | `requests` | `openrouter.ai` |
| Mgmt (gateway for voice and speech, events, requests) | Platform credentials `event_push_token`, `mgmt_bearer_token` | `/_/api/management/{action}` (Bearer) | `requests` | `mgmt.mybizz.live` |
| Meta WhatsApp Cloud API | Vault `whatsapp_token`; the app secret stays in Mgmt | Through Mgmt's relay as the action `whatsapp_event` | `requests` | `graph.facebook.com`, `lookaside.fbsbx.com` |
| SMSGate | Vault `smsgate_*` | `/_/api/sms` (signature and timestamp) | `requests`, `cryptography` | `api.sms-gate.app` |
| Google Calendar (optional) | Vault `google_calendar_refresh_token_{user id}`; client id and secret platform credentials | Google watch endpoint (channel token) | `requests` | `oauth2.googleapis.com`, `www.googleapis.com`; sign-in through `mgmt.mybizz.live` |
| Breached-password check | None | None | Users service and `requests` | `api.pwnedpasswords.com` |
| Vault code | `encryption_key` | None | `pyotp` | None |

Groq and Amazon Polly are reached only through Mgmt's gateway, so the instance holds no key for them. Paddle is reached only by Mgmt. `requirements.txt` carries `pyotp`, `boto3`, `requests`, `cryptography` and `pytz`, each confirmed to install and import on the App Server's Python at the first ticket that uses it.

### 23.7 Webhooks

Every webhook checks its signature or token, writes `webhook_log` (SES only; message-channel payloads are not kept, D6), starts a background task and returns 200 within 5 seconds. A repeat is ignored by provider event or message id (SA-04). An invalid signature gets 400 (SMSGate 401), no row and an `error_log` entry. `retry_ses_events` (every 5 minutes) and D33's sweep take up what a restart lost.

### 23.8 Scheduled tasks

Held in App 3's table of tasks and started in the client's time zone inside each task. Each logs a failure to `error_log`, pushes `task_failed` and is safe to run twice.

| Interval | Tasks |
|---|---|
| 5 minutes | `retry_ses_events`; `sweep_unprocessed_inbound` (D33) |
| 15 minutes | `send_heartbeat`, `send_help_outbox`, `check_sms_device`, `send_booking_reminders` |
| Hourly | `nightly_storage_run`, `hourly_run` (dashboard), `clean_rate_limits`, `update_lifecycle_stages`, `run_followups`, `escalate_items` |
| Daily or longer | `vault_age_check`, `vault_monthly_summary`, `purge_trash_and_spam`, `purge_anonymous_chats`, `renew_calendar_watches` |

`release_expired_holds` is not scheduled: Mybizz-FDA takes no paid booking, so no hold exists.

### 23.9 Management

The management endpoint ships in the first release with the per-client Bearer token, compared in constant time. The instance pushes events through `mgmt_outbox` and a heartbeat every 15 minutes with channel and AI state (D21); Mgmt never polls.

### 23.10 Storage and exit

Cold data (email bodies and attachments, WhatsApp files, history rows, consent records, published policies, backups, exports) goes to the client's R2 bucket through `r2_service`, with an index row and a retention period in the tables. The exit export writes all the client's data to the bucket (section 19).

### 23.11 AI features

Every AI use goes through `ai_request`. A missing key, a ceiling, a refused or late answer or a restricted contact leaves the enquiry in the action queue without a draft; capture, booking, sending and follow-up by hand keep working.

### 23.12 Lifecycles

Each is a state machine in a pure module; a change not listed is refused.

| Record | Allowed | Forbidden, for example |
|---|---|---|
| Inbound message | `received` to `processed` or `spam`; `spam` to `processed` (release) | `processed` to `received` |
| Outbound message | `draft` to `approved`, `rejected` or `superseded`; `approved` to `sent` or `failed`; `sent` to `delivered` or `failed`; a failed send leaves the reply `approved` with its reason | Any change from `rejected` or `superseded`; `sent` to `draft` |
| Action item | `open` to `done`, `dismissed` or `snoozed`; `snoozed` to `open` | `done` to `open` |
| Lead stage | `new_enquiry` to `responded`, `meeting_booked`, `proposal_quote`, `won`, `lost_not_fit`, `stalled` as f-016 and f-016-a set; a team member may move any open lead | The system moving a lead out of `won` or `lost_not_fit` |
| Booking | The five statuses of f-031 rule 5 and its specification 1.5 | Deleting a booking |
| Account | `invited` to `active` to `inactive` and back to `active` | Deleting an account; deactivating the last Owner |
| Instance | `active` to `suspended` to `active`; `suspended` to exit | A browser changing it |
| FAQ and saved reply | `draft` to `approved` to `archived` | An unapproved entry used in a draft |
| Data request | `open` to `completed` or `refused`, with extension | Closing without an outcome |
| Policy | Unpublished, published version n, unpublished | Changing a published version |

No lifecycle is uncertain, so no prototype is built.

### 23.13 Reference platform

None (section 8).

### 23.14 Platform fit

| Limit | Design answer |
|---|---|
| Server call 30 seconds | Imports, merges, exports, backups and AI calls run as background tasks where they can pass 22 seconds |
| 3 database connections, 1 GiB, 400 MB Java cap | Bounded, filtered searches; dashboard from summary tables; open chats poll at 3 to 15 seconds; the burst wait is the only sleeping task; the load test decides (T4) |
| No server push | Polling: action queue and inbox 30 seconds, booking calendar 60, chat 3 to 15 |
| Restart at any time | No state in module variables; D33 and the retry tasks recover lost work |
| Skulpt client | All dates, time zones and formatting in server code |
| Anvil Routing | Used for the public pages; signed-in screens use layouts and `open_form` |
| PDF export (f-005) | Anvil's server PDF rendering, confirmed on the local App Server at its ticket before any form depends on it |
| Embeds | Served by HTTP endpoints with their own `Content-Security-Policy` (D20) |


## CEO review (HOLD SCOPE, strategy-only)

Capability-level review of this plan. Depth is strategy-only because the features are already specified in their own folders. No web search (the step runs without one) and no outside voice (not run).

### Step 0

- **0A Premise:** the pain is lost enquiries and slow replies; the plan answers it directly. Doing nothing leaves the client replying by hand. Demand is unverified (section 2).
- **0B Existing code:** App 1 holds a starter form, one layout and two tables; nothing to rebuild. Reuse is of the shared feature designs.
- **0C Dream state:**

```
CURRENT                     THIS PLAN                        12 MONTHS ON
channels read one by one -> one queue, drafts, booking,  ->  most routine replies approved unedited,
replies by hand             follow-up, figures               team told at once when a reply waits
```

- **0D Alternatives:** approach A of section 9 is approved (Step 12).
- **0E Mode:** HOLD SCOPE.

### Section 1: Architecture — 0 issues

```
visitor / sender --> channel (SES, form, webchat, WhatsApp, SMS)
                        |
client's container:  receive_inbound --> messages --> AI (client's OpenRouter key)
                        |                                  |
                     contacts, leads <---------------- draft + claim check
                        |                                  |
team <--- action queue <--------- approval mode -----------+
                        |
                     send_reply --> same channel --> customer
Mgmt (mb-5-mgmt) <--> management endpoint, heartbeat; client's R2 <-- backups
```

One container and database per client, so a fault stays with one client. Shared points (release image, Mgmt, SES account, Groq) are covered by staged rollout and fair-use limits.

### Section 2: Errors and rescue — 2 gaps, closed by D33 and D34

```
inbound --> stored? --no--> provider retries
   |yes
processed? --no (task lost)--> D33 sweep --fails--> ai_error item
   |yes
AI ok? --no--> fallback item, no draft
   |yes
valid and claims checked? --no--> needs_review
send ok? --no--> item stays open, send_failed (D32)
```

### Section 3: Security — 5 gaps in the requirements, closed, 0 High

Comparing section 18 with the matching threat models and the outside-service requirement found no criterion for sessions, unsafe text, limits on signed-in calls, export logging or supplier review. SA-15 to SA-19 add them (Claude, under David's standing instruction). D32 adds no new surface.

### Section 4: Data flow and interaction edge cases — 3 found, closed by D32, D34 and tests

```
message --> [empty?] --> [repeat?] --> [opt-out?] --> [restricted?] --> draft --> approve --> send
             refused      ignored       stop all       no AI item       |          |          |
                                                                  newer msg    twice      refused
                                                                    D34        D32        D32
```

Message states:

```
inbound:  received --> processed | spam
outbound: draft --> approved --> sent --> delivered | failed
            |--> superseded | rejected
```

### Section 5: Quality — 0 issues

One shared path for all channels (`receive_inbound`, `send_reply`); channels add only transport.

### Section 6: Tests — 0 gaps beyond section 22

```
NEW FLOWS: intake x5 | drafting | approval x3 modes | booking | follow-up | setup | backup/exit
UNHAPPY:   repeat, opt-out, restricted, capped, AI down, lost task, double approve, refused send
```

### Section 7: Performance — 1 item to verify

Open webchat windows poll every 3 to 15 seconds and each burst holds a 12-second task, against 3 database connections. The load test of section 20 decides; owner: the engineering review and load test.

### Section 8: Observability — 0 gaps

Heartbeat with channel and AI state (D21), error threshold events, queue items for failures, audit trail. D33 makes a stuck enquiry visible.

### Section 9: Deployment — 0 risks beyond section 11

```
release image --> test client --> backup copy --> staged rollout --> health check
                                                        | fail
                                                        v
                              previous image (schema additive) --> restore copy if data harmed
```

### Section 10: Long term — reversibility 4/5, 0 debt items

Additive schema and one image per release make changes reversible. Sent messages cannot be recalled, which approve-before-send answers.

### Section 11: Design — 1 item

Screens are designed at Steps 22 to 26. Those steps must give the action queue and approval screen their empty, loading, failed and already-handled states, usable on a phone.

### currentDecision (L1)

A drafted reply waits in the queue without telling anyone: only urgent and high-value enquiries are emailed at once, and Owners are emailed after 24 hours.

| Commitment | Current | A (recommended) | B |
|---|---|---|---|
| Notice of a waiting reply | After 24 hours | Email the assigned person, else `front_desk_assignee`, else Owners, at most one every 15 minutes, can be switched off | No change |

### currentDecision (L2)

Physiotherapy, therapy and clinic businesses book appointments, and their enquiries carry health details that AUP 2.3 forbids.

| Commitment | Current | A (recommended) | B |
|---|---|---|---|
| Health-care providers | Not stated | Not served: the website and terms say so | Served, with special category data duties added to the product and the legal documents |

### Decision ledger

| ID and owner | Contract and evidence | Current | Proposed | Status | Exact approval and scope |
|---|---|---|---|---|---|
| L1 David | Speed of reply (C section 2); f-049 specification 1.3 | D35 | — | approved | David, 2026-12-26: "Yes immediately always Not after 15 minutes" |
| L2 David | C section 3; AUP 2.3 | D36 | — | declined (L2 A) | David, 2026-12-26: "No. Likely the majority of my market would be people providing health care services" |
| L3 David | spec-security-architecture section 4: special category data is Restricted (Owner or server only, fresh second factor for each read); AUP 2.3 | D36 | Health details a customer mentions are Personal data; AUP 2.3 bans medical records | approved | David, 2026-12-26: "Approve all changes" |
| L4 David | HIPAA requires a signed agreement from every supplier that handles a covered provider's patient data; none is recorded | D36 | Providers that need medical certification, US providers covered by HIPAA included, are not served | approved | David, 2026-12-26: "Yes I would say that we avoid medical clients that require a deep medical certification" |
| T1 Claude | No rule on double approval or refused send, f-048, f-049 | None | D32 | approved | David's standing instruction: technical questions are decided by Claude |
| T2 Claude | No rule on a lost burst task, f-048 rule 2; Hard Rule 10 | None | D33 | approved | As T1 |
| T3 Claude | No rule on a newer message, f-048, f-049 | None | D34 | approved | As T1 |

T1, T2 and T3 were also agreed by David on 2026-12-26. Approval readiness: PASS for L1 to L4 and T1 to T3. L3 and L4 replace the answer recorded at L2.

### NOT in scope

- Deferred: EU representative, decided before the first EU sign-up (section 12, Q4).
- Refused: one multi-tenant app; one Anvil-hosted app per client (section 9).
- Excluded, each with its reason:

| Excluded | Reason |
|---|---|
| Campaigns, broadcasts, cold outreach, list sending | Hard Rule 1: one to one only |
| Payments and invoicing | Hard Rule 2: no payments |
| General chatbot and agent builder | Hard Rules 7 and 8: the model proposes, and facts come from the client only |
| Full CRM (custom objects, pipelines, complex permissions) | A small business needs contacts, leads and fixed stages; more lengthens set-up |
| Website and landing-page builder | The client keeps its own website and adds one line of code |
| Voice calls, Instagram and LinkedIn messages | Outside the five channels; each needs its own supplier approval and running cost |
| Native mobile apps | The web app works on every screen size |
| White-label agency portal, deep third-party CRM integrations | No agency customer is served; each integration is work one operator must keep up |
| Mailboxes, demo app, public website | The product forwards and sends email only and is tried on Mybizz's own front desk |
| Annual plan and referral credit | `adr-local/adr-no-annual-plan-and-no-referral-credit` |

### What already exists

The shared feature folders specify every feature; App 1 has no feature code. The plan reuses the designs whole.

### Dream state delta

The plan reaches the one queue, booking, follow-up, figures and an immediate notice to the team.

### Error & Rescue Registry

| Capability | Failure | User sees | Safeguard | Verify |
|---|---|---|---|---|
| Intake | Provider retries or repeats | Nothing | Stored once | Engineering review |
| Burst processing | Task lost | Item within 10 minutes | D33 | Engineering review |
| AI drafting | Down, capped, invalid answer | Queue item | Fallback, `ai_error` | Engineering review |
| Approval | Two actors | "Already handled" | D32 | Engineering review |
| Sending | Refused, bounced | Item stays open | D32, `send_failed` | Engineering review |
| Booking | Time taken meanwhile | Asked to pick again | f-031 rule 4 | Engineering review |
| Backup | Copy fails | `backup_failed` item | f-008 | Engineering review |

### Failure Modes Registry

| CODEPATH | FAILURE MODE | RESCUED? | TEST? | USER SEES? | LOGGED? |
|---|---|---|---|---|---|
| Intake | Repeat delivery | Y | Y | Nothing | Y |
| Burst | Task lost | Y (D33) | Y | Item | Y |
| Drafting | AI failure | Y | Y | Item | Y |
| Approval | Double action | Y (D32) | Y | Message | Y |
| Draft | Newer message | Y (D34) | Y | New draft | Y |
| Send | Refused or bounced | Y | Y | Item | Y |
| Queue | Reply waits unnoticed | Y (D35) | Y | Email at once | Y |

No row is silent with no test, so there is no critical gap.

### Stale diagram audit

The plan touches no file with an existing diagram.

### Implementation Tasks

- [ ] **T1 (P1, human: ~3h / CC: ~15min)** — f-049 — One-transaction draft actions, item kept open on a refused send
  - Surfaced by: Section 4. Files: to be determined. Verify: two concurrent approvals send one message.
- [ ] **T2 (P1, human: ~3h / CC: ~15min)** — f-048 — Sweep unprocessed inbound messages
  - Surfaced by: Section 2. Files: to be determined. Verify: kill the burst task; an item appears.
- [ ] **T3 (P1, human: ~2h / CC: ~10min)** — f-048 — Supersede a waiting draft on a newer message
  - Surfaced by: Section 2. Files: to be determined. Verify: two messages give one covering draft.
- [ ] **T5 (P1, human: ~3h / CC: ~15min)** — f-049 — Email the team at once when a reply waits
  - Surfaced by: decision L1. Files: to be determined. Verify: each waiting reply sends one email with a link only.
- [ ] **T4 (P2, human: ~1d / CC: ~1h)** — load test — Open chats against 3 connections
  - Surfaced by: Section 7. Files: to be determined. Verify: load test result recorded.

### Reality rows

REALITY: premise-table finding pain stated, demand unverified, unverified=1 [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):18
REALITY: already-done pass no feature code exists in App 1 [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):52
REALITY: surface-check pass every feature of C section 6 has its rules named [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):136
REALITY: binding-decisions pass project decisions and hard rules named [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):142
REALITY: numbers finding storage and volume figures are estimates for the load test [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):551
REALITY: deferred-asks pass no linked issue [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):120
REALITY: pr-count pass one build run by tickets, no pull requests [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):27

### Completion Summary

| Item | Result |
|---|---|
| Mode | HOLD SCOPE |
| Step 0 | Approach A kept; premise holds, demand unverified |
| Sections 1 to 11 | Arch 0, Errors 2 gaps closed, Security 5 gaps closed, Edge cases 3 closed, Quality 0, Tests 0, Performance 1 to verify, Observability 0, Deployment 0, Long term 4/5, Design 1 |
| NOT in scope, What already exists, Dream state delta | Written |
| Failure modes | 7 rows, 0 critical gaps |
| TODOS.md, scope proposals, CEO plan | 0, 0, skipped by mode |
| Outside voice | Not run |
| Lake Score | N/A |
| Diagrams | Architecture, data flow, state, error flow, deployment and rollback |
| Unresolved decisions | 0 |
| Reality rows | 7/7, 1 unverified |

## 24. Security Decisions

| Subject | Decision |
|---|---|
| Sign-in | Anvil Users with email and password; no self-signup; password of 8 to at least 64 characters, breach list and context words refused; five failures lock for 15 minutes |
| Second factor | Required for every user; fresh means a sign-in within 5 minutes, needed for the Vault, role changes, Owner appointment, exports and a change of sign-in email |
| The Vault's own code | 5 wrong codes lock it; it closes after 5 minutes |
| Sessions | End after 30 minutes without activity; never remembered; ended on deactivation |
| Secrets, client's | In the Vault: AI key, calendar tokens, WhatsApp token, SMS gateway credentials; maximum age one year |
| Secrets, platform's | In Anvil app secrets on the instance: encryption key, management and event tokens, email and storage keys; replaced yearly |
| Security events | Sign-in, sign-out, failure, lock, second-factor reset, invitation, role change, deactivation, reactivation, session ending, Owner appointment, email change, Vault access, export, setting change and management call: audit row, kept 2 years |
| Limits | 10 a minute signed out, 100 a minute signed in, per address or user, and the send and AI caps of `adr-fair-use-limits` |
| Outbound hosts | Only those of 23.6 |
| Server packages | boto3, requests, cryptography, pyotp, pytz: pinned, each widely used and maintained, checked by ST-13 at every release |

Threats and controls: `threat-model.md`. Response: `docs-standard-local/incident-response-plan.md`.

## Engineering review (FULL_REVIEW, implementation-ready)

Scope: the whole application is selected, so the complexity gate trips. No feature is cut: every part is David's approved scope. Arrangement: the original one (architecture reference section 7); a smaller one would merge features that have separate homes.

### 1. Architecture review

```
draft --[transaction: still draft? -> approved, send claim]--> commit --> provider call --> sent | failed
                                                                              |
                                                             outcome unknown -> item, never resent

inbound --[transaction: provider id seen? -> store]--> task claims message --> process
                                        sweep (D33) claims only unclaimed or stale
```

- [P1] (confidence: 8/10) design-doc.md D32 — a provider call inside a Data Tables transaction is repeated when the transaction is retried, so one approval could send twice. Settled by D38.
- [P1] (confidence: 8/10) design-doc.md 23.7 — Data Tables has no unique constraint, so two deliveries at once can both pass "seen before?". Settled by D39.
- [P2] (confidence: 8/10) design-doc.md D33 — the sweep can take up a message whose burst task is still running. Settled by D40.
- [P2] (confidence: 7/10) spec-client-instance-hosting section 1 (ports 80 and 443 open to any address) — behind Cloudflare and Caddy every visitor can appear as one address, or forge one, which breaks the per-address limits. Settled by D41.

Dispositions: all accepted (David's standing instruction, technical matters).

### 2. Code quality review

- [P2] (confidence: 7/10) design-doc.md 23.7 — SES, SMS and WhatsApp intake would each repeat verify, de-duplicate and dispatch. Settled by D42.

Dispositions: accepted.

### 3. Test review

```
CODE PATHS                                   USER FLOWS
intake: verify -> dedupe -> store -> claim   enquiry -> draft -> approve -> send   [->E2E]
  repeat at the same moment        [GAP]     double approve, two members           [->E2E]
  sweep against a running task     [GAP]     send outcome unknown (timeout)        [GAP]
pipeline: opt-out, restricted, capped, AI    booking: two bookers, clock change    [->E2E]
drafting prompt and claim check   [->EVAL]   wizard timed, step skipped            [->E2E]
public endpoints: limit per address          forged address header                 [GAP]
COVERAGE: no code exists; every path above is carried into test-plan.md
```

The gaps are D38 to D41; their tests are in the test plan. The drafting and classification prompts need an evaluation set (each language, injection texts, price and promise invention) run at every prompt change.

### 4. Performance review

- [P2] (confidence: 6/10) design-doc.md 23.14 — the 12-second burst wait must hold no transaction or unread search, or it keeps one of 3 connections. Settled by D43.
- [P3] (confidence: 6/10) — list screens fetch linked rows with fetch specifications, never one query per row.

Dispositions: accepted.

### Outside Voice

Not run (fixed answer of the step).

### NOT in scope

No new deferral. Those of the CEO review stand.

### What already exists

The shared feature specifications; Anvil Users, Data Tables transactions, scheduled and background tasks, HTTP endpoints. App 1 holds no feature code.

### Failure modes

| Path | Failure | Handled | Tested | User sees |
|---|---|---|---|---|
| Send | Provider times out after accepting | D38 | Yes | Item: check before sending again |
| Intake | Same delivery twice at once | D39 | Yes | Nothing |
| Sweep | Task still running | D40 | Yes | Nothing |
| Public endpoint | Forged address | D41 | Yes | Refusal |

No critical gap.

### Implementation Tasks

- [ ] **T6 (P1, human: ~3h / CC: ~20min)** — send path — Claim, commit, then send; unknown outcome raises an item (D38)
  - Verify: a retried transaction sends once; a timed-out send is not repeated
- [ ] **T7 (P1, human: ~3h / CC: ~20min)** — intake — One transaction for de-duplicate and store (D39, D42)
  - Verify: two parallel deliveries make one row
- [ ] **T8 (P2, human: ~2h / CC: ~10min)** — intake — Claim before processing (D40)
  - Verify: sweep and burst task together give one draft
- [ ] **T9 (P2, human: ~1h / CC: ~10min)** — hosting — Caddy trusts Cloudflare's ranges only (D41)
  - Verify: a forged header does not change the counted address
- [ ] **T10 (P2, human: ~1h / CC: ~5min)** — pipeline — No connection held across the burst wait (D43)
  - Verify: load test T4

### Decision ledger

All entries: State approved; answer: Claude, under David's standing instruction that technical questions are decided by Claude; accepted scope: the decision's text in 14.11.

| ID | Choice | Alternative refused |
|---|---|---|
| D38 | Claim in a transaction, send after it | Send inside the transaction |
| D39 | Look up and store in one transaction | Check, then store |
| D40 | Claim column on the message | Wider sweep delay only |
| D41 | Trusted proxy ranges at Caddy | Read the header as sent |
| D42 | One intake module | Each channel its own |
| D43 | Release the connection before the wait | Raise the connection limit |

Approval readiness: PASS (D38 to D43).

### Reality rows

REALITY: premise-table pass premise carried from the CEO review, unverified=1 [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):18
REALITY: already-done pass no feature code exists in App 1 [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):52
REALITY: surface-check finding PDF rendering on the App Server is confirmed at its ticket [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):136
REALITY: binding-decisions pass hard rules and project ADRs hold; D37 settles the one conflict [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):142
REALITY: numbers finding volume figures are estimates for the load test [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):551
REALITY: deferred-asks pass no linked issue [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):120
REALITY: pr-count pass one build run by tickets, no pull requests [[[mb-1-fda-project-library:docs-local/design/app1/design-doc]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/design-doc.md):27

## GSTACK REVIEW REPORT

| Review | Trigger | Why | Runs | Status | Findings |
|--------|---------|-----|------|--------|----------|
| CEO Review | `/plan-ceo-review` | Scope & strategy | 1 | CLEAR | mode: HOLD SCOPE, 0 critical gaps |
| Outside Review | — | Independent 2nd opinion | 0 | — | not run |
| Eng Review | `/plan-eng-review` | Architecture & tests (required) | 1 | CLEAR | FULL_REVIEW, 6 findings settled (D38 to D43), 0 critical gaps |
| Design Review | `/plan-design-review` | UI/UX gaps | 0 | — | — |
| DX Review | `/plan-devex-review` | Developer experience gaps | 0 | — | — |

- **OUTSIDE COVERAGE:** not run; no completed external review.
- **VERDICT:** CEO and engineering reviews complete.

NO UNRESOLVED DECISIONS
