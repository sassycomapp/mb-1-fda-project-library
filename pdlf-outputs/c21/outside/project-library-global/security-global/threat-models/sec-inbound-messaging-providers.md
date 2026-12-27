---
title: "sec-inbound-messaging-providers"
updated: "2026-12-27"
doc-id: "mb-3d9e5358"
---
# Threat Model — Inbound Messaging Provider Threats

## Applicable Threat

A message channel run by an outside provider (WhatsApp through Meta, SMS through a gateway and the client's phone) delivers text and files into a client instance. A forged or repeated delivery creates false enquiries or replies, a harmful file is stored and opened, a provider's server reads message text, or a sending phone stops without anyone knowing.

## Security Requirement

- Every delivery is authenticated before anything is stored: a signature over the raw body with a key only the parties hold, compared in constant time, or a relay that checks the provider's signature and then calls the instance's authenticated management endpoint.
- A signature that carries a time is refused when the time is outside the window the feature sets.
- An instance accepts only deliveries for its own number and account.
- A repeated delivery is ignored by the provider's message id, looked up and stored in one transaction.
- A received file is kept only when its bytes match its declared type and it is within the size limit; it is opened only through a short-lived signed address.
- Provider credentials are held as f-002 sets out. A secret that belongs to Mybizz's own provider app stays in Mgmt.
- Payloads of message channels are not kept after processing.

## Approved Pattern

SMS: the webhook reads the raw body, checks the HMAC-SHA-256 signature of body and timestamp and that the timestamp is within 5 minutes, and only then processes; a failure returns 401 and stores nothing ([[[default:shared-features/shared-f-047/specification]]](C:/dev/project-library-global/shared-features/shared-f-047/specification.md)). Message text is encrypted end to end between the instance and the phone.

WhatsApp: Mgmt checks the provider's signature with the app secret and forwards to each instance only the entries of its own number; the instance checks the number and account ids again ([[[default:shared-features/shared-f-046/specification]]](C:/dev/project-library-global/shared-features/shared-f-046/specification.md)).

## Prohibited Pattern

```python
# Stores whatever arrives, then checks
payload = json.loads(request.body.get_bytes())
receive_inbound('sms', payload['id'], payload['from'], payload['text'], {})
```

No signature check, no time check, and the parsed body is trusted as the provider's.

## Implementation Guidance

- Check the signature over the exact bytes received, before parsing.
- Count refused deliveries and raise at most one item an hour, so a flood cannot fill the queue.
- A device or channel check task reports a silent phone or disconnected channel to the team.
- Text from a channel is untrusted data everywhere it goes, the AI included ([[[default:security-global/threat-models/sec-ai-agent-introduced-vulnerabilities]]](C:/dev/project-library-global/security-global/threat-models/sec-ai-agent-introduced-vulnerabilities.md)).

## Verification Requirements

- Send a delivery with a wrong signature and one with an old timestamp; confirm refusal and no stored row.
- Send the same delivery twice at once; confirm one message.
- Send a file whose bytes do not match its declared type, and one over the size limit; confirm neither is stored as a file.
- Send a delivery for another instance's number; confirm it is ignored.

## Authoritative Sources

- [[[default:security-global/requirements/sec-requirements-third-party-integration]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-third-party-integration.md)
- [[[default:shared-features/shared-f-046/specification]]](C:/dev/project-library-global/shared-features/shared-f-046/specification.md)
- [[[default:shared-features/shared-f-047/specification]]](C:/dev/project-library-global/shared-features/shared-f-047/specification.md)

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.
