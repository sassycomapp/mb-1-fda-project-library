---
title: "mb-1-fda-c17-app1-schema-diff"
updated: "2026-12-27"
doc-id: "mb-3ee24c51"
type: record
aliases: ["mb-3ee24c51"]
---

# Schema difference list, run app1

Compares `docs-local/application-schema.md` (55 tables) with `db_schema` of `mb-1-fda-app1/anvil.yaml` (2 tables).

| Kind | Count |
|---|---|
| New tables | 53 |
| New columns on existing tables | 36 |
| Renames | 0 |
| Removals | 0 |
| Type changes | 0 |

## Removals

None.

## Type changes

None.

## Renames

None.

## Additions to existing tables

### `files`

- `kind` (string)
- `alt_text` (string)
- `decorative` (bool)
- `thumbnail` (media)
- `width` (number)
- `height` (number)
- `bytes` (number)
- `removed_at` (datetime)
- `uploaded_by` (link → users)
- `created_at` (datetime)
- `updated_at` (datetime)
- `metadata` (simpleObject)

### `users`

- `pending_email` (string)
- `email_change_token_hash` (string)
- `email_change_expires_at` (datetime)
- `email_confirmation_key` (string)
- `signed_up` (datetime)
- `full_name` (string)
- `phone` (string)
- `account_status` (string)
- `sessions_valid_after` (datetime)
- `permissions` (simpleObject)
- `contact_id` (link → contacts)
- `is_practitioner` (bool)
- `photo` (media)
- `specialisations` (string)
- `meeting_link` (string)
- `is_demo_visitor` (bool)
- `language` (string)
- `voice_answers` (string)
- `briefing_on` (bool)
- `last_briefing_at` (datetime)
- `tooltips_on` (bool)
- `created_at` (datetime)
- `updated_at` (datetime)
- `metadata` (simpleObject)

## New tables

