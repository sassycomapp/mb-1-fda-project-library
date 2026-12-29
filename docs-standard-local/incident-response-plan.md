---
title: "Mybizz-FDA: Incident Response Plan"
updated: "2026-12-28"
doc-id: "mb-0dc7c51d"
type: standard
tags: ["security", "personal data and law"]
aliases: ["mb-0dc7c51d"]
---

# Mybizz-FDA: incident response plan

## Every incident, in this order

1. Contain: stop the harm without destroying evidence.
2. Record the incident in Mgmt, with time, what is known and each action taken.
3. Call the insurer's incident line before engaging any outside supplier.
4. Personal data breach: report to the Information Commissioner's Office within 72 hours of becoming aware.
5. Notify affected clients without undue delay.
6. Recover, then check the recovery.
7. Add the cause to the threat model and a test for it.

The developer leads. Each client is the controller of its contacts' data; Mybizz tells the client what it needs to inform its own contacts.

## By threat

| Threat | Noticed by | Contained by | Recovered by |
|---|---|---|---|
| Flooding of public endpoints | Limit events, heartbeat | Block at Cloudflare; turn the form or chat off | Remove the block; clear spam |
| Stolen staff session or password | Sign-in audit, lock events | End sessions, deactivate the user | Reset password and second factor; review the audit |
| Stolen outside-service key | Provider alert, unusual use | Revoke at the provider | New key into the Vault |
| Forged or replayed inbound call | Signature failure events | Block the source; rotate the webhook secret | Remove false records |
| Forged management call | Audit of management calls | Rotate the management and event tokens | Reverse the actions taken |
| Data taken by export or storage | Export audit, storage logs | Revoke keys and links | New keys; notify as above |
| Backup lost or unreadable | Restore test, nightly task failure | Stop purges | Fresh backup; repeat the restore test |
| Harmful AI reply | Approver, contact complaint | Turn drafting off | Correct the contact; adjust prompt and evaluation set |
| Wrong or doubled sending | Send-unknown items, bounce rate | Pause sending | Tell affected contacts; fix the send path |
| Host or database reached | Host alerts, refusal logs | Isolate the instance | Rebuild from signed image and verified backup; replace every secret |
| Poisoned dependency or leaked secret | Secret scan, dependency check | Stop releases; revoke the secret | Clean release; roll back if live |

## Links

- **Governs:** [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (the standard); [[[default:security-global/infrastructure/sec-backup-recovery-integrity]]](C:/dev/project-library-global/security-global/infrastructure/sec-backup-recovery-integrity.md) (recovery proof).
- **Uses:** [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (personal data duties); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (Mgmt records incidents).
- **Topics:** security; personal data and law.
