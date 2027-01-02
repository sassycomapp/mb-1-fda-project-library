---
title: "mb-1-fda-architecture-reference"
updated: "2027-01-02"
doc-id: "mb-ff6bca53"
type: project
tags: ["hosting", "database", "security"]
aliases: ["mb-ff6bca53"]
---
# Mybizz-FDA — Architecture Reference

## 0. Authority

This document is the build standard for the architecture of Mybizz-FDA. Agents build from this document. Where `mb-1-fda-concept.md` or `mb-1-fda-architecture-explainer.md` differs from this document on a technical fact, this document is correct. Where this document differs from `mb-1-fda-concept.md` on intent (what the product does, for whom, under which rules), the concept is correct and this document is corrected.

Every feature carries the number and name it has in `mb-1-fda-concept.md` section 6, the numbers of the suite feature register, `project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md`. Detail that has its own home is linked, not repeated:

| Subject | Home |
|---|---|
| Data tables and fields | [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (suite rules); each feature's `{folder}-schema.md` |
| Brand and visual identity | `mybizz-brand-profile.md` (brand, in `data-mybizz-mgt/marketing`); `DESIGN.md` (look); palette colour values in `m3-custom-theme` |
| Legal texts shown to customers | `legal-policies.md` |
| Mybizz's legal texts accepted by clients | [[[data-mybizz-mgt:business/mybizz-fda/fda-legal-policies]]](C:/data-mybizz-mgt/business/mybizz-fda/fda-legal-policies.md) |
| Roles and access | [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) |
| The Vault | [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) |
| Names | [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md) |
| Anvil platform rules | [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) |
| UI rules | [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) |

---

## 1. The Five-App System

The five-app model is Mybizz-wide ([[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md)). This section is the Mybizz-FDA instance of that model.

| App | Role | Repository | Hosted on | Web address |
|---|---|---|---|---|
| App 1 | Development workspace | `mb-1-fda-app1` | Mybizz's Anvil account | `mb-1-fda-app1.mybizz.live` |
| App 2 | `master_template` — the published dependency | `mb-1-fda-app2` | Mybizz's Anvil account | none |
| App 3 | `blank_client_template` — the client app | `mb-1-fda-app3` | Mybizz's Anvil account | none |
| App 4 | Client instances, one per client | release image defined in `mb-1-fda-deploy` | Hetzner and Ubicloud: one container and one database per client | `[client-name].fda.mybizz.live` |
| Mgmt | Mybizz management app, shared by every project | `mb-5-mgmt` | Mybizz's Anvil account | the Mybizz management app's address |

### App 1 — development workspace
- All feature development happens here. Holds every data table (development and test data), every form, every server module and all application code.
- Connected to GitHub as the shared source of truth between Anvil and the local copy agents work in.
- Each release is tagged here. Never a dependency for any client instance.

### App 2 — `master_template`
- The sole source of all server-side logic and all forms for every client instance.
- Receives App 1's tagged release.
- Stateless: holds no client data.
- Built into the release image with App 3.

### App 3 — `blank_client_template`
- The client app every client instance runs.
- Holds the full table definitions (no data), one startup module, the scheduled tasks, the Users service settings and `master_template` as a dependency. Zero server modules, zero forms.
- Each client's App Server builds the client's tables from App 3's table definitions and adds each release's new tables and columns.

### App 4 — client instances
- Each client instance runs on the Anvil App Server, unmodified, at the one version Mybizz pins, as one container named `[client-name]-fda` on a Mybizz Hetzner Cloud server, with its own database in Mybizz's Ubicloud managed PostgreSQL service (section 4).
- Runs the release image: App 3, `master_template` and the `m3` theme. Nothing else.
- Updated through the release image: Mgmt's Release action moves every client instance to each new release.
- The test client instance is a client instance of its own, holding test data only.
- Clients never have access to the container, the database, the server or any source code.

### App 5 — Mybizz management app
- One management app serves every Mybizz business. For Mybizz-FDA it registers clients, provisions, releases to, suspends and removes client instances, receives Paddle notifications and shows each client's health (f-012).
- Communicates with client instances through HTTP endpoints secured with a per-client Bearer token ([[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md)).
- Reaches the Hetzner servers only through the provisioning runner (section 5).
- Holds client-level records only: the client's business name, contact name, email address, phone number and billing address, the Paddle customer and subscription references, the subscription status, the instance address, usage and health figures, and a minimal billing log. Payment data stays with Paddle.

---

## 2. Rule: No Forms or Server Modules in App 3

Every client instance runs App 3 on `master_template`. A form or server module added to App 3 silently overrides `master_template` for every client, and later fixes to that form or module stop reaching clients.

- App 3 holds only its startup module, table definitions, scheduled tasks and Users settings.
- A change needed for one client is made in App 1, tested on the test client instance, and released into `master_template`; every client instance then receives it.
- App 3's repository and `mb-1-fda-deploy` carry a README stating this rule ([[[default:adr-global/adr-client-instance-readme-five-app-system]]](C:/dev/project-library-global/adr-global/adr-client-instance-readme-five-app-system.md)); the image build stops if App 3 holds a form or server module.

### App 3 and `mb-1-fda-deploy`

The method is [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md). Mybizz-FDA's own contents:

| Item | Mybizz-FDA |
|---|---|
| Tables applied | the tables of the features and parts the feature register gives it, each in its feature's `{folder}-schema.md` |
| Startup form | `auth.LoginForm` in `master_template` |
| Anvil dependencies | `master_template`; through it, `m3` and Anvil Routing |
| Users service settings | Email and password; two-factor authentication for every team member, the Owner on FIDO2; new sign-ups off |
| Python packages | `pyotp` (the Vault code) |
| Container and address | `[client-name]-fda` at `[client-name].fda.mybizz.live` |

Scheduled tasks, in addition to those every App 3 holds:

| Task | Schedule (UTC) | Feature |
|---|---|---|
| Device check: a stale SMS phone raises a high-priority action-queue item | Every 15 minutes | f-047 |
| Lead follow-up: drafts the follow-up of each lead due one, under the approval mode | Every hour | f-021 |
| Booking reminders: email, and the front desk channel the booking came from, at 24 hours and 1 hour before each confirmed booking | Every 15 minutes | f-031 |
| Calendar watches: `renew_calendar_watches` renews each team member's Google Calendar watch | Daily | f-031 |

---

## 3. Data Isolation

- Each client instance is a separate App Server with a separate database. `app_tables` always resolves to the current client's data. Cross-client access is architecturally impossible.
- No table carries a client or workspace column.
- `master_template` holds no client data. All state lives in the client's own database and the client's own R2 bucket.
- Mybizz does not copy a client's customer data into Mgmt.
- Each client's database has its own database user, which can reach that database only.

---

## 4. Hosting (Hetzner Cloud)

### 4.1 Servers
| Server | Role | Notes |
|---|---|---|
| Application server(s) | `CPX42`; runs the client containers, Caddy and the provisioning runner | Ubuntu LTS; Docker; Hetzner firewall allows ports 22 (SSH, key only, from the developer's addresses), 80 and 443 |
| Database service | Mybizz's Ubicloud managed PostgreSQL, shared by every Mybizz business: one database and one database user per client, with a standby promoted automatically if the primary fails | Accepts connections only from Mybizz's Hetzner servers, over TLS with full verification |

- Region: Hetzner Nuremberg for the application servers; Ubicloud Germany for the database service. Hosting follows `spec-client-instance-hosting` in `project-library-global`.
- Hetzner automated server backups are switched on for every server.
- Operating-system security updates install automatically (`unattended-upgrades`); a reboot that an update needs happens in the Sunday 06:00 UK maintenance window.

### 4.2 Client containers
- One Docker container per client from the release image, named `[client-name]-fda`, started with the client's database address, the instance's `encryption_key` and its origin `https://[client-name].fda.mybizz.live`.
- Memory: 1 GiB to start; Mgmt raises a container to 2 GiB above 80% memory use and messages the developer. Mgmt never reduces a size.
- Caddy, the reverse proxy on each application server, gives every instance its HTTPS certificate automatically and routes `[client-name].fda.mybizz.live` to the client's container.
- DNS: at New client, Mgmt writes the client's own record, `[client-name].fda.mybizz.live`, in Cloudflare, proxied through Cloudflare's web firewall, pointing to the application server that holds the client's container, and approves that name on the server's runner, so Caddy obtains its certificate. A client moved to another server has its record rewritten by Mgmt.

### 4.3 Capacity and fair use
| Resource | Limit per client | Action at the limit |
|---|---|---|
| Database connections | 3 per database user | Further requests queue |
| Query time | 60 seconds | Query cancelled and logged |
| Idle open transaction | 120 seconds | Session ended |
| Database size | Warning at 1 GiB; limit 2 GiB | Imports pause; developer notified |
| Container memory | Warning at 80% of 1 GiB; limit 2 GiB | Mgmt raises to 2 GiB; developer notified above that |
| Outbound messages, every channel | Hard hourly limit per channel (f-048 rule 10) | Further sends refused; each reply stays approved, with the reason |
| Data transfer | Warning at 150 GB a month; limit 500 GB | Client and developer notified |

The database limits are held by PostgreSQL on each client's database user; Mgmt measures the rest.

### 4.4 Monitoring
- Every client instance reports its memory, database size, message volumes, channel health and last team-member sign-in to Mgmt on a schedule.
- UptimeRobot calls Mgmt's status endpoint every 5 minutes and alerts the developer if Mgmt fails or a client instance has not reported for 30 minutes.
- Disk use above 75% on any server alerts the developer.

### 4.5 Backups and restore
- Each night each client instance copies its data to the client's own R2 bucket, where each copy is locked for its retention period ([[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) rules 3 to 5).
- Ubicloud backs up the database service continuously, kept 7 days with restore to any minute; Hetzner server backups cover the application servers.
- Each month one client backup is restored into a scratch instance on that client's own server, its row counts are checked against the source and the scratch instance is removed ([[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 9).

---

## 5. Provisioning, Registration and Exit (f-003, f-012)

### 5.1 The provisioning runner
- A small Python service, the provisioning runner, runs on the application server and calls Mgmt over HTTPS with its server's own token. No inbound port is opened for it.
- The runner carries out only the functions of [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 7.
- Each function uses fixed commands with checked arguments; the runner never runs free-form commands.

### 5.2 Registration
1. The client registers on mybizz.live. As part of registration, the client opens a free Cloudflare account in the client's own name, switches R2 on and invites Mybizz's Cloudflare user as a member with access to R2 only.
2. The client then pays through Paddle checkout. Mgmt creates the client record.
3. Mgmt's New client action, through the runner, creates the client's database and database user, the instance's `encryption_key` and Bearer token, and the container `[client-name]-fda`; the App Server builds the client's tables.
4. Mgmt accepts the Cloudflare invitation, creates the client's R2 bucket and a token for that bucket only, creates the client's Amazon SES inbound address, and writes every key into the client's settings file as platform credentials (f-002).
5. Mgmt creates the Owner's user and sends the Owner the sign-in link. The Owner completes the setup wizard in the instance (f-003).

### 5.3 Non-payment
Driven by Paddle notifications to Mgmt: a grace warning on day 1, suspension of the team area on day 7 (the instance shows a payment notice); the channels to the client's customers keep working until day 30 and stop from day 31; on day 37 the client exit runs (5.4). The client's data is never withheld: the client keeps its R2 bucket.

### 5.4 Exit
On cancellation, or on day 37 of non-payment, Mgmt closes the instance, exports the client's data to the client's R2 bucket, disconnects the channels and removes the instance, as [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-071/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-071/specification.md) sections 1.4 to 1.6 set out.

---

## 6. Development Workflow

- Agents work in the local copy of App 1; the developer pushes to GitHub; Anvil syncs from GitHub.
- Changes made in the Anvil Designer are pulled into the local copy before any agent edits code.
- Server functions for a feature are written first; then `mb-form-builder` builds the feature's forms from the approved screen requirements; then Claude Code wires the forms to the server functions, and a helper reviews the wiring.
- This workflow applies to App 1 only (section 2).

---

## 7. Package Structure

```
client_code/
  auth/         vault/        data/         help/         billing/
  policies/
  layouts/      shared/       components/   dashboard/
  queue/        inbox/        contacts/     bookings/
  followups/    knowledge/    settings/     onboarding/
  webchat/

server_code/
  server_vault/      server_data/       server_help/       server_billing/
  server_policies/
  server_shared/     server_auth/       server_channels/   server_pipeline/
  server_contacts/   server_bookings/   server_followups/  server_knowledge/
  server_ai/         server_storage/    server_dashboard/  server_settings/
  server_management/ server_webchat/
```

- `server_channels/` holds one module per channel (`email_channel`, `webform_channel`, `whatsapp_channel`, `sms_channel`) with that channel's webhook endpoint, signature check and send function, and the shared outbound rate limit.
- `server_pipeline/` holds enquiry handling (f-048): burst combining, duplicate check, contact matching, AI classification and drafting, validation and routing to the action queue.
- `server_ai/` holds the OpenRouter client (f-022) and the client of Mgmt's AI and voice gateway (`mb-5-mgmt` f-079), through which the instance reaches Groq transcription and Amazon Polly speech (f-045).
- `server_storage/` holds all Cloudflare R2 access (f-008).
- `server_management/` holds the management HTTP endpoints called by Mgmt.
- `webchat/` and `server_webchat/` hold the embeddable web form and chat bubble (f-020, f-044, f-045).
- `shared/translations/` holds one phrase file per screen language (f-006).

---

## 8. Module Architecture

The three-tier module pattern (forms, client modules, server modules, pure logic modules) is defined in [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) section 3. Every server function a form calls checks the signed-in user's role before doing anything.

---

## 9. Navigation

- Team members use the `m3` `NavigationRailLayout`, which becomes a drawer on a phone, with `NavigationLink` items: Action queue (home), Dashboard, Inbox, Contacts, Leads, Calendar, Services, Knowledge, Policies, Analytics, Settings, Help. Each role sees only the links it may use.
- Every page carries the Mybizz always-available controls (f-006).
- Customers never see the team app. They see the web form and chat bubble on the client's website (section 11) and the instance's public pages: Privacy Policy, Terms, booking (`/book`, `/book/{team member}`), manage-booking and holding pages.

---

## 10. Startup and Authentication Routing

- The startup form, `auth.LoginForm`, applies the saved palette and mode, then routes: no signed-in user → sign-in; signed-in user with setup incomplete → setup wizard (Owner only; other roles see a "setup in progress" page); otherwise → action queue.
- Anvil Users service: email and password, two-factor authentication required for every team member, the Owner on FIDO2 ([[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md)).
- New sign-ups are off; users are created by Mgmt (the Owner) or by the Owner or a Manager (other team members, f-001 rule 16).

---

## 11. The Website Embeds (f-020, f-044, f-045)

- The one line of code, its script `/_/api/embed.js`, the enquiry form and its spam protection are designed in [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (f-020.1); the chat bubble on the same line is f-044's.
- The chat bubble opens with the AI line (Hard Rule 9) and a link to the client's Privacy Policy, published on the instance's public pages (f-026).

---

## 12. Feature Architecture

The front desk features, f-043 to f-049, are shared features. Their specifications are in `project-library-global/shared-features/shared-f-nnn/specification.md`.

### f-001 Accounts, roles and sign-in
- Designed once in [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md).

### f-003 Registration, onboarding and setup wizard
- Designed in [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); the `mb-1-fda` steps and finish screen are in its specification, section 1.4.

### f-018 Email channel
- Designed in [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); Mybizz-FDA uses forwarding (f-018.1) and sending (f-018.2), with the reply address of rule 8 when the client has no domain.

### f-020 Web form channel
- Designed in [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); Mybizz-FDA uses the enquiry form (f-020.1).

### f-016 Contacts and leads
- Designed in [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md), with Mybizz-FDA's adaptation in `features/mb-1-fda-f-016-a`: no segments, lead stages moved by the front desk, notes as timeline events.
- Lead stages fixed: `new_enquiry`, `responded`, `meeting_booked`, `proposal_quote`, `won`, `lost_not_fit`, `stalled`.

### f-031 Booking
- The one Mybizz booking engine (`project-library-global`), in its meetings-only form: `services` (meeting types, durations, `buffer_minutes`), `availability_rules`, `availability_exceptions`, `bookings` and `recurring_series` (recurring meetings: weekly, every two weeks or monthly), with `bookings.lead_id` linking each meeting to its lead.
- Optional Google Calendar busy-time sync per team member (`calendar_connections`): Google OAuth with the `calendar.app.created` and `calendar.freebusy` scopes; the refresh token is in the Vault. Busy times are removed from the free times; each booking is written to a "Mybizz bookings" calendar (`bookings.google_event_id`); a calendar watch per team member picks up a deleted or moved event and flags the booking for the team member to reschedule or cancel, with a `booking_changed` action-queue item.
- Free times: the assigned team member's availability, or the union of the availability of every team member who delivers the service when no team member is assigned, minus bookings, busy times and buffers, in the client's time zone.
- The AI never proposes a time; the server offers the computed times and creates the booking when the customer chooses one.

### f-021 One-to-one follow-up
- Designed in [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md); Mybizz-FDA uses the follow-up (f-021.1).

### f-022 AI with the client's own key
- Designed in [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); Mybizz-FDA uses f-022.2 to f-022.10 and f-022.15 (decision 47).

### f-005 Dashboard
- Designed in [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); the `mb-1-fda` cards, alerts and views are in its specification, sections 1.2 to 1.4.

### f-008 Data, backups and history
- Designed in [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md).

### f-006 Help, tooltips and in-app guidance
- Designed in [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- AI replies (f-048) in the language of the customer's message when that is English, French, German, Spanish or Italian, and in English otherwise.

### f-013 Plan and billing
- Designed in [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md); Mybizz-FDA takes f-013.1 only.

### f-012 Mybizz management app
- Section 1 (Mgmt) and section 5.

### f-014 Mybizz's own front desk
- Mybizz's own instance is a normal client instance, `mybizz.fda.mybizz.live`, whose embed runs on mybizz.live.

---

## 13. Technical Stack

| Layer | Technology |
|---|---|
| Platform | Anvil.works for Apps 1, 2, 3 and 5; Anvil App Server on Hetzner Cloud for App 4 |
| UI | `m3-custom-theme` (package `m3`) |
| Database | Anvil Data Tables on PostgreSQL, one database per client |
| Reverse proxy and HTTPS | Caddy |
| Email | Amazon SES (inbound and outbound) |
| WhatsApp | Meta WhatsApp Cloud API |
| SMS | SMSGate cloud server mode with the client's Android phone |
| Calendar | Mybizz booking engine; optional Google Calendar API busy-time sync |
| AI replies | OpenRouter with the client's own key |
| Voice | Groq Whisper (speech to text); Amazon Polly in the language of the reply (f-045), with browser SpeechSynthesis in the same language if Polly does not answer (text to speech) |
| Storage | Cloudflare R2 in the client's own account |
| Billing | Paddle, through Mgmt |
| DNS | Cloudflare (mybizz.live) |

---

## 14. Platform Constraints

- The Anvil App Server version is pinned by Mybizz; every upgrade is the developer's decision and passes the full test suite first.
- Background tasks run inside the client's container; long waits use scheduled tasks, not sleeping background tasks, except the 12-second burst wait.
- HTTP endpoints of a client instance are public by nature; each one checks a signature, a token or an allowed origin before acting.
- Google OAuth uses only sensitive scopes (no restricted Gmail scopes), so Google app verification applies without a security assessment.

## 15. Schema Rules

Rules every Mybizz-FDA table follows, in addition to the suite rules of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

- **One instance, one client.** No table carries a client or workspace column.
- **UTC.** Every `datetime` is stored in UTC and shown in `business_profile.timezone` (an IANA time zone).
- **Nothing overwritten.** Rows of `messages` are never edited after they are received, sent or approved, and never deleted while the contact exists; only their status columns change (Hard Rule 5).
- **A name on every action.** Every row that records an action carries the user who took it, or the actor `ai` or `system` (Hard Rule 6).
- **History outside the tables.** `activity_log` and `webhook_log` rows older than 30 days, backups and exports are kept in the client's R2 bucket (f-008).
- **Credentials only in the Vault**, encrypted ([[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md)).
- **Names** follow [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md). A link column is named `{target}_id`, or in the plural for a multiple link.
- **Allowed values** are lowercase strings, written here as `value1` / `value2`. Code compares against these exact strings.
- **Standard columns.** Every table has `created_at`. Every table whose rows are edited after creation has `updated_at`. Every core table has `metadata` (`simpleObject`).

## Links

- **Governs:** [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) (the five apps); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (client instances); [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (security); [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) (endpoints); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (form rules); [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (code structure).
- **Uses:** [[[mb-1-fda-project-library:docs-local/mb-1-fda-concept]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-concept.md) (the features built); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-explainer]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-explainer.md) (plain explanation); [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (tables); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (the Vault); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (storage and backups); [[[default:anvil-docs/deployment/dependencies]]](C:/dev/project-library-global/anvil-docs/deployment/dependencies.md) (dependency apps); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/_index]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/_index.md) (HTTP endpoints).
- **Topics:** hosting; database; security.
