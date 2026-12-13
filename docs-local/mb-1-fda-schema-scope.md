---
title: "mb-1-fda-schema-scope"
updated: "2026-12-13"
doc-id: "mb-b89ca475"
---
# Mybizz-FDA — Schema Scope

The schema of every Mybizz application is held once, in [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) in `project-library-global`. This document records which of its tables and columns Mybizz-FDA applies. The selection follows the features Mybizz-FDA takes from the suite feature register (`project-library-global/project-suite-scope/mybizz-feature-register.md`).

**Tables applied:** 36

A table with listed columns applies only those columns; every other table is applied with all of its columns. Mybizz-FDA takes no payments, so it applies no finance, selling or shipping table; its bookings carry `payment_option` `none`.

| Group | Table | Columns applied |
|---|---|---|
| Core and Configuration | `activity_log` | All columns |
| Core and Configuration | `business_profile` | `business_name`, `description`, `website_url`, `country`, `timezone`, `palette`, `onboarding_status`, `onboarding_completed`, `onboarding_completed_at`, `legal_ack_accepted`, `legal_ack_accepted_at`, `audience`, `tone`, `signature`, `prohibited_claims`, `lead_rules`, `email_domain`, `email_from_address`, `created_at`, `updated_at`, `metadata` |
| Core and Configuration | `config` | `approval_mode`, `followup_delay_hours`, `followup_max_attempts`, `ai_preset`, `ai_monthly_ceiling`, `ai_month_spend`, `ai_fallback_active`, `natural_voice_on`, `natural_voice_name`, `allowed_origins`, `whatsapp_available`, `created_at`, `updated_at`, `booking_sequence`, `r2_bucket`, `mgmt_endpoint`, `ses`, `legal_versions` |
| Core and Configuration | `files` | All columns |
| Core and Configuration | `rate_limits` | All columns |
| Core and Configuration | `users` | `email`, `enabled`, `password_hash`, `n_password_failures`, `confirmed_email`, `email_confirmation_key`, `signed_up`, `last_login`, `remembered_logins`, `mfa`, `full_name`, `role`, `account_status`, `is_practitioner`, `language`, `tooltips_on`, `created_at`, `updated_at`, `metadata` |
| Core and Configuration | `vault` | All columns |
| Core and Configuration | `ai_usage` | All columns |
| Services and Bookings | `services` | `service_id`, `name`, `slug`, `description`, `duration_minutes`, `practitioners`, `meeting_types`, `buffer_minutes`, `is_active`, `from_price`, `delivery_expectation`, `ideal_client`, `qualifying_questions`, `created_at`, `updated_at`, `metadata` |
| Services and Bookings | `availability_rules` | All columns |
| Services and Bookings | `availability_exceptions` | All columns |
| Services and Bookings | `bookings` | `booking_id`, `booking_number`, `contact_id`, `service_id`, `practitioner_id`, `lead_id`, `recurring_series_id`, `booking_type`, `meeting_type`, `call_link`, `status`, `start_datetime`, `end_datetime`, `payment_option`, `payment_status`, `special_requests`, `metadata`, `source`, `reminder_24h_sent_at`, `reminder_1h_sent_at`, `cancelled_at`, `google_event_id`, `created_at`, `updated_at` |
| Services and Bookings | `recurring_series` | All columns |
| Services and Bookings | `calendar_connections` | All columns |
| CRM and Marketing | `contacts` | `contact_id`, `first_name`, `last_name`, `email`, `phone`, `source`, `tags`, `company`, `language`, `consent`, `do_not_contact`, `do_not_contact_at`, `email_undeliverable`, `created_at`, `updated_at`, `metadata` |
| CRM and Marketing | `leads` | All columns |
| Email and Webhooks | `email_log` | All columns |
| Email and Webhooks | `webhook_log` | All columns |
| Email and Webhooks | `email_messages` | All columns |
| Email and Webhooks | `email_suppressions` | All columns |
| Content and Policy | `privacy_policy` | All columns |
| Content and Policy | `t_and_c` | All columns |
| Content and Policy | `consents` | All columns |
| Summary and Health | `daily_summary` | `date`, `enquiries_by_channel`, `answered_within`, `meetings_booked`, `meetings_attended`, `followups_sent`, `stage_moves`, `approvals_unedited`, `ai_outcomes`, `activity_by_user`, `created_at`, `updated_at` |
| Summary and Health | `health_log` | All columns |
| Summary and Health | `error_log` | All columns |
| Summary and Health | `plan_summary` | All columns |
| Notifications | `notifications` | All columns |
| Conversations and Knowledge (Mybizz-FDA) | `channel_status` | All columns |
| Conversations and Knowledge (Mybizz-FDA) | `faqs` | All columns |
| Conversations and Knowledge (Mybizz-FDA) | `saved_replies` | All columns |
| Conversations and Knowledge (Mybizz-FDA) | `notes` | All columns |
| Conversations and Knowledge (Mybizz-FDA) | `messages` | All columns |
| Conversations and Knowledge (Mybizz-FDA) | `pending_bursts` | All columns |
| Conversations and Knowledge (Mybizz-FDA) | `webchat_sessions` | All columns |
| Conversations and Knowledge (Mybizz-FDA) | `action_queue` | All columns |

---

*End of `mb-1-fda-schema-scope`*
