---
title: "mb-1-fda-f-048-specification"
updated: "2026-12-16"
doc-id: "mb-bdd07902"
---
# mb-1-fda-f-048 — Specification

- Every inbound message is stored first as an `inbound` row in `messages` with its external id; a repeat external id is ignored.
- WhatsApp, SMS and webchat messages from the same sender within 12 seconds of each other are combined: each arrival writes a `pending_bursts` row and starts a background task that waits 12 seconds, and only the task holding the latest arrival processes the burst.
- STOP, UNSUBSCRIBE, STOPALL, END, CANCEL, QUIT and OPT OUT (any case, the whole message) set `do_not_contact` at once and end processing (Hard Rule 4).
- The contact is matched by normalised email or by phone number in E.164 form; otherwise created.
- The AI returns strict JSON: classification, extracted details, urgency, whether the reply needs custom pricing or a commitment, a one-sentence summary and a draft in the customer's language when that is English, French, German, Spanish or Italian, and in English otherwise. The server validates every field; a failed validation raises an `ai_error` item.
- Outbound rate limit: 40 messages per hour per channel per instance; a list or batch send function does not exist.
