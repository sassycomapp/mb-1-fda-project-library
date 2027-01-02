---
title: "mb-1-fda-c26-app1-access-matrix-whole-1-extract"
doc-id: "mb-a70a157f"
updated: "2027-01-02"
type: record
aliases: ["mb-a70a157f"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: access-matrix.yaml whole, lines 4 to 671 (part 1 of 3; lines 1 to 3 are in the access-matrix extract)

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 4 to 671. Access matrix of this application: server_functions

~~~~
server_functions:
  list_users:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    returns: [id, full_name, email, role, status, last_sign_in, is_practitioner]
    changes: "\u2014"
  invite_user:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    step_up_when: the role invited is Owner
    changes: email, full_name, role
    returns: The new user's row id
  resend_invitation:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: user_id
    returns: "\u2014"
  change_role:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: user_id, role
    returns: "\u2014"
  set_account_status:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: user_id, status
    returns: "\u2014"
  end_user_sessions:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: user_id
    returns: "\u2014"
  let_back_in:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: user_id
    returns: "\u2014"
  replace_second_factor:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: token, password, the new factor
    returns: "\u2014"
  add_second_device:
    module: server_code/server_auth/users.py
    scope: {Owner: own, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: the new device
    returns: owner_factor_needed
  replace_other_device:
    module: server_code/server_auth/users.py
    scope: {Owner: own, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: the new device
    returns: "\u2014"
  request_factor_reset:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: email
    returns: "\u2014"
  request_password_reset:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: email
    returns: "\u2014"
  set_password:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: new_password; old_password when changing
    returns: second_factor_needed
  get_my_account:
    module: server_code/server_auth/users.py
    scope: {Owner: own, Manager: own, Admin: own, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    returns: [full_name, phone, language, tooltips_on, preferences, role, email, pending_email, owner_factor_needed, setup_complete, is_practitioner, photo, specialisations, meeting_link]
    changes: "\u2014"
  update_my_account:
    module: server_code/server_auth/users.py
    scope: {Owner: own, Manager: own, Admin: own, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: full_name, phone, language, tooltips_on
    returns: "\u2014"
  request_email_change:
    module: server_code/server_auth/users.py
    scope: {Owner: own, Manager: own, Admin: own, Staff: own, Customer: none, SignedOut: none}
    step_up: true
    changes: new_email
    returns: "\u2014"
  confirm_email_change:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: token
    returns: "\u2014"
  list_audit:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    returns: [at, user, action, object, object_name, changes]
    changes: 'filters: dates, user, action, object; before; 50 rows at a time'
  vault_status:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: Enrolled or not; locked until; open until
  vault_start_enrolment:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: "\u2014"
    returns: otpauth:// address
  vault_confirm_enrolment:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: code
    returns: "\u2014"
  vault_open:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: code
    returns: "\u2014"
  vault_close:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "\u2014"
  vault_list:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    returns: [name, saved_at, age]
    changes: "\u2014"
  vault_save:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: name, value
    returns: "\u2014"
  vault_delete:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: name
    returns: "\u2014"
  vault_request_code_reset:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: "\u2014"
    returns: "\u2014"
  vault_complete_code_reset:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: token
    returns: "\u2014"
  get_wizard:
    module: server_code/server_onboarding/wizard.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: Steps of the product with states, the current step, onboarding_status
  complete_step:
    module: server_code/server_onboarding/wizard.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: key, the step's values where shown in the wizard
    returns: New state
  skip_step:
    module: server_code/server_onboarding/wizard.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: key
    returns: "\u2014"
  request_domain_records:
    module: server_code/server_email/email.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: mode (forwarding / mailboxes); confirmation when mailboxes and MX points elsewhere
    returns: "\u2014"
  check_domain_records:
    module: server_code/server_email/email.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: Each record's state; SES state
  get_settings_tabs:
    module: server_code/server_settings/settings.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: The visible tabs of 1.2
  get_business_profile:
    module: server_code/server_settings/settings.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: The fields of rule 8
  update_business_profile:
    module: server_code/server_settings/settings.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Changed fields of rule 8
    returns: "\u2014"
  upload_logo:
    module: server_code/server_settings/settings.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: which (logo / business_logo), file
    returns: "\u2014"
  get_dashboard:
    module: server_code/server_dashboard/dashboard.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: period (today / week / month / custom), start, end
    returns: The cards of 1.2 the role may see
  get_activity_feed:
    module: server_code/server_dashboard/dashboard.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: cursor
    returns: 20 activity log entries the role may see
  get_alerts:
    module: server_code/server_dashboard/dashboard.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: The open alerts
  act_on_alert:
    module: server_code/server_dashboard/dashboard.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: alert, choice
    returns: The action's result
  dismiss_alert:
    module: server_code/server_dashboard/dashboard.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: alert
    returns: "\u2014"
  get_analytics:
    module: server_code/server_dashboard/dashboard.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: view, start, end
    returns: The view's rows
  export_view:
    module: server_code/server_dashboard/dashboard.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: view, start, end, format (pdf / csv)
    returns: A file
  schedule_report:
    module: server_code/server_dashboard/dashboard.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: view, frequency (daily / weekly / monthly)
    returns: "\u2014"
  cancel_report:
    module: server_code/server_dashboard/dashboard.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: schedule
    returns: "\u2014"
  get_offered_languages:
    module: server_code/server_shared/language.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    returns: [code, name]
    changes: "\u2014"
  set_app_language:
    module: server_code/server_shared/language.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: language
    returns: "\u2014"
  send_help_message:
    module: server_code/server_help/help.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: type (problem / feedback), subject, message, screenshot, stops_business
    returns: The reference, or waiting
  list_my_tickets:
    module: server_code/server_help/help.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: cursor
    returns: Tickets of 1.2 step 1
  get_ticket:
    module: server_code/server_help/help.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: reference
    returns: The ticket and its thread
  reply_to_ticket:
    module: server_code/server_help/help.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: reference, message, screenshot
    returns: Sent, or waiting
  list_history:
    module: server_code/server_storage/exit.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: kind, start, end, cursor
    returns: Rows from the bucket
  start_export:
    module: server_code/server_storage/exit.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: "\u2014"
    returns: The export's id
  get_export_link:
    module: server_code/server_storage/exit.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: export
    returns: A signed address valid 24 hours
  list_data_requests:
    module: server_code/server_privacy/requests.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: status
    returns: Requests with their deadlines
  record_data_request:
    module: server_code/server_privacy/requests.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: kind, subject_email, subject_name, received_at, received_via
    returns: The request
  find_subject:
    module: server_code/server_privacy/requests.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: request
    returns: The person's rows, per table
  run_access_export:
    module: server_code/server_privacy/requests.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: request
    returns: A signed link
  run_erasure:
    module: server_code/server_privacy/requests.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: request
    returns: "\u2014"
  set_restriction:
    module: server_code/server_privacy/requests.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: request, on
    returns: "\u2014"
  extend_data_request:
    module: server_code/server_privacy/requests.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: request, months (1 or 2), reason
    returns: The new deadline
  close_data_request:
    module: server_code/server_privacy/requests.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: request, status, outcome
    returns: "\u2014"
  get_palette:
    module: server_code/server_shared/theme.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    returns: [palette]
    changes: "\u2014"
  set_palette:
    module: server_code/server_shared/theme.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: palette
    returns: "\u2014"
  get_plan_summary:
    module: server_code/server_management/plan.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: The plan_summary row, or nothing when there is none
  change_plan:
    module: server_code/server_management/plan.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: plan, move_at (Enterprise only)
    returns: "\u2014"
  get_portal_link:
    module: server_code/server_management/plan.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: A Paddle customer portal link
  list_contacts:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Search, status, page
    returns: Contacts
  get_contact:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: contact_id
    returns: The contact with its totals
  save_contact:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Fields
    returns: The contact
  set_do_not_contact:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: contact_id, on
    returns: "\u2014"
  get_timeline:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: contact_id, before
    returns: Events and messages
  add_note:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: contact_id, body
    returns: "\u2014"
  merge_contacts:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: keep_id, remove_id
    returns: Task id
  delete_contact:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: contact_id
    returns: "\u2014"
  import_contacts:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: File, mapping
    returns: Task id
  export_contacts:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: Contact ids
    returns: Download link
  list_leads:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: Stage, assignee
    returns: Leads
  move_lead_stage:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: lead_id and the value
    returns: "\u2014"
  assign_lead:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: lead_id and the value
    returns: "\u2014"
  set_next_action:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: lead_id and the value
    returns: "\u2014"
  archive_lead:
    module: server_code/server_contacts/contacts.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    changes: lead_id and the value
    returns: "\u2014"
  get_email_settings:
    module: server_code/server_email/email.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: Settings and record checks
  set_email_mode:
    module: server_code/server_email/email.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Mode
    returns: Settings and record checks
  get_templates:
    module: server_code/server_email/email.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Language
    returns: Each type with the subject and message in use, and whether edited
  save_template:
    module: server_code/server_email/email.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Type, language, subject, message
    returns: The template
  reset_template:
    module: server_code/server_email/email.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Type, language, subject, message
    returns: The template
  submit_enquiry:
    module: server_code/server_capture/capture.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: As 1.2
    returns: Thank-you text
  get_website_code:
    module: server_code/server_capture/capture.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: The line of code
  list_assists:
    module: server_code/server_ai/assist.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Page
    returns: The page's assists
  run_assist:
    module: server_code/server_ai/assist.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Key, inputs, context ids
    returns: Text
  get_ai_settings:
    module: server_code/server_ai/assist.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Preset, ceiling
    returns: Settings, test result
  save_ai_settings:
    module: server_code/server_ai/assist.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Preset, ceiling
    returns: Settings, test result
  test_ai_key:
    module: server_code/server_ai/assist.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Preset, ceiling
    returns: Settings, test result
  get_ai_usage:
    module: server_code/server_ai/assist.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Month
    returns: Calls and spend
  list_policies:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: Policies and status
  create_policy:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: policy_key, name
    returns: Row
  get_policy_editor:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: policy_id
    returns: Clauses, suggestions
  add_suggested_clause:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Clause fields
    returns: Clause
  save_clause:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Clause fields
    returns: Clause
  set_clause_active:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Clause fields
    returns: Clause
  reorder_clauses:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Clause fields
    returns: Clause
  delete_clause:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Clause fields
    returns: Clause
  publish_policy:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: policy_id
    returns: Version
  unpublish_policy:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: policy_id
    returns: Version
  delete_policy:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: policy_id
    returns: "\u2014"
  acknowledge_legal:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "\u2014"
  get_published_policies:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    returns: [kind, title, slug]
    changes: "\u2014"
  get_policy_page:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: Slug
    returns: Policy HTML
  acceptance_box:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: "\u2014"
    returns: Box text and links, or none
~~~~
