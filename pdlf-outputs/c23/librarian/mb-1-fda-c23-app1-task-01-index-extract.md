---
title: "mb-1-fda-c23-app1-task-01-index-extract"
doc-id: "mb-3500e220"
updated: "2026-12-31"
type: record
aliases: ["mb-3500e220"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 01: the requirement index, for the table of all features

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Mybizz-FDA App 1: screen requirement index

Lines 11 to 77. Every form, its feature and order: the source of the table of all features, and the server-served pages

~~~~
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

Server-served pages, which are not forms and have their screen requirements with their feature: the enquiry form page `/_/embed/form` (ticket 27, f-020) and the chat page `/_/embed/chat` (tickets 30 and 31, f-044).
~~~~
