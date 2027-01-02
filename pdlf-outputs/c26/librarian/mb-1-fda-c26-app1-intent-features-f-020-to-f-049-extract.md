---
title: "mb-1-fda-c26-app1-intent-features-f-020-to-f-049-extract"
doc-id: "mb-a3f6cec6"
updated: "2027-01-02"
type: record
aliases: ["mb-a3f6cec6"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: the approved scope of the features f-020 to f-049 of mb-1-fda (design-doc section 14)

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\design-doc.md` > 14. Specification

Lines 253 to 356. f-020 to f-049: rules, specification sections, tables, tests, decisions

~~~~
### f-020 Lead capture forms (f-020.1 enquiry form) — common
- Home: shared-features/shared-f-020. Parts used by mb-1-fda: f-020.1 only (the Mybizz-website contact page does not exist in mb-1-fda).
- Rules (scope.md, "Rules"): 1 contact and lead in one call; 2 source recorded; 3 unticked consent box, Privacy Policy link (consent box conflicts with Hard Rule 1, B6); link needs a published policy (B10); 4 hidden field, 3 seconds, 5 an hour; 5 name, email or telephone, 1,000-character message; 6 one line of code, listed domains only; 7 enquiry reaches f-048 as web form message; 12 daily views, submissions, spam; 13 "Temporarily unavailable" when closed; 14 business language, five languages. Not applying: 8-11 (f-020.2, capture forms and landing pages).
- Specification sections (specification.md): 1.1 The line of code; 1.2 Submitting (`submit_enquiry`; not steps 1's `submit_capture` or 5); 1.4 Figures; 1.5 Personal data and sample rows; 2 Server functions (`submit_enquiry`, `get_website_code`, `/_/api/embed.js`, `/_/embed/form`); 3 Data flow; 4 Integrations; 5 Security; 6 Text and languages. Not: 1.3 Capture forms.
- Tables ({folder}-schema.md): `capture_metrics` (column `capture_id` left out: it links to `lead_captures`). Not `lead_captures`. Uses `contacts`, `leads`, `messages`, `rate_limits`, `config.allowed_origins`.
- Tests: tests.md AT-01, AT-03 to AT-07, AT-12, AT-14, AT-15 (consent clauses per B6), AT-17. Not: AT-02, AT-08 to AT-11, AT-13, AT-16.
- Decisions: adr-lead-capture-simultaneous-creation.md.

### f-021 Tasks, follow-up and automation (f-021.1 follow-up) — common
- Home: shared-features/shared-f-021. Parts used by mb-1-fda: f-021.1 only. No tasks, no automation rules.
- Rules (scope.md, "Rules"): 1 quiet open lead gets drafted follow-up (B12); 2 stops on reply, opt-out, restriction, attempts, then `stalled`; 3 no marketing consent needed; never while closed; 4 WhatsApp template outside 24 hours, after YES; 5 post-meeting draft for assigned team member; 17 user, business or customer language, five languages. Not applying: 6-9 (f-021.2 tasks), 10-15 (f-021.3 automation), 16 and 18 (tasks and runs only; mb-1-fda holds neither).
- Specification sections (specification.md): 1.1 Follow-up (with the `follow_up` setup-step check; see B11, B12); 1.3 Business events, steps 3-4 only (`fire_event` does nothing beyond 1.1 step 6); 2 Server functions, server-only `reset_followup`, `start_followup`, `run_followups`, `register_event`/`fire_event`; 3 Data flow (`leads`, `config` rows); 4 Integrations; 6 Text and languages. Not: 1.2, 1.4, 1.5.
- Tables ({folder}-schema.md): none; uses `leads.followup_due_at`, `leads.followup_count` (B11), `config.followup_delay_hours`, `config.followup_max_attempts`. Not `tasks`, `automation_rules`, `automation_runs`.
- Tests: tests.md AT-01 to AT-06 (no sample or demo cases). Not: AT-07 to AT-22. Plus f-016-a-AT-04 and AT-09.
- Decisions: none.

### f-022 AI layer and assists, client's own key (f-022.2 to .10, .15) — common
- Home: shared-features/shared-f-022. Parts used by mb-1-fda: f-022.2 to f-022.10 and f-022.15 (own OpenRouter key, helper, menu, preselection, copy, insert, bio, service description, FAQ, terms explainer).
- Rules (scope.md, "Rules"): 1 one AI layer, every call recorded; 2 no restricted people; minimum fields; 3 nothing saved or sent without action, except f-049; 7 one helper button, floating panel; 8 features register assists; 10 business language or user's language; 12 client's key in Vault, zero data retention; 13 Fast, Balanced, Premium presets; 14 monthly US-dollar ceiling; fallback to team; 15 usage page; 16 no sample rows publicly (no f-015 here); 17 failed call shown and recorded; 18 daily counts, no content; 19 helper on client's key; 20 assist menu; 21 preselection; 22 copy; 23 edit, insert, replace, append; 24 bio writer; 25 service description; 26 FAQ drafts; 31 terms explainer. Rules 4-6: only for f-045 voice calls through Mgmt's gateway. Not applying: 9, 11, 27-30, 32-45 (parts not taken; no demo).
- Specification sections (specification.md): 1.1 The AI layer (OpenRouter branch); 1.2 The AI helper and assists (steps 1-3, 5, for `bio`, `service_description`, `faq`, `terms_explained`); 1.3 The client's own key; 1.4 Figures; 1.5 The assists (steps 1-3); 2 Server functions (not `first_website_text`); 3 Data flow; 4 Integrations (OpenRouter); 5 Security; 6 Text and languages. Not: 1.6, 1.7, 1.8.
- Tables ({folder}-schema.md): `ai_usage` (uses `config.ai_preset`, `ai_monthly_ceiling`, `ai_fallback`; the Vault).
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
- Rules: 1 server computes slots; 2 assigned member first, becomes assigned; 3 meeting types, video links; 4 no double booking; 5 statuses, never deleted; 6 free booking confirmed at once; 7 invite, manage link, two reminders; 8 reschedule or cancel by link; 10 calendar, Staff own only; 11 optional Google busy-time sync; 14 recurring, at most 12 months; 16 acceptance, source, contact.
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
- Marking note: reads f-031 `services` and slots (trade). Under adr-common-and-trade-modules decision 4, mb-1-fda records this plug-in point in its own ADR.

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

~~~~
