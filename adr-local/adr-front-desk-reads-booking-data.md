---
title: "adr-front-desk-reads-booking-data"
updated: "2026-12-27"
doc-id: "mb-1a3742a1"
---
# The front desk reads booking data

In Mybizz-FDA, the common front desk features (f-043, f-048) read the services, free times and booking links of f-031 Booking, which is a trade feature. The common features f-005 (dashboard figures), f-016 (lifecycle and totals), f-021 (post-meeting follow-up), f-044 and f-049 (booking changes) read booking data in the same way. This records that use, as `adr-common-and-trade-modules` in `project-library-global` requires.

The reason is the business domain: a reply to an enquiry offers real meeting times.

## Consequences

- The front desk reads booking data only through f-031's server functions.
- f-031 stays `trade`.

*End of `adr-front-desk-reads-booking-data` ADR*
