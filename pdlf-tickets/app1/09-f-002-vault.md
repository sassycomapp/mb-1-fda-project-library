---
title: "09: The Vault"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-33dc9128"
updated: "2026-12-28"
type: ticket
tags: ["security", "access and roles"]
aliases: ["mb-33dc9128"]
---

## Description

The Vault: the client's keys encrypted, its own second code, values never shown again, age warnings, and the platform credentials read from instance settings. `vault_open` and the reset flow. Builds the `push_event` seam with its test fake, completed by ticket 10.

- **Feature:** f-002; folder `shared-features\shared-f-002\`
- **Forms:** settings.VaultForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** vault_status, vault_start_enrolment, vault_confirm_enrolment, vault_open, vault_close, vault_list, vault_save, vault_delete, vault_request_code_reset, vault_complete_code_reset, get_platform_secret (server only), push_event (server only, seam)
- **Tables:** vault, vault_codes
- **Depends on:** 06, 07

### Acceptance tests

f-002-AT-01, f-002-AT-02, f-002-AT-03, f-002-AT-04, f-002-AT-05, f-002-AT-06, f-002-AT-07, f-002-AT-08, f-002-AT-09, f-002-AT-10, f-002-AT-11, f-002-AT-12, f-002-AT-13, f-002-AT-14, f-002-AT-15, f-002-AT-16, f-002-AT-17, f-002-AT-18, f-002-AT-19, f-002-AT-20, f-002-AT-21, f-002-AT-22, f-002-AT-24

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B3 sign-in: second factor, lock after 5 failures, 30-minute idle end, fresh second factor for high-value actions.
- B14 dependencies: pinned packages, secret scan.

### From the plan

Common. Security decisions: 5 wrong codes lock the Vault, it closes after 5 minutes, client secrets one year, platform secrets replaced yearly. Data: Restricted, until replaced or deleted. Client exit: the Vault is exported decrypted and the Owner told to change the keys (ticket 36). Server package `cryptography` confirmed here.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2, B3, B14); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/06-f-001-users-account-and-audit]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/06-f-001-users-account-and-audit.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/07-f-004-settings-and-business-profile]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/07-f-004-settings-and-business-profile.md) (must be finished first); [[[default:anvil-docs/api/anvil.secrets]]](C:/dev/project-library-global/anvil-docs/api/anvil.secrets.md) (encryption calls); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (how it works); [[[default:shared-features/shared-f-002/screens]]](C:/dev/project-library-global/shared-features/shared-f-002/screens.md); [[[default:shared-features/shared-f-002/shared-f-002-schema]]](C:/dev/project-library-global/shared-features/shared-f-002/shared-f-002-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-002/tests]]](C:/dev/project-library-global/shared-features/shared-f-002/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** security; access and roles.

## Comments
