---
title: "mb-1-fda-schema-scope"
updated: "2026-12-10"
doc-id: "mb-b89ca475"
---
# Mybizz Front Desk Assistant — Schema Scope

The schema of every Mybizz application is held once, in [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) in `project-library-global`. This document records which of its tables and columns Mybizz Front Desk Assistant applies.

**Tables applied:** 21

A table marked with explicit columns is shared with another application; only the columns listed are applied. Every other table is applied with all of its columns.

| Group | Table | Columns applied |
|---|---|---|
| Core and configuration | `users` | `email`, `enabled`, `full_name`, `role`, `language`, `tooltips_on`, `created_at`, `updated_at` |
| Core and configuration | `business_profile` | `business_name`, `description`, `audience`, `website`, `timezone`, `tone`, `signature`, `prohibited_claims`, `lead_rules`, `privacy_notice_url`, `email_domain`, `email_from_address`, `created_at`, `updated_at`, `metadata` |
| Core and configuration | `config` | `approval_mode`, `followup_delay_hours`, `followup_max_attempts`, `ai_preset`, `ai_monthly_ceiling`, `ai_month_spend`, `ai_fallback_active`, `natural_voice_on`, `natural_voice_name`, `palette`, `allowed_origins`, `whatsapp_available`, `setup_complete`, `setup_step`, `created_at`, `updated_at` |
| Core and configuration | `vault` | All columns |
| Core and configuration | `channel_status` | All columns |
| Knowledge | `services` | `name`, `description`, `duration_minutes`, `from_price`, `delivery_expectation`, `ideal_client`, `qualifying_questions`, `team_members`, `active`, `created_at`, `updated_at`, `metadata` |
| Knowledge | `faqs` | All columns |
| Knowledge | `saved_replies` | All columns |
| Customers | `contacts` | `full_name`, `email`, `phone`, `company`, `source`, `language`, `tags`, `consent`, `do_not_contact`, `do_not_contact_at`, `email_undeliverable`, `created_at`, `updated_at`, `metadata` |
| Customers | `leads` | `contact`, `stage`, `service`, `urgency`, `summary`, `assigned_to`, `next_action`, `next_action_at`, `followup_count`, `created_at`, `updated_at`, `metadata` |
| Customers | `notes` | All columns |
| Conversations | `messages` | All columns |
| Conversations | `pending_bursts` | All columns |
| Conversations | `webchat_sessions` | All columns |
| Conversations | `action_queue` | All columns |
| Bookings | `team_calendars` | All columns |
| Bookings | `appointments` | All columns |
| Records and summaries | `activity_log` | `actor`, `actor_user`, `action`, `object_type`, `object_id`, `summary`, `created_at` |
| Records and summaries | `webhook_log` | `channel`, `external_id`, `signature_valid`, `payload`, `created_at` |
| Records and summaries | `ai_usage` | All columns |
| Records and summaries | `daily_summary` | `day`, `enquiries_by_channel`, `answered_within`, `meetings_booked`, `meetings_attended`, `followups_sent`, `stage_moves`, `approvals_unedited`, `ai_outcomes`, `activity_by_user`, `created_at` |
