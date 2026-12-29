---
title: "adr-no-payments-and-no-money-records"
updated: "2026-12-28"
doc-id: "mb-2f27f18a"
type: decision
tags: ["payments"]
aliases: ["mb-2f27f18a"]
---
# No payments and no money records in Mybizz-FDA

Mybizz-FDA takes no customer payments and keeps no money records. It deviates from common aspect 6 on Stripe and from common aspect 11 on currency: no system currency, tax country or display currencies are set.

The reason is the business domain: a front desk answers enquiries and books meetings; Hard Rule 2 of the concept forbids payments.

## Consequences

- PCI DSS does not apply.
- The high-value enquiry threshold is a plain number, and a service's "from" price is the client's own text.
- The webhook and outbound-call rules of aspect 6 apply unchanged.

*End of `adr-no-payments-and-no-money-records` ADR*

## Links

- **Governs:** [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (payment rules not used here).
- **Uses:** [[[mb-1-fda-project-library:docs-local/mb-1-fda-concept]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-concept.md) (the product); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (payments, not used).
- **Topics:** payments.