| Table | Part | Columns |
|---|---|---|
| `activity_log` | common | `actor`, `user_id`, `actor_role`, `action_type`, `object_type`, `object_id`, `changes`, `description`, `metadata`, `created_at`, `ip_address` |
| `vault` | common | `name`, `value`, `feature`, `entered_by`, `created_at`, `updated_at`, `updated_by`, `age_warned_at` |
| `vault_codes` | common | `user`, `secret`, `enrolled_at`, `last_step`, `reset_token_hash`, `reset_expires_at`, `created_at`, `updated_at` |
| `onboarding_steps` | common | `key`, `state`, `completed_at`, `completed_by`, `created_at`, `updated_at` |
| `business_profile` | common | `business_name`, `description`, `tagline`, `logo`, `business_logo`, `contact_email`, `phone`, `website_url`, `address_line_1`, `address_line_2`, `city`, `country`, `postal_code`, `timezone`, `system_currency`, `app_language`, `trade`, `entity_type`, `social_facebook`, `social_instagram`, `social_x`, `social_linkedin`, `accreditations`, `google_maps_embed_url`, `services_video_url`, `palette`, `palette_updated_at`, `homepage_template`, `blog_list_view`, `enable_comments`, `tax_country`, `home_tax_registered`, `rate_source`, `rate_timing`, `storefront_currency_mode`, `storefront_currency`, `storefront_rounding`, `storefront_margin_percent`, `tax_label`, `tax_registration_number`, `default_payment_terms_days`, `onboarding_status`, `onboarding_completed_at`, `referral_banner_in_emails`, `referral_badge_on`, `referral_popup_on`, `legal_ack_accepted`, `legal_ack_accepted_at`, `one_to_one_pledge_at`, `one_to_one_pledge_by`, `data_governance_ack_accepted`, `data_governance_ack_accepted_at`, `audience`, `tone`, `signature`, `prohibited_claims`, `lead_rules`, `created_at`, `updated_at`, `metadata` |
| `config` | common | `key`, `value`, `category`, `created_at`, `updated_at`, `updated_by` |
| `daily_summary` | common | `date`, `total_revenue`, `booking_count`, `meetings_attended`, `meetings_no_show`, `new_contacts`, `stage_moves`, `enquiries_by_channel`, `answered_within`, `followups_sent`, `website_views`, `approvals_total`, `approvals_unedited`, `ai_outcomes`, `errors`, `activity_by_user`, `created_at`, `updated_at` |
| `dashboard_alerts` | common | `key`, `status`, `records`, `count`, `dismissed_by`, `dismissed_at`, `created_at`, `updated_at` |
| `report_schedules` | common | `user`, `view`, `frequency`, `last_sent_at`, `active`, `created_at`, `updated_at` |
| `help_outbox` | common | `user`, `ticket_reference`, `type`, `subject`, `message`, `screenshot`, `details`, `request_id`, `stops_business`, `attempts`, `last_attempt_at`, `created_at`, `updated_at` |
| `storage_runs` | common | `run_date`, `kind`, `table_name`, `status`, `rows`, `bytes`, `r2_key`, `error_message`, `started_at`, `finished_at`, `created_at`, `updated_at` |
| `data_exports` | common | `requested_by`, `kind`, `status`, `r2_key`, `ready_at`, `link_expires_at`, `created_at`, `updated_at` |
| `rate_limits` | common | `identifier`, `count`, `reset_time`, `last_request`, `created_at`, `updated_at` |
| `data_requests` | common | `kind`, `subject_email`, `subject_email_hash`, `subject_name`, `subject_rows`, `received_at`, `received_via`, `due_at`, `extension_reason`, `status`, `outcome`, `export_r2_key`, `restricted`, `completed_by`, `completed_at`, `created_at`, `updated_at` |
| `mgmt_outbox` | common | `kind`, `data`, `occurred_at`, `attempts`, `last_attempt_at`, `created_at`, `updated_at` |
| `plan_summary` | common | `plan`, `enterprise`, `renews_on`, `currency`, `lines`, `total`, `pending`, `reserve`, `referral_link`, `requested_change`, `created_at`, `updated_at` |
| `contacts` | common | `contact_id`, `first_name`, `last_name`, `email`, `phone`, `address`, `status`, `lifecycle_stage`, `source`, `tags`, `total_spent`, `total_transactions`, `average_order_value`, `last_contact_date`, `email_opt_out`, `internal_notes`, `pay_on_invoice_allowed`, `payment_terms_days`, `preferences`, `company`, `referred_by_id`, `language`, `consent`, `do_not_contact`, `do_not_contact_at`, `created_at`, `updated_at`, `metadata` |
| `contact_counter` | common | `value`, `created_at`, `updated_at` |
| `contact_events` | common | `event_id`, `contact_id`, `event_type`, `event_date`, `event_data`, `related_id`, `user_visible`, `actor`, `author_id`, `created_at` |
| `leads` | common | `lead_id`, `email`, `name`, `phone`, `source`, `source_detail`, `converted_to_contact_id`, `status`, `captured_at`, `stage`, `service_key`, `urgency`, `summary`, `assigned_to_id`, `next_action`, `next_action_at`, `followup_due_at`, `followup_count`, `value`, `expected_close_date`, `lost_reason`, `closed_at`, `created_at`, `updated_at`, `metadata` |
| `email_config` | common | `mode`, `domain`, `inbound_address`, `default_from`, `reply_to`, `dns_verified`, `dkim_verified`, `mail_from_verified`, `mx_verified`, `last_checked_at`, `verified_at`, `created_at`, `updated_at` |
| `email_log` | common | `recipient`, `contact_id`, `kind`, `related_id`, `subject`, `ses_message_id`, `sent_at`, `status`, `reason`, `error_message`, `created_at`, `updated_at` |
| `email_messages` | common | `folder`, `direction`, `from_address`, `from_name`, `to_addresses`, `cc_addresses`, `subject`, `body_text`, `body_html`, `attachments`, `message_id`, `in_reply_to`, `references`, `thread_id`, `contact_id`, `is_read`, `is_starred`, `spam_verdict`, `virus_verdict`, `dmarc_verdict`, `r2_key`, `received_at`, `sent_at`, `deleted_at`, `created_at`, `updated_at`, `metadata` |
| `email_suppressions` | common | `email`, `email_hash`, `reason`, `created_at`, `updated_at` |
| `capture_metrics` | common | `date`, `views`, `submissions`, `spam_blocked`, `created_at`, `updated_at` |
| `ai_usage` | common | `purpose`, `provider`, `model`, `input_tokens`, `output_tokens`, `cost`, `outcome`, `created_at` |
| `policies` | common | `policy_key`, `name`, `slug`, `version`, `published_html`, `published_at`, `values_hash`, `is_published`, `created_at`, `updated_at`, `metadata` |
| `policy_clauses` | common | `policy_id`, `category`, `title`, `text`, `sort_order`, `is_active`, `feature_key`, `library_key`, `created_at`, `updated_at`, `metadata` |
| `clause_library` | common | `library_key`, `policy_key`, `category`, `title`, `text`, `feature_key`, `sort_order`, `created_at`, `updated_at` |
| `consents` | common | `consent_id`, `policy_key`, `choice`, `policy_version`, `contact_id`, `created_at` |
| `services` | trade | `service_id`, `name`, `slug`, `description`, `category`, `pricing_model`, `price`, `duration_minutes`, `hourly_rate`, `practitioners`, `meeting_types`, `travel_buffer_minutes`, `buffer_minutes`, `is_group`, `payment_option`, `deposit_amount`, `tax_code`, `free_cancel_hours`, `leisure_dated`, `refund_percentage`, `no_show_forfeit_deposit`, `payment_terms_days`, `intake_schema_id`, `min_notice_hours`, `max_days_ahead`, `images`, `video_url`, `is_active`, `from_price`, `delivery_expectation`, `ideal_client`, `qualifying_questions`, `created_at`, `updated_at`, `metadata` |
| `availability_rules` | trade | `practitioner_id`, `day_of_week`, `start_time`, `end_time`, `is_active`, `created_at`, `updated_at` |
| `availability_exceptions` | trade | `practitioner_id`, `exception_date`, `start_time`, `end_time`, `is_available`, `reason`, `created_at`, `updated_at` |
| `booking_metadata_schemas` | trade | `schema_name`, `booking_type`, `field_definitions`, `is_active`, `created_at`, `updated_at` |
| `bookings` | trade | `booking_id`, `booking_number`, `tax_country_mismatch`, `contact_id`, `service_id`, `practitioner_id`, `places`, `recurring_series_id`, `lead_id`, `booking_type`, `meeting_type`, `customer_address`, `call_link`, `status`, `start_datetime`, `end_datetime`, `travel_before_minutes`, `travel_after_minutes`, `currency`, `total_price`, `payment_option`, `deposit_amount`, `payment_status`, `hold_expires_at`, `special_requests`, `metadata`, `source`, `source_detail`, `manage_token`, `needs_attention`, `reminder_24h_sent_at`, `reminder_1h_sent_at`, `cancelled_at`, `google_event_id`, `created_at`, `updated_at` |
| `service_performance` | trade | `service_id`, `date`, `revenue`, `booking_count`, `completed_count`, `created_at`, `updated_at` |
| `practitioner_performance` | trade | `practitioner_id`, `date`, `revenue`, `booking_count`, `created_at`, `updated_at` |
| `calendar_connections` | trade | `user_id`, `google_calendar_id`, `connected`, `sync_token`, `watch_channel_id`, `watch_expires_at`, `last_synced_at`, `created_at`, `updated_at` |
| `recurring_series` | trade | `contact_id`, `service_id`, `practitioner_id`, `pattern`, `start_date`, `end_date`, `status`, `created_at`, `updated_at`, `metadata` |
| `faqs` | common | `question`, `answer`, `category`, `status`, `replaces_id`, `source`, `source_message_id`, `created_by`, `approved_by_id`, `approved_at`, `sort_order`, `created_at`, `updated_at` |
| `saved_replies` | common | `title`, `body`, `channels`, `category`, `status`, `replaces_id`, `use_count`, `created_by`, `approved_by_id`, `approved_at`, `created_at`, `updated_at` |
| `webchat_sessions` | common | `session_key_hash`, `contact_id`, `lead_id`, `origin`, `language`, `voice_used`, `team_replied_at`, `last_activity_at`, `created_at`, `updated_at` |
| `whatsapp_templates` | common | `template_key`, `language`, `meta_template_id`, `category`, `status`, `status_reason`, `submitted_at`, `created_at`, `updated_at` |
| `channel_status` | common | `channel`, `status`, `detail`, `last_checked_at`, `created_at`, `updated_at` |
| `messages` | common | `contact_id`, `lead_id`, `channel`, `direction`, `subject`, `body`, `language`, `external_id`, `thread_ref`, `email_message_id`, `status`, `classification`, `urgency`, `summary`, `needs_review`, `review_reasons`, `burst_head_id`, `ai_generated`, `replaces_id`, `actor`, `actor_user_id`, `approved_by_id`, `approved_at`, `claimed_at`, `rejection_reason`, `created_at`, `updated_at`, `metadata` |
| `pending_bursts` | common | `channel`, `sender`, `message_ids`, `last_arrival_at`, `created_at`, `updated_at` |
| `action_queue` | common | `item_type`, `dedupe_key`, `detail`, `priority`, `title`, `contact_id`, `lead_id`, `message_id`, `assigned_to_id`, `status`, `snoozed_until`, `closed_by_id`, `close_note`, `escalated_at`, `closed_at`, `created_at`, `updated_at` |
| `email_templates` | common | `template_id`, `name`, `subject`, `body_html`, `body_text`, `template_type`, `language`, `is_active`, `created_at`, `updated_at` |
| `webhook_log` | common | `gateway`, `event_id`, `event_type`, `payload_r2_key`, `signature_verified`, `status`, `error_message`, `received_at`, `processed_at`, `created_at`, `updated_at` |
| `health_log` | common | `timestamp`, `status`, `metrics`, `created_at` |
| `error_log` | common | `timestamp`, `function_name`, `error_type`, `error_message`, `severity`, `user_id`, `resolved`, `resolved_at`, `created_at`, `updated_at` |
| `notifications` | common | `user_id`, `source`, `type`, `priority`, `title`, `body`, `data`, `is_read`, `created_at`, `expires_at`, `idempotency_key`, `updated_at` |
| `delivery_logs` | common | `notification_id`, `channel`, `status`, `attempts`, `error`, `created_at`, `updated_at` |
