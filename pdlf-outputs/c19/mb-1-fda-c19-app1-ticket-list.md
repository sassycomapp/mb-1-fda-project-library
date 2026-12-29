---
title: "Mybizz-FDA App 1: Ticket List"
updated: "2026-12-27"
doc-id: "mb-41a16c1c"
type: record
aliases: ["mb-41a16c1c"]
---

# Mybizz-FDA App 1: ticket list

Every ticket in build order. Forms are module paths under `client_code`, in the packages of `spec-ui-standards` section 4; the `forms` keys of `access-matrix.yaml` take these names as each ticket is built. A ticket is finished when its file in this folder is complete.

| # | Ticket | Feature | Forms | Finished |
|---|---|---|---|---|
| 01 | `01-f-010-layouts-and-palettes.md` | f-010 | layouts.AdminLayout, layouts.CustomerLayout, layouts.BlankLayout, layouts.ErrorLayout | yes |
| 02 | `02-f-006-4-language-and-phrases.md` | f-006.4 | none | yes |
| 03 | `03-f-006-1-tooltips-and-switch.md` | f-006.1, f-006.2 | components.TooltipSwitch | yes |
| 04 | `04-f-006-3-help-video-menu.md` | f-006.3 | components.HelpMenu, components.VideoPlayer | yes |
| 05 | `05-f-001-sign-in-and-second-factor.md` | f-001 | auth.LoginForm, auth.SetPasswordForm | yes |
| 06 | `06-f-001-users-account-and-audit.md` | f-001 | settings.UsersForm, settings.AccountForm, settings.AuditForm | yes |
| 07 | `07-f-004-settings-and-business-profile.md` | f-004 | settings.SettingsForm, settings.BusinessProfileTab, settings.LanguageTab | yes |
| 08 | `08-f-010-palette-selector.md` | f-010 | settings.ThemeTab | yes |
| 09 | `09-f-002-vault.md` | f-002 | settings.VaultForm | yes |
| 10 | `10-f-012-management-link.md` | f-012 | none | yes |
| 11 | `11-f-008-storage-backups-and-history.md` | f-008 | none | yes |
| 12 | `12-f-016-contacts-and-timeline.md` | f-016 | crm.ContactListForm, crm.ContactForm | yes |
| 13 | `13-f-016-leads-and-stages.md` | f-016 | crm.LeadsForm | yes |
| 14 | `14-f-016-import-and-merge.md` | f-016 | crm.ImportForm, crm.MergeForm | yes |
| 15 | `15-f-031-1-services-and-availability.md` | f-031.1 | services.ServicesForm, bookings.AvailabilityForm, settings.BookingTab | yes |
| 16 | `16-f-026-policies-and-consent.md` | f-026 | policies.PolicyListForm, policies.PolicyEditorForm, public_pages.PolicyForm, settings.LegalPagesTab, settings.LegalAckTab | yes |
| 17 | `17-f-018-2-email-sending.md` | f-018.2 | settings.EmailTab | yes |
| 18 | `18-f-031-1-calendar-and-bookings.md` | f-031.1 | bookings.CalendarForm, bookings.BookingForm | yes |
| 19 | `19-f-031-1-public-booking-and-manage.md` | f-031.1 | bookings.PublicBookingForm, bookings.ManageBookingForm | yes |
| 20 | `20-f-031-6-reminders-and-recurring.md` | f-031.1, f-031.6 | bookings.RecurringForm | yes |
| 21 | `21-f-031-2-google-calendar.md` | f-031.2 | settings.AccountForm (My calendar) | yes |
| 22 | `22-f-022-ai-key-layer-and-helper.md` | f-022 | settings.AiTab, components.AssistButton | yes |
| 23 | `23-f-043-knowledge-and-saved-replies.md` | f-043 | knowledge.KnowledgeForm | yes |
| 24 | `24-f-048-intake-and-drafting.md` | f-048 | none | yes |
| 25 | `25-f-048-inbox-and-thread.md` | f-048 | inbox.InboxForm, inbox.ThreadForm, settings.ChannelsTab | yes |
| 26 | `26-f-049-approval-and-action-queue.md` | f-049 | queue.ActionQueueForm, settings.ApprovalTab | yes |
| 27 | `27-f-020-1-web-enquiry-form.md` | f-020.1 | capture.EnquiryForm | yes |
| 28 | `28-f-021-1-follow-up.md` | f-021.1 | settings.FollowUpTab | yes |
| 29 | `29-f-018-1-email-receiving.md` | f-018.1 | settings.EmailTab (receiving) | yes |
| 30 | `30-f-044-webchat.md` | f-044 | webchat.ChatWidgetForm, settings.WebchatTab | yes |
| 31 | `31-f-045-voice-in-webchat.md` | f-045 | webchat.ChatWidgetForm (voice), settings.VoiceTab | yes |
| 32 | `32-f-046-whatsapp.md` | f-046 | settings.WhatsAppTab | yes |
| 33 | `33-f-047-sms.md` | f-047 | settings.SmsTab | yes |
| 34 | `34-f-005-dashboard-and-analytics.md` | f-005 | dashboard.DashboardForm, analytics.AnalyticsForm | yes |
| 35 | `35-f-007-help-and-support.md` | f-007 | help.HelpForm | yes |
| 36 | `36-f-008-data-export-and-exit.md` | f-008 | settings.DataTab, storage.ExitForm | yes |
| 37 | `37-f-009-data-requests-and-retention.md` | f-009 | privacy.DataRequestsForm | yes |
| 38 | `38-f-013-1-plan-and-billing.md` | f-013.1 | billing.PlanForm, billing.SuspendedForm | yes |
| 39 | `39-f-011-1-test-copy.md` | f-011.1 | none (banner on the layouts) | yes |
| 40 | `40-f-003-2-setup-wizard.md` | f-003.2 | onboarding.WizardForm, public_pages.HoldingForm | yes |
| 41 | `41-f-014-2-mybizz-front-desk.md` | f-014.2 | none | yes |

## Groups

| Group | Tickets | What David can try |
|---|---|---|
| 1 Sign in | 01 to 06 | Sign in with a second factor, invite a team member, change language, use tooltips and help videos, read the audit trail |
| 2 Set up the business | 07 to 11 | Fill in the business profile, change the colours, store a key in the Vault. The management link and storage have no screen |
| 3 Customers and services | 12 to 16 | Add and import contacts and leads, set services and opening hours, publish the Privacy Policy |
| 4 Take bookings | 17 to 21 | Book a time as a visitor, receive the emails, reschedule, see the calendar, connect Google Calendar |
| 5 Enquiry to booking | 22 to 28 | Send a web form enquiry, read the drafted reply, approve it, book from the reply, see the follow-up |
| 6 More ways to get in touch | 29 to 33 | Enquire by email, webchat, voice, WhatsApp and SMS |
| 7 Overview, account and new clients | 34 to 41 | See the dashboard, ask for help, export everything, erase a person, see the plan, run the setup wizard |
