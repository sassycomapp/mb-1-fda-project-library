---
title: "adr-no-annual-plan-and-no-referral-credit"
updated: "2026-12-28"
doc-id: "mb-1e657959"
type: decision
tags: ["payments", "business"]
aliases: ["mb-1e657959"]
---
# No annual plan and no referral credit for Mybizz-FDA

Mybizz Front Desk Assistant is sold at one fixed monthly price of £45, with no annual plan ([[[mb-1-fda-project-library:docs-local/mb-1-fda-concept]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-concept.md), section 7). Mybizz Front Desk Assistant takes no part in the referral credit of [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md), which rewards only the standard annual plan of Mybizz-CS and Mybizz-Ecom.

The reason is margin. The margin on a Mybizz Front Desk Assistant client is too small to carry two free months or a referral credit.

## Considered options

- **Monthly price only; no annual plan; no referral credit** (chosen).
- **An annual plan with the standard two free months, and the referral credit** — rejected: the margin on a Mybizz Front Desk Assistant client is too small.

## Consequences

- Mgmt gives a Mybizz Front Desk Assistant client no referral code and no referral link.
- Billing offers Mybizz Front Desk Assistant only the monthly plan.
- A Mybizz Front Desk Assistant client who also signs up to Mybizz-CS on the annual plan takes part in the referral credit as a Mybizz-CS client.

*End of `adr-no-annual-plan-and-no-referral-credit` ADR*

## Links

- **Governs:** [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) (pricing and referral credit).
- **Uses:** [[[mb-1-fda-project-library:docs-local/mb-1-fda-concept]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-concept.md) (the price); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (billing).
- **Topics:** payments; business.
