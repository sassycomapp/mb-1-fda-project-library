---
title: "mb-1-fda-c26-app1-access-matrix-whole-3-extract"
doc-id: "mb-22f920c6"
updated: "2027-01-02"
type: record
aliases: ["mb-22f920c6"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: access-matrix.yaml whole, line 1367 to the end (part 3 of 3)

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1367 to 1601. Access matrix of this application: server_functions, forms, settings_tabs, writable_fields

~~~~
  create_wizard_steps:
    module: server_code/server_onboarding/wizard.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  sign_in:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: "\u2014"
    returns: "The landing page with owner_factor_needed and setup_complete, or the reason refused; mfa_required names the kinds of factor"
  list_team_members:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: [id, full_name, is_practitioner]
  get_public_header:
    module: server_code/server_settings/settings.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: "\u2014"
    returns: [business_name, logo, business_logo, contact_email, phone, address, app_language]
  list_services:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "Services, intake forms and practitioners"
  get_availability:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: own, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "Weekly rows and dated exceptions"
  get_booking:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "The booking and its series"
  get_booking_page:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: "\u2014"
    returns: "Active services, practitioners, intake fields, time zone"
  get_calendar_connection:
    module: server_code/server_bookings/service.py
    scope: {Owner: own, Manager: own, Admin: own, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: [connected]
  get_legal_acknowledgement:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: [legal_ack_accepted_at, data_governance_ack_accepted_at]
  get_front_desk_settings:
    module: server_code/server_pipeline/inbox.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "Approval mode, pledge, urgent and follow-up settings"
  save_follow_up_settings:
    module: server_code/server_pipeline/inbox.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "followup_delay_hours, followup_max_attempts"
    returns: "Settings"
  get_channel_settings:
    module: server_code/server_capture/capture.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "Allowed domains and each channel state"
  save_allowed_origins:
    module: server_code/server_capture/capture.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "allowed_origins"
    returns: "Settings"
  get_webchat_settings:
    module: server_code/server_channels/webchat.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "Settings and the domains"
  get_voice_settings:
    module: server_code/server_channels/webchat.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "Settings and the voices of the business language"
  get_whatsapp_settings:
    module: server_code/server_channels/whatsapp.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "Availability, number, state and templates"
  list_reports:
    module: server_code/server_dashboard/dashboard.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "The caller's scheduled reports"
  get_export_status:
    module: server_code/server_storage/storage.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "The latest export, its state and end time"
  get_account_state:
    module: server_code/server_management/plan.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: "\u2014"
    returns: "Whether suspended, the reason and dates the role may see"
  confirm_email_page:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    caller: "public endpoint /_/api/account/confirm-email; single-use token"
    changes: "—"
    returns: "—"
  enquiry_form_page:
    module: server_code/server_capture/capture.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    caller: "public endpoint /_/embed/form; allowed origins and rate limit (f-020)"
    changes: "—"
    returns: "—"
  webchat_page:
    module: server_code/server_channels/webchat.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    caller: "public endpoint /_/embed/chat; allowed origins (f-044)"
    changes: "—"
    returns: "—"
  save_practitioner:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: own, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: "is_practitioner (Owner and Manager only), photo, specialisations, meeting_link (own record only)"
    returns: "\u2014"
forms:
  auth.LoginForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  auth.SetPasswordForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  settings.AccountForm: {Owner: own, Manager: own, Admin: own, Staff: own, Customer: none, SignedOut: none}
  settings.UsersForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.AuditForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.VaultForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  onboarding.WizardForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  dashboard.DashboardForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
  analytics.AnalyticsForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  help.HelpForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
  settings.SettingsForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  storage.ExitForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  privacy.DataRequestsForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  billing.PlanForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  crm.ContactListForm: {Owner: all, Manager: all, Admin: all, Staff: none, Customer: none, SignedOut: none}
  crm.ContactForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  crm.ImportForm: {Owner: all, Manager: all, Admin: all, Staff: none, Customer: none, SignedOut: none}
  crm.LeadsForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  policies.PolicyListForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  policies.PolicyEditorForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  public_pages.PolicyForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  bookings.CalendarForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  services.ServicesForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  bookings.AvailabilityForm: {Owner: all, Manager: all, Admin: own, Staff: own, Customer: none, SignedOut: none}
  bookings.PublicBookingForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  bookings.ManageBookingForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  knowledge.KnowledgeForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
  inbox.InboxForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  inbox.ThreadForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  queue.ActionQueueForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
  layouts.AdminLayout: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
  layouts.CustomerLayout: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  layouts.BlankLayout: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  layouts.ErrorLayout: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  components.TooltipSwitch: {Owner: own, Manager: own, Admin: own, Staff: own, Customer: none, SignedOut: none}
  components.HelpMenu: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  components.VideoPlayer: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  components.AssistButton: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
  settings.BusinessProfileTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.ThemeTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  crm.MergeForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.BookingTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.LegalPagesTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.LegalAckTab: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.EmailTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  bookings.BookingForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  bookings.RecurringForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  settings.AiTab: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.ApprovalTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.ChannelsTab: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.WebchatTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.VoiceTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.WhatsAppTab: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.SmsTab: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.DataTab: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  billing.SuspendedForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  public_pages.HoldingForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
settings_tabs:
  business_profile: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  palette: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  hours: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  legal_ack: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  users: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  email: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  channels: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  webchat: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  approval: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  voice: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  ai: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  legal_pages: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  data: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  plan_billing: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  vault: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  setup: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
writable_fields:
  users:
    Owner: [full_name, role, status, phone, language, tooltips_on, is_practitioner, photo, specialisations, meeting_link]  # phone, language, tooltips_on: own account only; photo, specialisations, meeting_link: own account only
    Manager: [full_name, role, status, phone, language, tooltips_on, is_practitioner, photo, specialisations, meeting_link]  # phone, language, tooltips_on: own account only; photo, specialisations, meeting_link: own account only
    Admin: [full_name, phone, language, tooltips_on, photo, specialisations, meeting_link]
    Staff: [full_name, phone, language, tooltips_on, photo, specialisations, meeting_link]
  leads:
    Owner: [stage, assigned_to, next_action, next_action_at, archived]
    Staff: [stage, assigned_to, next_action, next_action_at, archived]  # own leads only
  availability_rules:
    Owner: [days, start, end, practitioner]
    Staff: [days, start, end]
~~~~
