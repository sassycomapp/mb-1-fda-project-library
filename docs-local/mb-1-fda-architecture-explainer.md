---
title: "mb-1-fda-architecture-explainer"
updated: "2026-12-22"
doc-id: "mb-ebfd9d25"
---
# Mybizz-FDA — Architecture Explainer

This document explains, in plain language, how Mybizz-FDA is built and why it is built that way. It is written for the developer. The build does not depend on it: the build standard is `mb-1-fda-architecture-reference.md`.

---

## 1. The Big Picture

Mybizz-FDA is one Mybizz business. Like every Mybizz business, it is made of five apps.

- **App 1** is the workshop. All building and testing happens here, on Anvil.works.
- **App 2** is the finished product. When App 1 is ready, a copy of it is released into App 2. App 2 holds every screen and every piece of logic.
- **App 3** is the empty shell a client gets. It holds the list of tables, the startup routine and the scheduled jobs, and it relies on App 2 for everything else.
- **App 4** is a client's own running copy: App 3 and App 2 together, with the client's own data. Every client has one, and each one runs on Mybizz's own Hetzner servers.
- **Mgmt** is Mybizz's control room. One control room serves every Mybizz business. It signs up clients, starts their copies, updates them, and shows whether each one is healthy.

**Why:** building once in App 1 and releasing to App 2 means every client gets every fix at the same moment. Keeping App 3 empty means no client copy can drift away from the product.

---

## 2. One Client, One Copy

Every client has its own copy of Mybizz-FDA, with its own database. No client's data ever sits in the same database as another client's data.

**Why:** a mistake in one client's copy cannot leak into another client's copy. Data protection is built into the structure, not left to careful coding.

Each copy has its own web address, such as `smithconsulting.fda.mybizz.live`. The client's team signs in there. The client needs no website domain for this.

---

## 3. Where the Copies Run

The client copies run on rented Hetzner servers in the EU.

- One **application server** runs every client copy, each in its own sealed box (a container).
- One managed **database service**, run by Ubicloud, holds one database per client. A second database keeps a live copy and takes over by itself if the first fails, and Ubicloud keeps continuous backups.
- **Caddy**, a small program on the application server, gives every client copy its secure web address (HTTPS) automatically.

**Why Hetzner:** Hetzner costs a fraction of managed hosting, which keeps Mybizz-FDA affordable at £45 a month.

**What it takes:** because Mybizz runs these servers itself, the servers update their own security patches, report their health to Mgmt, and are watched by an outside check every 5 minutes. Nightly backups of each client's data go to the client's own storage.

Mgmt never logs into the servers. A small program on the server, the provisioning runner, reaches out to Mgmt and accepts only a short list of fixed jobs: start a copy, update a copy, resize, suspend, resume, remove, and report health.

**Why:** nothing on the server is open to the internet for control, so there is nothing for an attacker to reach.

---

## 4. How an Enquiry Travels

A customer's message goes straight to the client's own copy, which finds or creates the customer, lets the AI draft a reply from the client's own information, and sends the reply on the same channel once the client's approval mode allows. Described in [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) and [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md).

**Why the AI only proposes:** the AI can be wrong. The application checks everything, the calendar decides free times, and a person approves anything that matters.

---

## 5. The Channels

| Channel | Described in |
|---|---|
| Email | [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) |
| Website form | [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) |
| Website chat and voice | [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md) and [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md) |
| WhatsApp | [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md) |
| SMS | [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md) |

**Why email is forwarded:** reading a client's Gmail directly would require Google's yearly paid security audit. Forwarding works with every mail provider and needs no audit.

---

## 6. Calendars

Bookings are described in [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md).

**Why a customer keeps one team member:** a small team shares enquiries, but each customer should deal with one person.

---

## 7. AI and Its Costs

The AI is described in [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md).

**Why the client's own key:** the client controls its AI spending, and Mybizz never resells AI.

---

## 8. The Client's Data

Backups, history and the data the client keeps are described in [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md), leaving in [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-071/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-071/specification.md), and what Mgmt holds in [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-070/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-070/specification.md).

---

## 9. What Has to Happen Before Launch

- The Hetzner servers, Caddy, the provisioning runner and the Ubicloud database service are set up and tested.
- Amazon SES is set up for `in.fda.mybizz.live` and `reply.fda.mybizz.live`.
- Google approves Mybizz's calendar access for the optional busy-time sync (a sensitive-scope verification, without a security audit), once for every Mybizz application.
- Paddle accepts Mybizz and the £45 price.
- Mybizz's own front desk runs on mybizz.live, so prospects can try Mybizz-FDA.
- After Mybizz-Live Ltd is registered: Meta verifies the company as a Tech Provider, and Mgmt switches WhatsApp on for every client.
