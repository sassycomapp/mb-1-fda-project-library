---
title: "mb-1-fda-f-049-specification"
updated: "2026-12-16"
doc-id: "mb-e1b2a8b4"
---
# mb-1-fda-f-049 — Specification

- `approval_mode`: `draft_only` / `approve_before_send` (default) / `autonomous_low_risk`.
- Autonomous sending applies only to acknowledgements, booking confirmations and reminders, and only when the AI marked no custom pricing or commitment and the urgency is normal.
- An edited draft is stored as a new message; the draft row keeps its text and is marked `superseded` (Hard Rule 5).
- Every approval, edit, rejection, dismissal and send records the user and the time.
