---
title: "mb-1-fda-f-048-schema"
updated: "2026-12-16"
doc-id: "mb-21d32bf8"
---
# mb-1-fda-f-048 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `channel_status`

| Column | Type | Values / notes |
|---|---|---|
| `channel` | string | `email` / `webform` / `webchat` / `whatsapp` / `sms` |
| `status` | string | `unconfigured` / `connected` / `disconnected` |
| `detail` | simpleObject | Channel identifiers (phone number id, SMSGate device id, inbound address) |
| `last_checked_at` | datetime | |
| `created_at`, `updated_at` | datetime | |

## `messages`

| Column | Type | Values / notes |
|---|---|---|
| `contact_id` | link → contacts | |
| `lead_id` | link → leads | |
| `channel` | string | `email` / `webform` / `webchat` / `whatsapp` / `sms` |
| `direction` | string | `inbound` / `outbound` |
| `subject` | string | Email only |
| `body` | string | |
| `language` | string | |
| `external_id` | string | Practitioner message id; duplicates ignored |
| `thread_ref` | string | Email thread or chat session reference |
| `email_message_id` | link → email_messages | Email channel: the email as received or sent (f-018, forwarding mode) |
| `status` | string | `received` / `draft` / `superseded` / `approved` / `rejected` / `sent` / `delivered` / `failed` |
| `ai_generated` | bool | |
| `replaces_id` | link → messages | The draft this edited message replaces |
| `actor` | string | `user` / `ai` / `system` |
| `actor_user_id` | link → users | When `actor` is `user` |
| `approved_by_id` | link → users | |
| `approved_at` | datetime | |
| `rejection_reason` | string | |
| `created_at`, `updated_at` | datetime | `updated_at` changes only with a status change |
| `metadata` | simpleObject | |

## `pending_bursts`

| Column | Type | Values / notes |
|---|---|---|
| `channel` | string | `webchat` / `whatsapp` / `sms` |
| `sender` | string | Phone number or chat session token |
| `message_ids` | links → messages | Messages in the burst |
| `last_arrival_at` | datetime | |
| `created_at`, `updated_at` | datetime | |
