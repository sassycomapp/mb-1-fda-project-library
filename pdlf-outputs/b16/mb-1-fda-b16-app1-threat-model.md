---
title: "Mybizz-FDA App 1: Threat Model"
updated: "2026-12-28"
doc-id: "mb-d82873bb"
type: record
aliases: ["mb-d82873bb"]
---

# Mybizz-FDA: threat model

Scope: one client instance, its database, its outside services and its link with Mgmt. Security target: OWASP ASVS Level 2 principles, Level 3 for payment and administration paths.

**Assets:** contact details, message and chat content, bookings, staff accounts, the client's outside-service keys, the audit trail, the client's sending reputation.

**Actors:** visitor, sender of an inbound message, team member (Staff, Admin, Manager, Owner), a party holding a stolen session or key, a compromised outside service.

**Data flow:**

```
visitor, sender --> [B1 public] --> app server --> database
team member browser --> [B2] ----/        |--> [B3..B9 outside services]
Mgmt --> [B10] ---------------------------|--> [B11 object storage]
staff role --> [B12] --> higher role
inbound text --> [B13] --> AI
```

Owner: **A** = Anvil platform, **P** = application.

## Boundaries

| # | Boundary | Threats | Control | Owner | Governing document | Tests |
|---|---|---|---|---|---|---|
| B1 | Public forms, chat, booking pages | Spam, flooding, injection, scripted markup, forged address | Server validation, limits per address (D41), allowed domains, escaped output, link signatures with expiry | P | threat-models/denial-of-service, injection-unsafe-input | ST-01, SC-06, SC-09, RL-14 |
| B2 | Browser to server | Changed client code, calling hidden functions, reading another record by id | Every server function states its access rule; tables `client: none`; identity from the session only; row ownership checked | A sessions; P rules | cloud/anvil-platform-responsibility-boundary; threat-models/broken-access-control-within-instance, insecure-direct-object-reference | ST-02, SC-05, BR-03 |
| B3 | Sign-in and session | Guessing, reuse of breached passwords, stolen session | Users service with second factor; lock after 5 failures; 30-minute idle end; fresh second factor for high-value actions | A factors; P limits | threat-models/authentication-session | ST-12, SC-01 to SC-04 |
| B4 | Email service | Forged notifications, repeated delivery, abuse of sending identity | Signature and topic check, one intake (D42), de-duplication (D39), send caps | P | cloud/email-service-trust-boundary | ST-09, SC-06 |
| B5 | WhatsApp | Forged webhook, repeat, media of a harmful type | Signature check, de-duplication, type and size limits | P | requirements (third-party integration) | ST-09, SC-07 |
| B6 | SMS gateway | Forged webhook, device offline, content read at the gateway | Signature check, end-to-end passphrase, device check task | P | requirements (third-party integration) | ST-09, BR-02 |
| B7 | Calendar | Stolen refresh token, wrong calendar written | Token in the Vault, per member, narrowest scope, removal at deactivation | P | requirements (third-party integration) | ST-03, ST-09 |
| B8 | AI provider and relay | Personal data sent out, cost run-up, provider invents prices or promises | Minimum context, spend cap, claim check, human approval of every reply | P | threat-models/ai-agent-introduced-vulnerabilities, business-logic-race-conditions | BR-02, RL-14 |
| B9 | Breached-password and DNS look-ups | Password disclosed | Only a hash prefix leaves | P | threat-models/authentication-session | SC-01 |
| B10 | Mgmt to instance and back | Forged management call, stolen token, replay | Bearer token and timestamp, idempotency key, only the named actions, every call audited | P | cloud/management-service-authentication | SC-08, SC-12 |
| B11 | Object storage and backups | Bulk theft, deletion of backups, unreadable backup | Client's own bucket, encrypted backups, locked retention, restore test, short signed links | P | threat-models/data-exfiltration-bulk-export | RL-02, RL-18, ST-03 |
| B12 | Role to higher role | Self-promotion, last Owner removed, export by Staff | Server role checks, invite and change limited by rank, fresh second factor, audit row, one Owner always | P | threat-models/privilege-escalation | ST-02, SC-03, SC-12 |
| B13 | Inbound text to AI | Instructions hidden in a message, data pulled into a reply | Text marked as data; AI has no tools and no write access; output checked; a person approves | P | threat-models/ai-agent-introduced-vulnerabilities | SC-06, BR-02 |
| B14 | Dependencies and release | Poisoned package or image, secret in Git | Pinned packages, signed images, secret scan each step | P | cloud/github-repository-access-control | ST-03, ST-13, RL-19 |
| B15 | Host to database | Database reached from outside, one client reaching another | One container and database per client; database closed to the internet | A, P | cloud/client-provisioning-security | SC-14, RL-16, RL-17 |

Payment: the instance holds no card data and takes no payment (billing is Mgmt and Paddle), so `sec-payment-gateway-trust-boundary` and `threat-models/payment-manipulation` apply to Mgmt only (SC-10).

**Gaps:** B5, B6, B7 and B9 have no document of their own in `security-global`; the third-party integration requirements and the nearest threat model govern them. The gaps go to the global proposals.

## Residual risks

| Risk | Why accepted | Owner |
|---|---|---|
| A team member copies what their role may read | The role needs the data; reads of exports are audited | Client |
| The SMS device is a phone outside the platform | The client's choice to use SMS | Client |
| No independent penetration test before income covers it | David's decision; SC-16 is carried | David |

## Plan of security assessments

| Assessment | When | Test |
|---|---|---|
| Static analysis and dependency check | Every ticket and release | ST-13 |
| Independent review of security changes | Every change to a security path | SC-15 |
| Dynamic scan of the running app | Every release | SC-18 |
| Threat model review | Every release and every new outside service | SC-17 |
| Level 3 register check | Every release | SC-19 |
| Independent penetration test | Once income covers it | SC-16 |
| Assessments the data or a payment provider requires | When a change brings them into scope | SC-10 |
