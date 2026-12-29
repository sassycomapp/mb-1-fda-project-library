---
title: "27: Web enquiry form"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-7370f02b"
updated: "2026-12-28"
type: ticket
tags: ["contacts", "website pages"]
aliases: ["mb-7370f02b"]
---

## Description

The public enquiry form, embeddable on the client's site, with allowed domains, limits and the website code. Builds the Channels and embeds settings tab.

- **Feature:** f-020.1; folder `shared-features\shared-f-020\`
- **Forms:** settings.ChannelsTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server-served pages:** the enquiry form page `/_/embed/form`, built from its screen requirement
- **Server functions:** submit_enquiry, get_website_code, get_channel_settings, save_allowed_origins, enquiry_form_page (endpoint)
- **Tables:** messages, capture_metrics, rate_limits
- **Depends on:** 16, 24

### Acceptance tests

f-020-AT-01, f-020-AT-03, f-020-AT-04, f-020-AT-05, f-020-AT-06, f-020-AT-07, f-020-AT-12, f-020-AT-14, f-020-AT-17, f-020-AT-18

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B1 public input: server validation, limit per address (D41), allowed domains, escaped output, signed links with expiry.
- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. Embed endpoint sets its own `Content-Security-Policy` (D20). Off until a Privacy Policy is published (D30). Data: Personal.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B1, B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/16-f-026-policies-and-consent]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/16-f-026-policies-and-consent.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/24-f-048-intake-and-drafting]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/24-f-048-intake-and-drafting.md) (must be finished first); [[[default:anvil-docs/how-to/serving-ui-from-http-routes]]](C:/dev/project-library-global/anvil-docs/how-to/serving-ui-from-http-routes.md) (server-served form); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-020/specification]]](C:/dev/project-library-global/shared-features/shared-f-020/specification.md) (how it works); [[[default:shared-features/shared-f-020/screens]]](C:/dev/project-library-global/shared-features/shared-f-020/screens.md); [[[default:shared-features/shared-f-020/shared-f-020-schema]]](C:/dev/project-library-global/shared-features/shared-f-020/shared-f-020-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-020/tests]]](C:/dev/project-library-global/shared-features/shared-f-020/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** contacts; website pages.

## Comments
