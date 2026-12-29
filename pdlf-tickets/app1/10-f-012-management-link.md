---
title: "10: Management link"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-7736064f"
updated: "2026-12-28"
type: ticket
tags: ["hosting", "access and roles"]
aliases: ["mb-7736064f"]
---

## Description

The instance side of `mb-5-mgmt`: management endpoint and its named actions (including creating the Owner account), event push with outbox, heartbeat, suspend and unsuspend, account state, error and health logs, and `register_usage`.

- **Feature:** f-012; folder `shared-features\shared-f-012\`
- **Forms:** none
- **Server functions:** management HTTP endpoint, create_owner_account, push_event, suspend, unsuspend, register_usage, record_health (server only)
- **Tables:** mgmt_outbox, webhook_log, error_log, health_log, config
- **Depends on:** 05, 09

### Acceptance tests

f-012-AT-01, f-012-AT-02, f-012-AT-03, f-012-AT-04, f-012-AT-05, f-012-AT-06, f-012-AT-07, f-012-AT-08, f-012-AT-09, f-012-AT-10, f-012-AT-11, f-012-AT-12, f-012-AT-13, f-012-AT-14, f-012-AT-15, f-001-AT-08, f-001-AT-25, f-009-AT-05, f-009-AT-07

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.

### From the plan

Common. Data: operations records, no personal data in logs; `mgmt_outbox` 7 days at most; `webhook_log` 30 days in the table and 10 years in the bucket; error and health logs a rolling window. Security events: every management call audited. Platform secrets in Anvil app secrets. Server package `requests` confirmed here. Builds the shared outbound caller: only the hosts of design section 23.6.

## Links

- **Governs:** [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) (management endpoints); [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2, B10); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/05-f-001-sign-in-and-second-factor]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/05-f-001-sign-in-and-second-factor.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/09-f-002-vault]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/09-f-002-vault.md) (must be finished first); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (management endpoint); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) (how it works); [[[default:shared-features/shared-f-012/shared-f-012-schema]]](C:/dev/project-library-global/shared-features/shared-f-012/shared-f-012-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-012/tests]]](C:/dev/project-library-global/shared-features/shared-f-012/tests.md); [[[default:shared-features/shared-f-001/tests]]](C:/dev/project-library-global/shared-features/shared-f-001/tests.md); [[[default:shared-features/shared-f-009/tests]]](C:/dev/project-library-global/shared-features/shared-f-009/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** hosting; access and roles.

## Comments
