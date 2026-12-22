---
title: "mb-1-fda-concept"
updated: "2026-12-22"
doc-id: "mb-cb01f21c"
---
# Mybizz-FDA — Concept

**Front Desk Assistant · mybizz.live**

---

## Purpose of this document

This document is the concept of Mybizz-FDA (Front Desk Assistant): what the business is, who it serves, what the product does, the rules it never breaks, and the operational, design and architectural parameters it is built within. Every statement in it is a decision.

Every feature of Mybizz-FDA is named and numbered in section 6. The same feature number and name are used in `mb-1-fda-architecture-explainer.md`, which explains how each feature is built, and in `mb-1-fda-architecture-reference.md`, which specifies each feature for the build. Where a technical fact is stated, `mb-1-fda-architecture-reference.md` is the standard.

---

## 1. What Mybizz-FDA Is

Mybizz-FDA is an AI front desk for consulting businesses and service businesses, sold as a subscription. Mybizz-FDA is one of the Mybizz businesses, with the slug `mb-1-fda`.

Mybizz-FDA captures every enquiry, replies in the client's voice, records the customer, offers real meeting times, books the meeting and follows up one to one when the customer goes quiet.

Mybizz-FDA and Mybizz-CS are separate products with separate sign-ups. Mybizz-FDA is its own application: it builds every global feature it uses from that feature's one design in `project-library-global`, never from Mybizz-CS.

**Promise:** never miss a qualified enquiry again. The front desk responds, books calls and follows up, using the client's email, website, WhatsApp, SMS and calendar, under the client's rules.

---

## 2. The Problem Mybizz-FDA Solves

- A small consulting or service business loses work because enquiries arrive on several channels and wait hours or days for a reply.
- The person who should reply is busy delivering work, so the fastest competitor wins the enquiry.
- Booking a first call takes several messages back and forth.
- Customers who go quiet are never followed up.
- The business has no clear picture of how many enquiries came in, how fast they were answered, who handled them and how many became meetings.

---

## 3. Who Mybizz-FDA Serves

- Independent consultants and coaches.
- Small agencies: marketing, design, development, recruitment, advisory, accounting and bookkeeping.
- Fractional executives, advisers and professional-service firms.
- Service businesses that book appointments.
- Size: one person to a team of about ten.
- Markets: the United Kingdom, the United States, Canada and the European Union. Registration accepts only businesses in these markets.

**The common workflow Mybizz-FDA serves:** enquiry → qualified reply → booking → one-to-one follow-up → a clear view of the pipeline.

---

## 4. Names Used in This Document

