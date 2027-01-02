---
title: "mb-1-fda-c26-app1-access-matrix-whole-2-extract"
doc-id: "mb-5f97d961"
updated: "2027-01-02"
type: record
aliases: ["mb-5f97d961"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: access-matrix.yaml whole, lines 672 to 1366 (part 2 of 3)

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 672 to 1366. Access matrix of this application: server_functions

~~~~
  get_free_times:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    returns: [start, end, practitioner_name]
    changes: Service, practitioner, dates
  create_booking:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: Booking fields
    returns: Booking
  get_booking_by_token:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    returns: [start, end, service_name, status]
    changes: Token, time
  reschedule_by_token:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: Token, time
    returns: Booking
  cancel_by_token:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: Token, time
    returns: Booking
  confirm_booking:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: Booking; cancel_booking also requested_by
    returns: Booking
  complete_booking:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: Booking; cancel_booking also requested_by
    returns: Booking
  mark_no_show:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: Booking; cancel_booking also requested_by
    returns: Booking
  cancel_booking:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: Booking; cancel_booking also requested_by
    returns: Booking
  reschedule_booking:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: Booking; cancel_booking also requested_by
    returns: Booking
  get_calendar_items:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Period, filters
    returns: Items
  save_service:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Fields
    returns: Row
  save_availability:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: own, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: Fields
    returns: Row
  save_exception:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: own, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: exception fields; remove takes the date away
    returns: Row
  save_intake_form:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Fields
    returns: Row
  create_recurring_series:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: Booking, pattern, end
    returns: Series, clashes
  cancel_recurring_series:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: Booking, pattern, end
    returns: Series, clashes
  connect_calendar:
    module: server_code/server_bookings/service.py
    scope: {Owner: own, Manager: own, Admin: own, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "Google's sign-in address; \u2014"
  disconnect_calendar:
    module: server_code/server_bookings/service.py
    scope: {Owner: own, Manager: own, Admin: own, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "Google's sign-in address; \u2014"
  list_faqs:
    module: server_code/server_knowledge/knowledge.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Filters
    returns: Rows
  list_saved_replies:
    module: server_code/server_knowledge/knowledge.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Filters
    returns: Rows
  save_faq:
    module: server_code/server_knowledge/knowledge.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Row
    returns: Row (draft, or approved for Owner and Manager)
  save_saved_reply:
    module: server_code/server_knowledge/knowledge.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Row
    returns: Row (draft, or approved for Owner and Manager)
  approve_faq:
    module: server_code/server_knowledge/knowledge.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Row
    returns: Row
  archive_faq:
    module: server_code/server_knowledge/knowledge.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Row
    returns: Row
  approve_saved_reply:
    module: server_code/server_knowledge/knowledge.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Row
    returns: Row
  archive_saved_reply:
    module: server_code/server_knowledge/knowledge.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Row
    returns: Row
  save_to_faqs:
    module: server_code/server_knowledge/knowledge.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Message
    returns: FAQ
  insert_saved_reply:
    module: server_code/server_knowledge/knowledge.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Reply, contact
    returns: Filled text
  preview_knowledge:
    module: server_code/server_knowledge/knowledge.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Sample question
    returns: The pack
  save_webchat_settings:
    module: server_code/server_channels/webchat.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Settings
    returns: Settings
  reply_in_chat:
    module: server_code/server_channels/webchat.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Session, text
    returns: Message
  save_voice_settings:
    module: server_code/server_channels/voice.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Settings
    returns: Settings
  play_voice_sample:
    module: server_code/server_channels/voice.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Voice
    returns: Audio
  start_whatsapp_connect:
    module: server_code/server_channels/whatsapp.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: The connect page's address
  connect_whatsapp:
    module: server_code/server_channels/whatsapp.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: state, code, account id, phone number id, sign-up path
    returns: Channel status
  disconnect_whatsapp:
    module: server_code/server_channels/whatsapp.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: Channel status
  send_whatsapp_test:
    module: server_code/server_channels/whatsapp.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: Sent
  resubmit_template:
    module: server_code/server_channels/whatsapp.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Template
    returns: Template
  connect_sms:
    module: server_code/server_channels/sms.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014 (Vault entries saved)"
    returns: Channel status
  disconnect_sms:
    module: server_code/server_channels/sms.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: Channel status
  send_sms_test:
    module: server_code/server_channels/sms.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: Sent
  list_inbox:
    module: server_code/server_pipeline/inbox.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: Filters (channel, status, classification)
    returns: Threads
  get_thread:
    module: server_code/server_pipeline/inbox.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: Contact or thread
    returns: Messages
  release_spam:
    module: server_code/server_pipeline/inbox.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Message or email
    returns: Message
  redraft:
    module: server_code/server_pipeline/inbox.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Message
    returns: New draft
  save_front_desk_settings:
    module: server_code/server_pipeline/inbox.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: approval_mode, front_desk_assignee, front_desk_high_value
    returns: Settings
  give_pledge:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Mode
    returns: "\u2014"
  list_items:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Filters
    returns: Items within the role
  approve:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Message
    returns: Sent message
  edit_and_send:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Message, text
    returns: Sent message
  reject:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Message, reason
    returns: "\u2014"
  dismiss_item:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Item, note or time
    returns: Item
  snooze_item:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Item, note or time
    returns: Item
  register_personal_data:
    module: server_code/server_privacy/requests.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  is_restricted:
    module: server_code/server_privacy/requests.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  register_summary:
    module: server_code/server_dashboard/dashboard.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  register_alert:
    module: server_code/server_dashboard/dashboard.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  raise_item:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  register_event:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  fire_event:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  reset_followup:
    module: server_code/server_pipeline/followup.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  is_live:
    module: server_code/server_onboarding/wizard.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  register_step:
    module: server_code/server_onboarding/wizard.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  set_platform_config:
    module: server_code/server_settings/settings.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  get_platform_secret:
    module: server_code/server_vault/vault.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  push_event:
    module: server_code/server_management/link.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  record_health:
    module: server_code/server_management/link.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  register_usage:
    module: server_code/server_management/link.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  create_owner_account:
    module: server_code/server_management/link.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  suspend:
    module: server_code/server_management/link.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  unsuspend:
    module: server_code/server_management/link.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  management_endpoint:
    module: server_code/server_management/link.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: external endpoint, authenticated as its feature specification states
    changes: "—"
    returns: "—"
  r2_service:
    module: server_code/server_storage/storage.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  register_archive:
    module: server_code/server_storage/storage.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  pre_release_backup:
    module: server_code/server_storage/storage.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  restore_from_backup:
    module: server_code/server_storage/storage.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  storage_check:
    module: server_code/server_storage/storage.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  backup_status:
    module: server_code/server_storage/storage.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  restore_drill:
    module: server_code/server_storage/storage.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: background task
    changes: "—"
    returns: "—"
  nightly_copy_task:
    module: server_code/server_storage/storage.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: background task
    changes: "—"
    returns: "—"
  archive_task:
    module: server_code/server_storage/storage.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: background task
    changes: "—"
    returns: "—"
  exit_export:
    module: server_code/server_storage/exit.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  find_or_create_contact:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  add_contact_event:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  register_contact_link:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  record_acceptance:
    module: server_code/server_policies/policies.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  record_notice:
    module: server_code/server_policies/policies.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  send_email:
    module: server_code/server_email/email.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  email_pause:
    module: server_code/server_email/email.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  ses_events_endpoint:
    module: server_code/server_email/email.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: external endpoint, authenticated as its feature specification states
    changes: "—"
    returns: "—"
  ses_inbound_endpoint:
    module: server_code/server_email/email.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: external endpoint, authenticated as its feature specification states
    changes: "—"
    returns: "—"
  process_inbound:
    module: server_code/server_email/email.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: background task
    changes: "—"
    returns: "—"
  retry_ses_events:
    module: server_code/server_email/email.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: background task
    changes: "—"
    returns: "—"
  purge_trash_and_spam:
    module: server_code/server_email/email.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: background task
    changes: "—"
    returns: "—"
  send_booking_reminders:
    module: server_code/server_bookings/service.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: background task
    changes: "—"
    returns: "—"
  renew_calendar_watches:
    module: server_code/server_bookings/service.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: background task
    changes: "—"
    returns: "—"
  connect_calendar_code:
    module: server_code/server_bookings/service.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  calendar_watch_endpoint:
    module: server_code/server_bookings/service.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: external endpoint, authenticated as its feature specification states
    changes: "—"
    returns: "—"
  intake_task:
    module: server_code/server_shared/intake
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: background task
    changes: "—"
    returns: "—"
  drafting_task:
    module: server_code/server_shared/intake
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: background task
    changes: "—"
    returns: "—"
  intake_sweep:
    module: server_code/server_shared/intake
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: background task
    changes: "—"
    returns: "—"
  follow_up_task:
    module: server_code/server_pipeline/followup.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: background task
    changes: "—"
    returns: "—"
  decide:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
  push_notification:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: Mgmt management action (B10)
    changes: "—"
    returns: "—"
  public_chat_endpoints:
    module: server_code/server_channels/webchat.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    caller: public endpoint; session token and rate limit (f-044)
    changes: "—"
    returns: "—"
  is_test_copy:
    module: server_code/server_shared/environment.py
    scope: {Owner: none, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    caller: server only
    changes: "—"
    returns: "—"
~~~~
