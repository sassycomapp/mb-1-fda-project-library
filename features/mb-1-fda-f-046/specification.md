---
title: "mb-1-fda-f-046-specification"
updated: "2026-12-16"
doc-id: "mb-d7a1f695"
---
# mb-1-fda-f-046 — Specification

- Meta WhatsApp Cloud API through Meta's Embedded Signup v4 in the setup wizard; Mybizz is a Meta Tech Provider.
- On completion the instance exchanges the returned code for a business token, stores it in the Vault, registers the phone number, subscribes Mybizz's Meta app to the client's WhatsApp Business account, and sets the phone number's callback address to `https://[client-name].fda.mybizz.live/_/api/whatsapp` with its own verify token.
- Every webhook is checked against Meta's `X-Hub-Signature-256` header.
- Free-form replies are sent only within 24 hours of the customer's last message; follow-ups after that use approved utility templates.
- A Settings flag `whatsapp_available` is false until Mybizz-Live Ltd is registered and Meta-verified; while false, the WhatsApp step and screens are hidden. The flag is set by Mgmt for every instance at once.
