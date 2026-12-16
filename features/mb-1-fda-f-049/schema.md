---
title: "mb-1-fda-f-049-schema"
updated: "2026-12-16"
doc-id: "mb-3616406f"
---
# mb-1-fda-f-049 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `action_queue`

| Column | Type | Values / notes |
|---|---|---|
| `item_type` | string | `approve_reply` / `urgent_enquiry` / `new_question` / `channel_disconnected` / `ai_error` / `ai_ceiling_reached` / `send_failed` / `booking_changed` / `backup_failed` |
| `priority` | string | `high` / `normal` |
| `title` | string | |
| `contact_id` | link → contacts | |
| `lead_id` | link → leads | |
| `message_id` | link → messages | |
| `assigned_to_id` | link → users | |
| `status` | string | `open` / `snoozed` / `done` / `dismissed` |
| `snoozed_until` | datetime | |
| `closed_by_id` | link → users | |
| `closed_at` | datetime | |
| `created_at`, `updated_at` | datetime | |
