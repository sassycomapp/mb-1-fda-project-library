---
title: "mb-1-fda-f-043-schema"
updated: "2026-12-16"
doc-id: "mb-650a2ab5"
---
# mb-1-fda-f-043 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `faqs`

| Column | Type | Values / notes |
|---|---|---|
| `question` | string | |
| `answer` | string | |
| `approved_by_id` | link → users | |
| `active` | bool | |
| `created_at`, `updated_at` | datetime | |

## `saved_replies`

| Column | Type | Values / notes |
|---|---|---|
| `title` | string | |
| `body` | string | |
| `approved_by_id` | link → users | |
| `active` | bool | |
| `created_at`, `updated_at` | datetime | |
