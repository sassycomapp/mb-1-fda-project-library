---
title: "mb-1-fda-f-044-schema"
updated: "2026-12-16"
doc-id: "mb-b50a5d93"
---
# mb-1-fda-f-044 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `webchat_sessions`

| Column | Type | Values / notes |
|---|---|---|
| `session_token` | string | |
| `contact_id` | link → contacts | Once the customer leaves contact details |
| `origin` | string | Website the chat ran on |
| `voice_used` | bool | |
| `last_activity_at` | datetime | |
| `created_at`, `updated_at` | datetime | |
