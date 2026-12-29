---
title: "mb-1-fda-f-016-a-scope"
updated: "2026-12-28"
doc-id: "mb-37779dc8"
type: feature
tags: ["contacts"]
aliases: ["mb-37779dc8"]
---
# mb-1-fda-f-016-a — Scope

Mybizz-FDA's adaptation of [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) f-016, whose design is in `project-library-global/shared-features/shared-f-016/`.

## Rules

1. Mybizz-FDA has no segments, because it sends no marketing (Hard Rule 1); f-016 rules 13 and 14 do not apply.
2. The front desk moves lead stages itself: `responded` when the first reply is sent, `meeting_booked` when a meeting is booked (f-031), and `stalled` after the final follow-up (f-021.1). Team members also move stages, as f-016 rule 12 sets out.
3. A contact needs an email address or a telephone number; a contact reached only by WhatsApp or SMS is matched by telephone (f-016 rule 2).
4. The contact's company is the `company` text column, since Mybizz-FDA has no f-017 companies.
5. Every other rule of f-016 applies to Mybizz-FDA unchanged, including `do_not_contact` (Hard Rule 4); notes are timeline events, which are never edited (Hard Rule 5).

## Links

- **Uses:** [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (booked meetings move the stage); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (follow-up stalls leads); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md) (companies not used).
- **Tested by:** [[[mb-1-fda-project-library:features/mb-1-fda-f-016-a/tests]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/features/mb-1-fda-f-016-a/tests.md) (acceptance tests).
- **Varies:** [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md).
- **Topics:** contacts.
