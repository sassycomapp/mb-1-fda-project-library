---
title: "16: Policies and consent records"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-de9c3c00"
updated: "2026-12-27"
---

## Description

The clause builder, publishing Privacy Policy and Terms, the legal acknowledgement, the acceptance box and consent records. The web form and webchat stay off until a Privacy Policy is published (D30). The product's own suggested clause is the Privacy Policy clause; the AI line and the consent line are fixed screen texts (D17).

- **Feature:** f-026; folder `shared-features\shared-f-026\`
- **Forms:** policies.PolicyListForm, policies.PolicyEditorForm, public_pages.PolicyForm, settings.LegalPagesTab, settings.LegalAckTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** list_policies, create_policy, get_policy_editor, add_suggested_clause, save_clause, set_clause_active, reorder_clauses, delete_clause, publish_policy, unpublish_policy, delete_policy, acknowledge_legal, get_published_policies, get_policy_page, acceptance_box, record_acceptance (server only), record_notice (server only), get_legal_acknowledgement
- **Tables:** policies, policy_clauses, clause_library, consents, business_profile
- **Depends on:** 07, 11, 12

### Acceptance tests

f-026-AT-01, f-026-AT-02, f-026-AT-03, f-026-AT-04, f-026-AT-06, f-026-AT-07, f-026-AT-08, f-026-AT-09, f-026-AT-10, f-026-AT-11, f-026-AT-12, f-026-AT-14, f-026-AT-15, f-026-AT-21, f-026-AT-23, f-026-AT-24

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B1 public input: server validation, limit per address (D41), allowed domains, escaped output, signed links with expiry.
- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B11 storage: client's own bucket, encrypted copies, locked retention, restore test, short signed links.

### From the plan

Common. Data: published policies public, every published version kept; acceptance records 7 years. Published policies and consent records go to the bucket. Export duty: CSV (ticket 36). No marketing consent box (D18).

## Comments
