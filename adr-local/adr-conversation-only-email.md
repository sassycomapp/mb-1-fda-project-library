---
title: "adr-conversation-only-email"
updated: "2026-12-28"
doc-id: "mb-ff329a35"
type: decision
tags: ["messages"]
aliases: ["mb-ff329a35"]
---
# Email in Mybizz-FDA serves conversations only

Mybizz-FDA uses email forwarding and sending through Amazon SES. It has no domain mailboxes, team inbox or marketing email, and so deviates from common aspect 7 in that part.

The reason is the business domain: the product answers each customer's own conversation (Hard Rule 1), and the client keeps its own mailbox.

## Consequences

- A client's own domain is verified for sending only.
- No marketing consent is collected.

*End of `adr-conversation-only-email` ADR*

## Links

- **Governs:** [[[default:specifications-global/spec-integration]]](C:/dev/project-library-global/specifications-global/spec-integration.md) (email and outside services); [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) (Amazon SES).
- **Uses:** [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email).
- **Topics:** messages.
