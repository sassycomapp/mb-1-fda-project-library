---
title: "mb-1-fda-c26-app1-intent-extract"
doc-id: "mb-01d3ebf3"
updated: "2027-01-02"
type: record
aliases: ["mb-01d3ebf3"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: the approved intent that governs the screens of mb-1-fda, and the index of screens.md files

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\design-doc.md` > Mybizz-FDA — Design Doc, run app1

Lines 10 to 12. What the design doc is and what stays the authority

~~~~
PDLF Step 12, route B (existing documents), scoped application. The project's documents stay the authority: this design doc names what they state and adds the decisions of section 14.11 that settle gaps and conflicts between them.

`C` = `docs-local/mb-1-fda-concept.md`; `AR` = `docs-local/mb-1-fda-architecture-reference.md`; `PLG` = `project-library-global`.
~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\design-doc.md` > 14. Specification

Lines 135 to 144. Which features and rules apply

~~~~
## 14. Specification

Every feature of C section 6, with the rules, specification sections, tables, tests and decisions that apply to Mybizz-FDA, each in its own home. All are `common` except f-031 Booking (`trade`). Every feature has a feature folder in `PLG/shared-features/` (f-016 also adapted in `features/mb-1-fda-f-016-a/`). f-003.1 registration is built in Mgmt. f-012 and f-014 are Mgmt's and Mybizz's own instance work that the instance connects to. C sections 1, 5, 7, 9, 10, 11 and 12 and AR sections 1 to 15 apply whole: the 12 hard rules (C 5), price and sales (C 7; `adr-local/adr-no-annual-plan-and-no-referral-credit`), exclusions (C 9), design and operation (C 11, 12; `docs-local/DESIGN.md`), client notices (`legal-local/legal-policies.md` section 7).

### 14.0 Rules of the project's own documents

- Hard rules (C 5): 1 one to one only; 2 no payments; 3 approve before send by default; 4 opt-out is immediate; 5 nothing is overwritten; 6 every action has a name; 7 model proposes, application decides; 8 facts only from the client; 9 the AI says it is an AI; 10 failures are visible; 11 every inbound connection is verified; 12 no voice cloning. All `common`.
- Build standard (AR): 1 five apps; 2 no forms or server modules in App 3; 3 data isolation; 4 hosting; 5 provisioning, registration and exit; 6 development workflow; 7 package structure; 8 module architecture; 9 navigation; 10 startup and sign-in routing; 11 website embeds; 12 feature architecture; 13 technical stack; 14 platform constraints; 15 schema rules. All `common`.
- Project decisions: `adr-local/adr-no-annual-plan-and-no-referral-credit`, `adr-no-payments-and-no-money-records`, `adr-conversation-only-email`, `adr-front-desk-reads-booking-data`; adaptation `mb-1-fda-f-016-a` rules 1 no segments; 2 front desk moves lead stages; 3 email or telephone; 4 company as text; 5 other f-016 rules unchanged. All `common`.
- Library rules (`AGENTS.md`) 1 to 15 apply in every step.
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\design-doc.md` > 21. Scope

Lines 569 to 581. Approved scope

~~~~
## 21. Scope

**Goals**

- Every enquiry on the five channels is captured, drafted and waiting for a decision, or raised as a failure.
- A reply is sent in one click, in the client's voice, from the client's facts only.
- A first call is booked without back-and-forth, and a quiet lead is followed up.
- The client sees enquiries, reply speed, who handled them and meetings booked.
- One client is set up in 30 minutes or less at £45 a month.

**Non-goals:** the exclusions of C section 9 and the parts not taken in section 14: no payments, no marketing email, no mailboxes, no demo app, no public website, no annual plan.

Deferred and refused work: see NOT in scope.
~~~~

### 4. `C:\pdlf\app-factory\phase-c-design-and-plan\c21-config.md` > After the gate

Lines 97 to 97. What the concept-locked gate fixes

~~~~
No feature is added after `concept-locked` without the gate being reopened by a deviation David authorises. Entries for forms and functions already on the tickets may still be added to the access matrix. Every other change follows [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md), A Change After a Gate.
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Mybizz-FDA App 1: screen requirement index

Lines 9 to 77. Index of the screens.md files, app1

~~~~
# Mybizz-FDA App 1: screen requirement index

Every form the tickets name, in build order. A screens file is named by its path below `project-library-global`. No screen requirement existed before this step, so every form is `new`.

| Order | Form | Ticket | Feature | Screens file | State | Help videos | Written |
|---|---|---|---|---|---|---|---|
| 1 | layouts.AdminLayout | 01 | f-010 | [[[default:shared-features/shared-f-010/screens]]](C:/dev/project-library-global/shared-features/shared-f-010/screens.md) | new | none | yes |
| 2 | layouts.CustomerLayout | 01 | f-010 | [[[default:shared-features/shared-f-010/screens]]](C:/dev/project-library-global/shared-features/shared-f-010/screens.md) | new | none | yes |
| 3 | layouts.BlankLayout | 01 | f-010 | [[[default:shared-features/shared-f-010/screens]]](C:/dev/project-library-global/shared-features/shared-f-010/screens.md) | new | none | yes |
| 4 | layouts.ErrorLayout | 01 | f-010 | [[[default:shared-features/shared-f-010/screens]]](C:/dev/project-library-global/shared-features/shared-f-010/screens.md) | new | none | yes |
| 5 | components.TooltipSwitch | 03 | f-006 | [[[default:shared-features/shared-f-006/screens]]](C:/dev/project-library-global/shared-features/shared-f-006/screens.md) | new | tooltips_switch | yes |
| 6 | components.HelpMenu | 04 | f-006 | [[[default:shared-features/shared-f-006/screens]]](C:/dev/project-library-global/shared-features/shared-f-006/screens.md) | new | none | yes |
| 7 | components.VideoPlayer | 04 | f-006 | [[[default:shared-features/shared-f-006/screens]]](C:/dev/project-library-global/shared-features/shared-f-006/screens.md) | new | none | yes |
| 8 | auth.LoginForm | 05 | f-001 | [[[default:shared-features/shared-f-001/screens]]](C:/dev/project-library-global/shared-features/shared-f-001/screens.md) | new | account_sign_in | yes |
| 9 | auth.SetPasswordForm | 05 | f-001 | [[[default:shared-features/shared-f-001/screens]]](C:/dev/project-library-global/shared-features/shared-f-001/screens.md) | new | account_first_sign_in | yes |
| 10 | settings.UsersForm | 06 | f-001 | [[[default:shared-features/shared-f-001/screens]]](C:/dev/project-library-global/shared-features/shared-f-001/screens.md) | new | team_invite, team_roles | yes |
| 11 | settings.AccountForm | 06 | f-001 | [[[default:shared-features/shared-f-001/screens]]](C:/dev/project-library-global/shared-features/shared-f-001/screens.md) | new | account_details, calendar_connect | yes |
| 12 | settings.AuditForm | 06 | f-001 | [[[default:shared-features/shared-f-001/screens]]](C:/dev/project-library-global/shared-features/shared-f-001/screens.md) | new | team_audit_trail | yes |
| 13 | settings.SettingsForm | 07 | f-004 | [[[default:shared-features/shared-f-004/screens]]](C:/dev/project-library-global/shared-features/shared-f-004/screens.md) | new | settings_overview | yes |
| 14 | settings.BusinessProfileTab | 07 | f-004 | [[[default:shared-features/shared-f-004/screens]]](C:/dev/project-library-global/shared-features/shared-f-004/screens.md) | new | settings_business_profile | yes |
| 15 | settings.ThemeTab | 08 | f-010 | [[[default:shared-features/shared-f-010/screens]]](C:/dev/project-library-global/shared-features/shared-f-010/screens.md) | new | settings_palette | yes |
| 16 | settings.VaultForm | 09 | f-002 | [[[default:shared-features/shared-f-002/screens]]](C:/dev/project-library-global/shared-features/shared-f-002/screens.md) | new | vault_open, vault_store_key | yes |
| 17 | crm.ContactListForm | 12 | f-016 | [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md) | new | contacts_overview, contacts_export | yes |
| 18 | crm.ContactForm | 12 | f-016 | [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md) | new | contact_record, contact_do_not_contact | yes |
| 19 | crm.LeadsForm | 13 | f-016 | [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md) | new | leads_stages | yes |
| 20 | crm.ImportForm | 14 | f-016 | [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md) | new | contacts_import | yes |
| 21 | crm.MergeForm | 14 | f-016 | [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md) | new | contacts_merge | yes |
| 22 | services.ServicesForm | 15 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | services_add | yes |
| 23 | bookings.AvailabilityForm | 15 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | availability_set | yes |
| 24 | settings.BookingTab | 15 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | settings_hours | yes |
| 25 | policies.PolicyListForm | 16 | f-026 | [[[default:shared-features/shared-f-026/screens]]](C:/dev/project-library-global/shared-features/shared-f-026/screens.md) | new | policies_create | yes |
| 26 | policies.PolicyEditorForm | 16 | f-026 | [[[default:shared-features/shared-f-026/screens]]](C:/dev/project-library-global/shared-features/shared-f-026/screens.md) | new | policies_publish | yes |
| 27 | public_pages.PolicyForm | 16 | f-026 | [[[default:shared-features/shared-f-026/screens]]](C:/dev/project-library-global/shared-features/shared-f-026/screens.md) | new | public_policy | yes |
| 28 | settings.LegalPagesTab | 16 | f-026 | [[[default:shared-features/shared-f-026/screens]]](C:/dev/project-library-global/shared-features/shared-f-026/screens.md) | new | policies_create | yes |
| 29 | settings.LegalAckTab | 16 | f-026 | [[[default:shared-features/shared-f-026/screens]]](C:/dev/project-library-global/shared-features/shared-f-026/screens.md) | new | settings_legal_ack | yes |
| 30 | settings.EmailTab | 17 | f-018 | [[[default:shared-features/shared-f-018/screens]]](C:/dev/project-library-global/shared-features/shared-f-018/screens.md) | new | settings_email_forwarding, settings_email_templates | yes |
| 31 | bookings.CalendarForm | 18 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | calendar_overview | yes |
| 32 | bookings.BookingForm | 18 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | booking_new, booking_manage | yes |
| 33 | bookings.PublicBookingForm | 19 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | public_booking | yes |
| 34 | bookings.ManageBookingForm | 19 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | public_manage_booking | yes |
| 35 | bookings.RecurringForm | 20 | f-031 | [[[default:shared-features/shared-f-031/screens]]](C:/dev/project-library-global/shared-features/shared-f-031/screens.md) | new | booking_repeat | yes |
| 36 | settings.AiTab | 22 | f-022 | [[[default:shared-features/shared-f-022/screens]]](C:/dev/project-library-global/shared-features/shared-f-022/screens.md) | new | settings_ai_key | yes |
| 37 | components.AssistButton | 22 | f-022 | [[[default:shared-features/shared-f-022/screens]]](C:/dev/project-library-global/shared-features/shared-f-022/screens.md) | new | ai_helper | yes |
| 38 | knowledge.KnowledgeForm | 23 | f-043 | [[[default:shared-features/shared-f-043/screens]]](C:/dev/project-library-global/shared-features/shared-f-043/screens.md) | new | knowledge_faqs, knowledge_replies | yes |
| 39 | inbox.InboxForm | 25 | f-048 | [[[default:shared-features/shared-f-048/screens]]](C:/dev/project-library-global/shared-features/shared-f-048/screens.md) | new | inbox_overview | yes |
| 40 | inbox.ThreadForm | 25 | f-048 | [[[default:shared-features/shared-f-048/screens]]](C:/dev/project-library-global/shared-features/shared-f-048/screens.md) | new | inbox_approve | yes |
| 41 | queue.ActionQueueForm | 26 | f-049 | [[[default:shared-features/shared-f-049/screens]]](C:/dev/project-library-global/shared-features/shared-f-049/screens.md) | new | queue_overview | yes |
| 42 | settings.ApprovalTab | 26 | f-049 | [[[default:shared-features/shared-f-049/screens]]](C:/dev/project-library-global/shared-features/shared-f-049/screens.md) | new | settings_approval, settings_follow_up | yes |
| 43 | settings.ChannelsTab | 27 | f-020 | [[[default:shared-features/shared-f-020/screens]]](C:/dev/project-library-global/shared-features/shared-f-020/screens.md) | new | settings_channels | yes |
| 44 | settings.WebchatTab | 30 | f-044 | [[[default:shared-features/shared-f-044/screens]]](C:/dev/project-library-global/shared-features/shared-f-044/screens.md) | new | settings_webchat | yes |
| 45 | settings.VoiceTab | 31 | f-045 | [[[default:shared-features/shared-f-045/screens]]](C:/dev/project-library-global/shared-features/shared-f-045/screens.md) | new | settings_voice | yes |
| 46 | settings.WhatsAppTab | 32 | f-046 | [[[default:shared-features/shared-f-046/screens]]](C:/dev/project-library-global/shared-features/shared-f-046/screens.md) | new | settings_whatsapp | yes |
| 47 | settings.SmsTab | 33 | f-047 | [[[default:shared-features/shared-f-047/screens]]](C:/dev/project-library-global/shared-features/shared-f-047/screens.md) | new | settings_sms | yes |
| 48 | dashboard.DashboardForm | 34 | f-005 | [[[default:shared-features/shared-f-005/screens]]](C:/dev/project-library-global/shared-features/shared-f-005/screens.md) | new | dashboard_overview | yes |
| 49 | analytics.AnalyticsForm | 34 | f-005 | [[[default:shared-features/shared-f-005/screens]]](C:/dev/project-library-global/shared-features/shared-f-005/screens.md) | new | analytics_overview | yes |
| 50 | help.HelpForm | 35 | f-007 | [[[default:shared-features/shared-f-007/screens]]](C:/dev/project-library-global/shared-features/shared-f-007/screens.md) | new | help_send | yes |
| 51 | settings.DataTab | 36 | f-008 | [[[default:shared-features/shared-f-008/screens]]](C:/dev/project-library-global/shared-features/shared-f-008/screens.md) | new | settings_export, settings_history | yes |
| 52 | storage.ExitForm | 36 | f-008 | [[[default:shared-features/shared-f-008/screens]]](C:/dev/project-library-global/shared-features/shared-f-008/screens.md) | new | account_exit | yes |
| 53 | privacy.DataRequestsForm | 37 | f-009 | [[[default:shared-features/shared-f-009/screens]]](C:/dev/project-library-global/shared-features/shared-f-009/screens.md) | new | privacy_request | yes |
| 54 | billing.PlanForm | 38 | f-013 | [[[default:shared-features/shared-f-013/screens]]](C:/dev/project-library-global/shared-features/shared-f-013/screens.md) | new | settings_plan | yes |
| 55 | billing.SuspendedForm | 38 | f-013 | [[[default:shared-features/shared-f-013/screens]]](C:/dev/project-library-global/shared-features/shared-f-013/screens.md) | new | account_suspended | yes |
| 56 | onboarding.WizardForm | 40 | f-003 | [[[default:shared-features/shared-f-003/screens]]](C:/dev/project-library-global/shared-features/shared-f-003/screens.md) | new | wizard_overview | yes |
| 57 | public_pages.HoldingForm | 40 | f-003 | [[[default:shared-features/shared-f-003/screens]]](C:/dev/project-library-global/shared-features/shared-f-003/screens.md) | new | public_holding | yes |

## Forms in `client_code` that no ticket names

`Form1`, the starter screen; ticket 01 replaces it, with the starter layout `BaseLayout`.

Server-served pages, which are not forms and have their screen requirements with their feature: the confirm page of a new sign-in email `/_/api/account/confirm-email` (ticket 06, f-001), the enquiry form page `/_/embed/form` (ticket 27, f-020) and the chat page `/_/embed/chat` (tickets 30 and 31, f-044).
~~~~
