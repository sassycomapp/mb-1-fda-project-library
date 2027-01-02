---
title: "mb-1-fda-c26-app1-application-schema-2-extract"
doc-id: "mb-e65efa12"
updated: "2027-01-02"
type: record
aliases: ["mb-e65efa12"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: application-schema.md whole, line 634 to the end (part 2 of 2)

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\application-schema.md` > Mybizz-FDA — Application Schema

Lines 634 to 1215. The application schema

~~~~
## `policies`

**Part:** common

**Feature:** f-026

| Column | Type | Notes |
|---|---|---|
| `policy_key` | string | `privacy` / `terms` / `cookies` / a product's own key (`returns`, `delivery`) / `custom`; unique except `custom` |
| `name` | string | Shown as the page title |
| `slug` | string | Unique; the page address `/legal/{slug}` |
| `version` | number | `0` until first published; raised by one at each publish |
| `published_html` | string | The text of the published version, shown on the public page |
| `published_at` | datetime |  |
| `values_hash` | string | SHA-256 of the placeholder values at the last publish (specification 1.2 step 5) |
| `is_published` | bool | The page and its links show |
| `created_at` | datetime |  |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `policy_clauses`

**Part:** common

**Feature:** f-026

| Column | Type | Notes |
|---|---|---|
| `policy_id` | link → policies |  |
| `category` | string |  |
| `title` | string |  |
| `text` | string | Plain text |
| `sort_order` | number |  |
| `is_active` | bool | Included at the next publish |
| `feature_key` | string | `maps` / `video` / `payments` / `webchat` for a cookie clause about that feature; empty otherwise |
| `library_key` | string | The suggestion it was copied from; empty for the client's own clause |
| `created_at` | datetime |  |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `clause_library`

**Part:** common

**Feature:** f-026

| Column | Type | Notes |
|---|---|---|
| `library_key` | string | Unique |
| `policy_key` | string | The policy the suggestion belongs to |
| `category` | string |  |
| `title` | simpleObject | One text per language: `en`, `fr`, `de`, `es`, `it` |
| `text` | simpleObject | One text per language, with placeholders such as `{business_name}` |
| `feature_key` | string | As in `policy_clauses` |
| `sort_order` | number |  |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `consents`

**Part:** common

**Feature:** f-026

| Column | Type | Notes |
|---|---|---|
| `consent_id` | string | A random record number; for a cookie record, the same as in the visitor's `mb_consent` cookie |
| `policy_key` | string | The policy concerned: `cookies` / `privacy` / `terms` / `renewal_terms`, `early_start`, `early_access` (f-037; `policy_version` 0) / another key |
| `choice` | string | `accepted` / `refused` / `item:{service}` / `shown` |
| `policy_version` | number | The version shown; `0` for a cookie choice while no Cookie Policy is published |
| `contact_id` | link → contacts | The contact who accepted or was shown the notice; empty for a cookie record |
| `created_at` | datetime | UTC |

## `services`

**Part:** trade

**Feature:** f-031

| Column | Type | Notes |
|---|---|---|
| `service_id` | string | Unique id |
| `name` | string |  |
| `slug` | string | Unique; public address `/services/{slug}` |
| `description` | string |  |
| `category` | string |  |
| `pricing_model` | string | `duration` (time slots) / `unit` (delivered work, ordered, no slot) |
| `price` | number | In the system currency, excluding tax |
| `duration_minutes` | number | For `duration` services |
| `hourly_rate` | number | Default rate for time entries, in the system currency |
| `practitioners` | links → users | Practitioners who deliver the service |
| `meeting_types` | simpleObject | List of `at_business` / `at_customer` / `video` / `phone` |
| `travel_buffer_minutes` | number | Before and after a booking at the customer's location |
| `buffer_minutes` | number | Kept free after every booking of the service |
| `is_group` | bool | Booked by places in a group session |
| `payment_option` | string | `full` / `deposit` / `on_the_day` / `invoice` |
| `deposit_amount` | number | For `deposit`, in the system currency |
| `tax_code` | string | Stripe tax code |
| `free_cancel_hours` | number | Hours before start for free cancellation |
| `leisure_dated` | bool | A leisure service on a set date, with no statutory cancellation right (f-037 specification 1.4 step 1) |
| `refund_percentage` | number | Refunded after that point |
| `no_show_forfeit_deposit` | bool | Default True |
| `payment_terms_days` | number | For `invoice`; empty = `business_profile.default_payment_terms_days` |
| `intake_schema_id` | link → booking_metadata_schemas | Intake form; empty = none |
| `min_notice_hours` | number | Default 2 |
| `max_days_ahead` | number | Default 90 |
| `images` | links → files | Images of the media library (f-029) |
| `video_url` | string | Empty hides the video (f-029) |
| `is_active` | bool | Only active services are public |
| `from_price` | string | Price text as the client approves it, e.g. "from £300" |
| `delivery_expectation` | string |  |
| `ideal_client` | string |  |
| `qualifying_questions` | simpleObject | List of strings |
| `created_at` | datetime |  |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `availability_rules`

**Part:** trade

**Feature:** f-031

| Column | Type | Notes |
|---|---|---|
| `practitioner_id` | link → users | Empty = the business |
| `day_of_week` | number | `0` Monday to `6` Sunday |
| `start_time` | string | `HH:MM`, business time zone |
| `end_time` | string | `HH:MM` |
| `is_active` | bool |  |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `availability_exceptions`

**Part:** trade

**Feature:** f-031

| Column | Type | Notes |
|---|---|---|
| `practitioner_id` | link → users | Empty = the business |
| `exception_date` | date |  |
| `start_time` | string | `HH:MM`; empty = the whole day |
| `end_time` | string | `HH:MM` |
| `is_available` | bool | False = blocked |
| `reason` | string | Shown on the calendar as the block's title |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `booking_metadata_schemas`

**Part:** trade

**Feature:** f-031

| Column | Type | Notes |
|---|---|---|
| `schema_name` | string |  |
| `booking_type` | string | `appointment` / `order` |
| `field_definitions` | simpleObject | Fields, types, labels, required flags |
| `is_active` | bool |  |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `bookings`

**Part:** trade

**Feature:** f-031

| Column | Type | Notes |
|---|---|---|
| `booking_id` | string | Unique id |
| `booking_number` | string | `BK-{year}-{sequence}` |
| `tax_country_mismatch` | bool | Billing or shipping country differs from the confirmed one after payment (f-033) |
| `contact_id` | link → contacts |  |
| `service_id` | link → services |  |
| `practitioner_id` | link → users |  |
| `places` | number | Places booked in a group session; `1` otherwise |
| `recurring_series_id` | link → recurring_series | When part of a recurring booking |
| `lead_id` | link → leads | Mybizz-FDA: the lead the meeting was booked for |
| `booking_type` | string | `appointment` / `group` |
| `meeting_type` | string | `at_business` / `at_customer` / `video` / `phone` |
| `customer_address` | simpleObject | For `at_customer` |
| `call_link` | string | For `video` |
| `status` | string | `pending` / `confirmed` / `completed` / `no_show` / `cancelled` |
| `start_datetime` | datetime |  |
| `end_datetime` | datetime |  |
| `travel_before_minutes` | number | For `at_customer` |
| `travel_after_minutes` | number | For `at_customer` |
| `currency` | string | The display currency the customer pays in |
| `total_price` | number | In `currency` |
| `payment_option` | string | `none` (no charge: Mybizz-FDA meetings and free consultations) / `full` / `deposit` / `on_the_day` / `invoice` / `package` / `membership` (Mybizz-Subs booking allowance) |
| `deposit_amount` | number | For `deposit`, in `currency` |
| `payment_status` | string | `none` / `unpaid` / `deposit_paid` / `paid` / `pay_on_day` / `invoiced` / `package` / `membership` / `refunded` / `disputed` (a lost dispute, f-036) |
| `hold_expires_at` | datetime | For `pending`: 31 minutes after creation |
| `special_requests` | string |  |
| `metadata` | simpleObject | Intake form answers |
| `source` | string | Where the customer came from (blog, landing page, social, direct) |
| `source_detail` | simpleObject | `utm_source`, `utm_medium`, `utm_campaign` and referrer (f-020 rule 2) |
| `manage_token` | string | The manage link's random token (specification 1.6) |
| `needs_attention` | bool | Set when the Google event was moved or deleted (specification 1.8 step 4) |
| `reminder_24h_sent_at` | datetime | Set when sent, so it is sent once |
| `reminder_1h_sent_at` | datetime | Set when sent |
| `cancelled_at` | datetime |  |
| `google_event_id` | string | The event written to the practitioner's "Mybizz bookings" Google calendar, when connected |
| `created_at` | datetime |  |
| `updated_at` | datetime |  |

## `service_performance`

**Part:** trade

**Feature:** f-031

| Column | Type | Notes |
|---|---|---|
| `service_id` | link → services |  |
| `date` | date | By the business's time zone |
| `revenue` | number | In cents of the system currency; empty where the product takes no payments |
| `booking_count` | number |  |
| `completed_count` | number | For the completion rate |
| `created_at` | datetime |  |
| `updated_at` | datetime | When the row was last changed |

## `practitioner_performance`

**Part:** trade

**Feature:** f-031

| Column | Type | Notes |
|---|---|---|
| `practitioner_id` | link → users |  |
| `date` | date | By the business's time zone |
| `revenue` | number | In cents of the system currency; empty where the product takes no payments |
| `booking_count` | number |  |
| `created_at` | datetime |  |
| `updated_at` | datetime | When the row was last changed |

## `calendar_connections`

**Part:** trade

**Feature:** f-031

| Column | Type | Notes |
|---|---|---|
| `user_id` | link → users |  |
| `google_calendar_id` | string | The "Mybizz bookings" calendar Mybizz made |
| `connected` | bool |  |
| `sync_token` | string | Google's incremental sync token |
| `watch_channel_id` | string | Google push-notification channel |
| `watch_expires_at` | datetime | Renewed before expiry by a scheduled task |
| `last_synced_at` | datetime |  |
| `created_at` | datetime |  |
| `updated_at` | datetime |  |

## `recurring_series`

**Part:** trade

**Feature:** f-031

| Column | Type | Notes |
|---|---|---|
| `contact_id` | link → contacts |  |
| `service_id` | link → services |  |
| `practitioner_id` | link → users |  |
| `pattern` | string | `weekly` / `fortnightly` / `monthly` |
| `start_date` | date |  |
| `end_date` | date | The last date of the series, at most 12 months ahead |
| `status` | string | `active` / `ended` / `cancelled` |
| `created_at` | datetime |  |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `faqs`

**Part:** common

**Feature:** f-043

| Column | Type | Notes |
|---|---|---|
| `question` | string |  |
| `answer` | string | At most 2,000 characters |
| `category` | string |  |
| `status` | string | `draft` / `approved` / `archived` |
| `replaces_id` | link → faqs | A draft edit of an approved FAQ |
| `source` | string | `team` / `ai_assist` / `enquiry` |
| `source_message_id` | link → messages | For `enquiry` (f-048) |
| `created_by` | link → users |  |
| `approved_by_id` | link → users |  |
| `approved_at` | datetime |  |
| `sort_order` | number |  |
| `created_at` | datetime |  |
| `updated_at` | datetime |  |

## `saved_replies`

**Part:** common

**Feature:** f-043

| Column | Type | Notes |
|---|---|---|
| `title` | string |  |
| `body` | string | At most 2,000 characters; placeholders in braces |
| `channels` | simpleObject | List of `email` / `webchat` / `whatsapp` / `sms`; empty for all |
| `category` | string |  |
| `status` | string | `draft` / `approved` / `archived` |
| `replaces_id` | link → saved_replies | A draft edit of an approved reply |
| `use_count` | number |  |
| `created_by` | link → users |  |
| `approved_by_id` | link → users |  |
| `approved_at` | datetime |  |
| `created_at` | datetime |  |
| `updated_at` | datetime |  |

## `webchat_sessions`

**Part:** common

**Feature:** f-044

| Column | Type | Notes |
|---|---|---|
| `session_key_hash` | string | SHA-256 of the key held in the visitor's browser |
| `contact_id` | link → contacts | Once the visitor leaves contact details |
| `lead_id` | link → leads |  |
| `origin` | string | The website domain the chat ran on |
| `language` | string | The window language |
| `voice_used` | bool | Set by f-045 |
| `team_replied_at` | datetime | First reply by a team member |
| `last_activity_at` | datetime |  |
| `created_at` | datetime |  |
| `updated_at` | datetime |  |

## `whatsapp_templates`

**Part:** common

**Feature:** f-046

| Column | Type | Notes |
|---|---|---|
| `template_key` | string | `reply_waiting` / `enquiry_follow_up` / `booking_confirmation` / `booking_reminder` |
| `language` | string | `en` / `fr` / `de` / `es` / `it` |
| `meta_template_id` | string |  |
| `category` | string | As Meta records it; `utility` when submitted |
| `status` | string | `pending` / `approved` / `rejected` / `paused` / `disabled` |
| `status_reason` | string | Meta's reason, when given |
| `submitted_at` | datetime |  |
| `created_at` | datetime |  |
| `updated_at` | datetime |  |

## `channel_status`

**Part:** common

**Feature:** f-048

| Column | Type | Notes |
|---|---|---|
| `channel` | string | `email` / `webform` / `webchat` / `whatsapp` / `sms` |
| `status` | string | `unconfigured` / `connected` / `disconnected` |
| `detail` | simpleObject | Channel identifiers: WhatsApp number, account id and phone number id (f-046); SMS phone number, device id and `last_seen` (f-047); email inbound address |
| `last_checked_at` | datetime |  |
| `created_at` | datetime |  |
| `updated_at` | datetime |  |

## `messages`

**Part:** common

**Feature:** f-048

| Column | Type | Notes |
|---|---|---|
| `contact_id` | link → contacts |  |
| `lead_id` | link → leads |  |
| `channel` | string | `email` / `webform` / `webchat` / `whatsapp` / `sms` |
| `direction` | string | `inbound` / `outbound` |
| `subject` | string | Email only |
| `body` | string |  |
| `language` | string |  |
| `external_id` | string | The channel provider's message id; duplicates ignored |
| `thread_ref` | string | Email thread, or the `webchat_sessions` id |
| `email_message_id` | link → email_messages | Email channel: the email as received (f-018) |
| `status` | string | Inbound: `received` / `processed` / `spam`. Outbound: `draft` / `superseded` / `approved` / `rejected` / `sent` / `delivered` / `failed` |
| `classification` | string | `new_lead` / `existing_customer` / `supplier` / `spam` / `unsupported`; inbound |
| `urgency` | string | `normal` / `urgent`; inbound |
| `summary` | string | The AI's one-sentence summary; inbound |
| `needs_review` | bool | Outbound drafts that may not be sent without approval |
| `review_reasons` | simpleObject | List: `custom_pricing` / `commitment` / `claim` / `validation` |
| `burst_head_id` | link → messages | The first message of the burst it was handled with |
| `ai_generated` | bool |  |
| `replaces_id` | link → messages | The draft this edited message replaces |
| `actor` | string | `user` / `ai` / `system` |
| `actor_user_id` | link → users | When `actor` is `user` |
| `approved_by_id` | link → users |  |
| `approved_at` | datetime |  |
| `claimed_at` | datetime | Set inside a transaction when a task takes the message to process or send it, so no second task takes it; empty when unclaimed |
| `rejection_reason` | string |  |
| `created_at` | datetime | `updated_at` changes only with a status change |
| `updated_at` | datetime | `updated_at` changes only with a status change |
| `metadata` | simpleObject | Channel details: `window_ends_at`, `voice_note`, `media`, `sent_from_phone`, `whatsapp_followup_notice`, `whatsapp_followup_consent` (f-046); `voice` (f-045); `reply_kind`: `acknowledgement` / `answer` / `booking_confirmation` / `booking_reminder` (f-048, f-031) |

## `pending_bursts`

**Part:** common

**Feature:** f-048

| Column | Type | Notes |
|---|---|---|
| `channel` | string | `webchat` / `whatsapp` / `sms` |
| `sender` | string | Phone number in E.164 form, or the `webchat_sessions` id |
| `message_ids` | links → messages | Messages in the burst |
| `last_arrival_at` | datetime |  |
| `created_at` | datetime |  |
| `updated_at` | datetime |  |

## `action_queue`

**Part:** common

**Feature:** f-049

| Column | Type | Notes |
|---|---|---|
| `item_type` | string | `approve_reply` / `urgent_enquiry` / `new_question` / `ai_error` / `ai_ceiling_reached` / `send_failed` / `channel_disconnected` / `webhook_refused` / `template_paused` / `number_quality` / `device_stale` / `voice_note_failed` / `booking_changed` / `backup_failed` (specification 1.3 step 3) |
| `dedupe_key` | string | One open item per type and key |
| `detail` | string |  |
| `priority` | string | `high` / `normal` |
| `title` | string |  |
| `contact_id` | link → contacts |  |
| `lead_id` | link → leads |  |
| `message_id` | link → messages |  |
| `assigned_to_id` | link → users |  |
| `status` | string | `open` / `snoozed` / `done` / `dismissed` |
| `snoozed_until` | datetime |  |
| `closed_by_id` | link → users | Empty when closed by the system |
| `close_note` | string | Dismiss note or rejection reason |
| `escalated_at` | datetime |  |
| `closed_at` | datetime |  |
| `created_at` | datetime |  |
| `updated_at` | datetime |  |

## `files`

**Part:** common

**Feature:** none

| Column | Type | Notes |
|---|---|---|
| `path` | string |  |
| `file` | media | For an image, the web copy (f-029) |
| `file_version` | string |  |
| `kind` | string | `image` / `brief` / `delivery` / `download` / `return` |
| `alt_text` | string | Images: the alternative text |
| `decorative` | bool | Images: shown with empty alternative text |
| `thumbnail` | media | Images: the 400-pixel thumbnail |
| `width` | number | Images: pixels |
| `height` | number | Images: pixels |
| `bytes` | number |  |
| `removed_at` | datetime | When the content was deleted from storage; empty while it exists |
| `uploaded_by` | link → users |  |
| `created_at` | datetime |  |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `email_templates`

**Part:** common

**Feature:** none

| Column | Type | Notes |
|---|---|---|
| `template_id` | string | Unique id |
| `name` | string |  |
| `subject` | string |  |
| `body_html` | string |  |
| `body_text` | string |  |
| `template_type` | string | `welcome` / `confirmation` / `reminder` / `invoice` / `receipt` / `order_update` / `review_request` / `auto_reply` / `quote` |
| `language` | string | `en` / `fr` / `de` / `es` / `it`; one template per type and language |
| `is_active` | bool |  |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `webhook_log`

**Part:** common

**Feature:** none

| Column | Type | Notes |
|---|---|---|
| `gateway` | string | The sender: `stripe` / `ses` / `whatsapp` / `smsgate` / `google` / `easyship` / `management` |
| `event_id` | string | The sender's event id; an id already present is refused |
| `event_type` | string |  |
| `payload_r2_key` | string | Where the payload is stored, private R2 |
| `signature_verified` | bool | Signature verified |
| `status` | string | Processing outcome: `received` / `processed` / `failed` |
| `error_message` | string |  |
| `received_at` | datetime |  |
| `processed_at` | datetime |  |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `health_log`

**Part:** common

**Feature:** none

| Column | Type | Notes |
|---|---|---|
| `timestamp` | datetime |  |
| `status` | string | `healthy` / `degraded` / `unhealthy` |
| `metrics` | simpleObject | Release version, schema fingerprint, background task status, error count |
| `created_at` | datetime |  |

## `error_log`

**Part:** common

**Feature:** none

| Column | Type | Notes |
|---|---|---|
| `timestamp` | datetime |  |
| `function_name` | string |  |
| `error_type` | string |  |
| `error_message` | string |  |
| `severity` | string | `error` / `critical` |
| `user_id` | link → users |  |
| `resolved` | bool |  |
| `resolved_at` | datetime |  |
| `created_at` | datetime |  |
| `updated_at` | datetime | When the row was last changed |

## `notifications`

**Part:** common

**Feature:** none

| Column | Type | Notes |
|---|---|---|
| `user_id` | link → users | The recipient |
| `source` | string | `client` / `platform` |
| `type` | string | e.g. `booking.confirmed`, `account.alert`, `platform.announcement` |
| `priority` | string | `transactional` / `social` / `marketing` |
| `title` | string |  |
| `body` | string |  |
| `data` | simpleObject | Structured payload, e.g. a row id and a url |
| `is_read` | bool | Default False |
| `created_at` | datetime |  |
| `expires_at` | datetime | Empty when it never expires |
| `idempotency_key` | string | Checked before every insert, so the same event is never notified twice |
| `updated_at` | datetime | When the row was last changed |

## `delivery_logs`

**Part:** common

**Feature:** none

| Column | Type | Notes |
|---|---|---|
| `notification_id` | link → notifications |  |
| `channel` | string | `inapp` / `email` |
| `status` | string | `pending` / `sent` / `delivered` / `failed` |
| `attempts` | number | Default 0 |
| `error` | string |  |
| `created_at` | datetime |  |
| `updated_at` | datetime | When the row was last changed |
~~~~