The Mybizz nomenclature applies ([[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md)).

- **Mybizz:** the brand, used in every product, document and message.
- **The legal party:** the party named wherever a legal party is named (agreements, Paddle, policies and invoices). Who the legal party is, is a business fact: [[[data-mybizz-mgt:business/mybizz-live/mybizz-live-business-plan]]](C:/data-mybizz-mgt/business/mybizz-live/mybizz-live-business-plan.md).
- **The developer:** David, who builds Mybizz-FDA through PDLF.
- **Client:** the business or individual that subscribes to Mybizz-FDA and is given its own client instance.
- **Owner:** the person responsible for a client instance: the client who signed up, once onboarded.
- **Roles:** Owner, Manager, Admin, Staff and Customer, the same as in every Mybizz application ([[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md)). In Mybizz-FDA, customers never sign in, so the Customer role holds no users.
- **Team member:** a user with the role Owner, Manager, Admin or Staff.
- **Customer:** a client's own customer, including a person who contacts the client for the first time.
- **Visitor:** someone viewing a client's public website without logging in.
- **Channel:** a route an enquiry arrives by and a reply leaves by: email, web form, webchat, WhatsApp or SMS.
- **WhatsApp:** Meta's messaging service. It is unrelated to "WhatsUp", the team's voice control of Mybizz-CS.

---

## 5. Hard Rules

These rules hold in every feature, every screen and every line of code. No setting can switch them off.

1. **One to one only.** Mybizz-FDA never sends marketing campaigns, cold outreach or bulk messages on any channel. Every outbound message answers or follows up one customer's own conversation. Sending to a list is impossible by design, and hard hourly sending limits apply to every channel.
2. **No payments.** Mybizz-FDA never takes payments, creates payment links, or asks for or stores card, bank or other financial details of a customer.
3. **Approve before send by default.** A new client starts in approve-before-send mode. The AI never sends prices beyond the client's approved "from" prices, proposals, contracts, commitments or sensitive replies without a team member's approval, in any mode.
4. **Opt-out is immediate.** When a customer replies STOP, UNSUBSCRIBE or an equivalent on any channel, or a team member marks the customer "do not contact", every automated message to that customer stops at once and the customer receives nothing further.
5. **Nothing is overwritten.** An inbound message, an AI draft, a team member's edit and a sent message are each stored as a separate record. Nothing that was received or approved is ever changed.
6. **Every action has a name on it.** Every approval, edit, send, booking and change records the team member who made it, or records that the AI or the system made it.
7. **The model proposes; the application decides.** The AI suggests a classification, extracted details and a draft. Application code validates every field. Calendar logic, not the AI, decides which times are free and creates the booking.
8. **Facts come only from the client.** Every factual claim in a reply comes from the client's approved business profile, services, saved replies, FAQs and calendars. The AI never invents prices, guarantees, delivery dates or advice.
9. **The AI says it is an AI.** Every webchat opens with a line telling the customer that the customer is talking to the business's AI assistant.
10. **Failures are visible.** A disconnected channel, a failed send, an AI error or a spending ceiling reached creates a high-priority item in the action queue. Nothing fails silently.
11. **Every inbound connection is verified.** Every webhook (a message one system sends to another when something happens) is checked by its signature or secret before it is accepted.
12. **No voice cloning.** Mybizz-FDA never copies or imitates a real person's voice.

---

## 6. The Product — Feature Set

Each feature carries its number in the suite feature register (`project-library-global/project-suite-scope/mybizz-feature-register.md`), and the same number in every later Mybizz-FDA document. What a feature does is described only in its feature folder, linked below. A shared feature is designed once in `project-library-global`; Mybizz-FDA uses the parts the register gives it.

### f-001 Accounts, roles and sign-in
- [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md)

### f-002 The Vault
- [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md)

### f-003 Registration, onboarding and setup wizard
- [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md)

### f-004 Settings hub and business profile
- [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md)

### f-043 Business profile, knowledge and saved replies
- [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md)

### f-018 Email channel
- [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md)

### f-020 Web form channel
- [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md)

### f-044 Webchat channel
- [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md)

### f-045 Voice in webchat
- [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md)

### f-046 WhatsApp channel
- [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md)

### f-047 SMS channel
- [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md)

### f-048 Enquiry handling
- [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md)

### f-049 Approval modes and action queue
- [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md)

### f-016 Contacts and leads
- [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md)
- Mybizz-FDA's adaptation: [[[mb-1-fda-project-library:features/mb-1-fda-f-016-a/scope]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/features/mb-1-fda-f-016-a/scope.md)

### f-031 Booking
- [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md)

### f-021 One-to-one follow-up
- [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md)

### f-022 AI with the client's own key
- [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md)

### f-005 Dashboard
- [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md)

### f-008 Data, backups and history
- [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md)

### f-009 Security and compliance
- [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md)

### f-010 Design system
- [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md)

### f-006 Help, tooltips and in-app guidance
- [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md)

### f-007 Help button, support tickets and feedback
- [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md)

### f-013 Plan and billing
- [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md)

### f-012 Mybizz management app
- [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md)

### f-011.1 Hosting on a shared Mybizz application server
- [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md)

---

### f-014 Mybizz's own front desk
- [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md)

---

## 7. Price and Sales

- **Price:** one fixed monthly price of £45, with every team member included.
- **No other plans:** no annual plan, no setup fee, no founding offer and no add-ons sold by Mybizz.
- **Costs outside the price, paid by the client directly:** AI use on the client's own OpenRouter key; WhatsApp messages charged by Meta; SMS charged by the client's phone plan; R2 storage above Cloudflare's free tier.
- **Trial:** a prospective client tests Mybizz-FDA on Mybizz's own front desk (f-014).
- **Separate from Mybizz-CS:** a Mybizz-FDA client who wants Mybizz-CS signs up to Mybizz-CS separately.

---

## 8. Brand

The brand name, the messages, the tone of voice, the founder story and the ownership promises are in [[[data-mybizz-mgt:marketing/mybizz-brand-profile]]](C:/data-mybizz-mgt/marketing/mybizz-brand-profile.md), section 3. The look is in `DESIGN.md`.

---

## 9. What Mybizz-FDA Is Not

- Not a marketing tool: no campaigns, broadcasts, cold outreach or list sending, ever.
- Not a payment or invoicing tool.
- Not a general-purpose chatbot or a custom agent builder; the AI answers enquiries within Hard Rules 7 and 8.
- Not a full CRM: no custom objects, custom pipelines or complex permissions.
- Not a website builder or landing-page builder.
- No voice calls, Instagram or LinkedIn messages.
- No native mobile apps; Mybizz-FDA is a web application that works on every screen size.
- No white-label agency portal and no deep third-party CRM integrations.

---

## 10. Architectural Parameters

### 10.1 The five-app structure

| App | Name | Role | Runs on |
|---|---|---|---|
| App 1 | `mb-1-fda-app1` | Development workspace; built by PDLF | Mybizz's Anvil account (Anvil.works) |
| App 2 | `master_template` | Release of App 1; the dependency that holds all logic and forms | Mybizz's Anvil account |
| App 3 | `blank_client_template` | Client instance template: startup module, table definitions, scheduled tasks, Users settings; no forms or server modules | Mybizz's Anvil account |
| App 4 | `[client-name]-fda` | One client instance per client, built from App 3 and depending on App 2; its release image is defined in `mb-1-fda-deploy` | Anvil App Server (the open-source Anvil runtime) on Mybizz's Hetzner Cloud servers, with the databases in Mybizz's Ubicloud service: one container and one database per client |
| Mgmt | Mybizz management app | One management app for every Mybizz business | Mybizz's Anvil account |

### 10.2 One client, one instance, one database
- Mybizz-FDA is never multi-tenant. Every client has its own instance and its own database, and stores its data in its own R2 account. No table carries a client column, because each instance holds one client only.
- Every channel delivers straight to the client's own instance: email by its unique inbound address, WhatsApp through Mybizz's relay, which keeps nothing, SMS by its registered webhook, web form and webchat by the client's own code line.

### 10.3 Hetzner hosting
- Client instances run on Hetzner Cloud servers in the EU, each client in its own container running the Anvil App Server at the one version Mybizz pins, with its own PostgreSQL database in Mybizz's Ubicloud managed database service, which has a standby from the first client.
- Every container runs the same release image, holding App 3, App 2 and the `m3` theme.
- Mybizz runs the application servers itself, so the design covers operating-system security updates, container restarts, monitoring and alerts, and server rebuilds from the release image. Ubicloud runs the database's updates, failover and continuous backups, and every client's nightly backup is also held in its own R2 bucket.
- Each instance answers over HTTPS at its own address, `[client-name].fda.mybizz.live`. Mybizz-FDA builds no website for a client; the instance's only public pages are the client's Privacy Policy and Terms, so a client needs no domain for its instance.

### 10.4 No messaging servers
- Mybizz-FDA runs no messaging gateway, no queue server and no cache server.
- WhatsApp runs on Meta's Cloud API; email on Amazon SES; SMS on the client's phone through SMSGate.
- Burst handling, duplicate checks, follow-up timing and health checks use Anvil Data Tables, Anvil background tasks and Anvil scheduled tasks.

### 10.5 Platform and code standards
- Built on Anvil to the Anvil standard (the `anvil-docs` compilation in `project-library-global` and Anvil Agent References) and to `project-library-global` specifications, ADRs and policies.
- Credentials are held as f-002 sets out: the client's keys (OpenRouter key, SMSGate password, Google and Meta tokens) in the Vault, platform credentials in the instance's settings.
- Server functions are written first; every client call goes through a server function that checks the signed-in user's role.
- Python version and packages match across App 1 and the App 4 release image.

### 10.6 External services

| Service | Used for | Paid by |
|---|---|---|
| Anvil | Apps 1, 2, 3 and 5; App Server runtime for App 4 | Mybizz |
| Hetzner Cloud | App 4 application servers | Mybizz |
| Ubicloud | App 4 databases (managed PostgreSQL) | Mybizz |
| Cloudflare R2 | The client's backups and history, in the client's own account | Client (free tier covers typical use) |
| Amazon SES | Email channel, inbound and outbound | Mybizz |
| Meta WhatsApp Cloud API | WhatsApp channel | Client, directly to Meta |
| SMSGate | SMS channel through the client's phone | Client's phone plan |
| Google Calendar API | Optional busy-time sync for booking | Free |
| OpenRouter | AI replies, with the client's own key | Client, directly to OpenRouter |
| Groq | Voice transcription | Mybizz |
| Amazon Polly | Spoken replies in the client's language | Mybizz |
| Paddle | Subscription billing | Mybizz (fee per sale) |

---

## 11. Design Parameters

- Material Design 3 through `m3-custom-theme`, the package `m3`, making full creative use of its components. Anvil's own M3 theme is never used.
- Forms are built per feature by `mb-form-builder` from approved screen requirements, after the feature's server functions exist.
- Palette, light and dark mode: f-010. Roboto throughout.
- Working screens: action queue (home screen), inbox and customer record, approval, calendar and booking, follow-ups, saved replies and FAQs, dashboard, settings and setup wizard.
- Mybizz-FDA does not open on a chat screen; the action queue is home.
- Accessible to WCAG AA.

---

## 12. Operational Parameters

- **Legal documents published by Mybizz:** terms of service, privacy policy, data processing agreement, sub-processor list and acceptable use policy (holding the one-to-one rule). The client accepts them at sign-up. Their texts are in [[[data-mybizz-mgt:business/mybizz-fda/fda-legal-policies]]](C:/data-mybizz-mgt/business/mybizz-fda/fda-legal-policies.md).
- **Legal documents of the client:** the client writes its own Privacy Policy and Terms in the Clause Builder (f-026); Mybizz never dictates them. They are published on the instance's public pages and linked beside the web form and in the webchat. The AI line opens every webchat.
- **Compliance:** UK GDPR and EU GDPR, with Mybizz as processor and the client as controller; UK PECR and equivalent opt-out rules; Meta's WhatsApp Business policies; Google's API user-data policy; encryption in transit and at rest; no client data used to train AI models.
- **Releases:** every release passes the full test suite in App 1, is released to App 2, and reaches every client instance through the release image.
- **Support:** [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md).
- **Monitoring:** [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) and [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-073/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-073/specification.md).
- **Client exit:** [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-071/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-071/specification.md) sections 1.4 to 1.6; the data the client keeps, [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md).

---

## 13. How Mybizz-FDA Is Built

- Mybizz-FDA enters PDLF at Step 3, new application with context. Its context is the existing material in `mb-1-fda-project-library`, read as intent.
- PDLF Step 11 moves the context into the project library's standard structure; Step 12 designs from this concept and the rest of the context.
- The context is this concept, `mb-1-fda-architecture-reference.md` (for the agent; the technical standard), `mb-1-fda-architecture-explainer.md` (for the developer), `authoritative-schema.md`, `DESIGN.md` and `legal-policies.md`. PDLF adds user flows, screen requirements, specifications, ADRs and policies as the Mybizz project library structure requires.
- Every feature number of this concept, from the suite feature register, `project-library-global/project-suite-scope/mybizz-feature-register.md`, appears in both architecture documents.
- Code files never carry front matter; documents carry `title`, `doc-id` and `updated`.

---

## 14. Success Measures

- A client goes from sign-up to a live front desk in under 30 minutes.
- Enquiries are answered within minutes, measured at 5, 15 and 60 minutes.
- No message is ever sent to a customer who opted out.
- No silent failure: every failure appears in the action queue.
- Clients see, on the dashboard, enquiries answered, meetings booked, activity by channel and activity by team member each month.

---

## 15. Risks and How Mybizz-FDA Answers Them

| Risk | Answer |
|---|---|
| A WhatsApp number is banned | Only Meta's official Cloud API is used, one to one only, with opt-out enforced |
| The AI writes something wrong | Approve before send by default; facts only from the client's own content; nothing overwritten, and every action carries a name |
| AI costs run away | The client's own key with a monthly ceiling and draft-only fallback |
| The client's phone is off, so SMS stops | Health check every 15 minutes; a high-priority item in the action queue |
| Customer data leaks between clients | One instance and one database per client; cross-client access is impossible by design |
| A Hetzner server fails | The server is rebuilt from the release image with no data lost, because the databases are in Ubicloud; a database failure is taken over by its standby; nightly backups in each client's R2 bucket |
| Spam floods the web form or webchat | Spam protection on both, rules first, then AI classification |
| Mail provider rules block access | The email channel uses forwarding and Amazon SES, not mailbox-reading permissions |
