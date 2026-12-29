---
title: "Mybizz-FDA Step 15: proposals for global documents"
updated: "2026-12-27"
doc-id: "mb-0aea824c"
type: record
aliases: ["mb-0aea824c"]
---

# Proposals for global documents

| # | Document | Proposal | Reason |
|---|---|---|---|
| 1 | `security-global/threat-models` | A document for inbound messaging providers (WhatsApp, SMS gateway) | Boundaries B5 and B6 have none |
| 2 | `security-global/threat-models` | A document for third-party calendar access | Boundary B7 has none |
| 3 | `security-global/threat-models` | A document for outbound look-up services | Boundary B9 has none |
| 4 | `spec-client-instance-hosting` | The web server trusts a forwarded client address only from the proxy's published ranges | D41 |
| 5 | `shared-f-048`, `shared-f-049` | Claim before processing and before sending; an unknown send outcome is never resent | D38 to D40 |
| 6 | `shared-f-016`, `shared-f-017`, `shared-f-048` | Common tables hold a trade item as a string key, never a link | D37 |
