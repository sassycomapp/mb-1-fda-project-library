---
title: "mb-1-fda-f-047-specification"
updated: "2026-12-16"
doc-id: "mb-5a7c50f3"
---
# mb-1-fda-f-047 — Specification

- SMSGate in cloud server mode; the Owner enters the SMSGate username and password in the wizard; the instance registers its webhook `https://[client-name].fda.mybizz.live/_/api/sms` for `sms:received` and the delivery events.
- SMSGate end-to-end encryption and webhook signing are switched on; the passphrase and signing key are in the Vault; every webhook signature is checked.
- A scheduled task every 15 minutes checks the device's last-seen time; a stale device raises a high-priority action-queue item.
