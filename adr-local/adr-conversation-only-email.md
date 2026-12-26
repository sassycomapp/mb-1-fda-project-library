---
title: "adr-conversation-only-email"
updated: "2026-12-26"
doc-id: "mb-ff329a35"
---
# Email in Mybizz-FDA serves conversations only

Mybizz-FDA uses email forwarding and sending through Amazon SES. It has no domain mailboxes, team inbox or marketing email, and so deviates from common aspect 7 in that part.

The reason is the business domain: the product answers each customer's own conversation (Hard Rule 1), and the client keeps its own mailbox.

## Consequences

- A client's own domain is verified for sending only.
- No marketing consent is collected.

*End of `adr-conversation-only-email` ADR*
