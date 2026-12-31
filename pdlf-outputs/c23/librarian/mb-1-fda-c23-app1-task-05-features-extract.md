---
title: "mb-1-fda-c23-app1-task-05-features-extract"
doc-id: "mb-cbfd3862"
updated: "2027-01-01"
type: record
aliases: ["mb-cbfd3862"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 05: the feature rules, server functions, roles and user flows of f-016 with its Front Desk adaptation, and of f-026

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-016\scope.md` > Contacts

Lines 23 to 32. f-016 rules on contacts

~~~~
1. One `contacts` row per person is the only person record of the instance; every table that refers to a person links to it ([[[default:adr-global/adr-single-contacts-table]]](C:/dev/project-library-global/adr-global/adr-single-contacts-table.md)).
2. A booking, order, payment, enquiry, message, lead capture or customer registration finds its contact by email address (trimmed, lowercase), or else by telephone number (E.164), and creates one only when none matches. A match fills only the contact's empty fields; it never overwrites what is there.
3. A contact's status is `lead` until the person's first booking, order, payment or membership, then `customer`; a team member may set `inactive` and set it back. Each night the lifecycle stage of every customer is recalculated from the last booking, order or payment: `active` within 90 days, `at_risk` from 90 to 180 days, `lost` after 180 days; a customer added in the last 30 days with none yet is `new`.
4. Marketing reaches a contact only with recorded consent (`consent`) and no unsubscribe (`email_opt_out`). Consent given on a public form is pending until the person confirms it from a confirmation email (double opt-in); only confirmed consent counts. `do_not_contact` stops every automated message on every channel at once, with no exception; on SMS and WhatsApp only the single confirmation of the opt-out is sent. The outcome of the person's own action is shown on screen and kept in the customer portal: the booking page confirms the booking, and invoices and receipts are in the portal. Each change is recorded on the timeline.
5. The timeline of a contact shows, in time order, every event other features record against the contact and every message to and from the contact on every channel (`messages`, f-048; team inbox email, f-018). Timeline events are never edited; a note is added, never changed.
6. Each feature that links a table to `contacts` registers the link, so that merging and erasure reach every row.
7. Owner, Manager and Admin see and edit every contact. Staff open only the contacts of their own bookings and of leads assigned to them, and add notes to those. Customers see their own contact details in the portal (f-025).
8. Two contacts of one person are merged by an Owner or a Manager: every linked row moves to the kept contact, the timelines join, and the other contact is removed. The merge keeps the strictest privacy choice: `do_not_contact` and `email_opt_out` are true if either contact has them true, and both consent records are kept with their dates and sources.
9. A contact is deleted only by the Owner and only when no booking, order, invoice or payment links to it; any other person leaves through erasure (f-009).
10. Import takes a CSV file with column mapping and matches as in rule 2. The importer states whether marketing consent is held for the list; without it, imported contacts have no marketing consent. Export of contacts as CSV is for the Owner and Manager and is recorded in the audit trail.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-016\scope.md` > Leads

Lines 36 to 37. f-016 rules on leads

~~~~
11. A lead is one enquiry of one contact, created with its contact by an enquiry, a lead capture (f-020) or Add as lead; it moves through the fixed stages `new_enquiry`, `responded`, `meeting_booked`, `proposal_quote`, `won`, `lost_not_fit` and `stalled`. Stages are not customisable; tags are. A lead also carries its sales value, expected close date, company and lost reason, and sales are followed on this one board (f-017, decision 30).
12. Team members move a lead's stage, assign it, set its next action and date, and archive it; every move is recorded on the contact's timeline and counted in the stage movement figure (f-005).
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\features\mb-1-fda-f-016-a\scope.md` > Rules

Lines 15 to 19. The Front Desk adaptation: no segments, no marketing

~~~~
1. Mybizz-FDA has no segments, because it sends no marketing (Hard Rule 1); f-016 rules 13 and 14 do not apply.
2. The front desk moves lead stages itself: `responded` when the first reply is sent, `meeting_booked` when a meeting is booked (f-031), and `stalled` after the final follow-up (f-021.1). Team members also move stages, as f-016 rule 12 sets out.
3. A contact needs an email address or a telephone number; a contact reached only by WhatsApp or SMS is matched by telephone (f-016 rule 2).
4. The contact's company is the `company` text column, since Mybizz-FDA has no f-017 companies.
5. Every other rule of f-016 applies to Mybizz-FDA unchanged, including `do_not_contact` (Hard Rule 4); notes are timeline events, which are never edited (Hard Rule 5).
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-016\specification.md` > 2. Server functions

Lines 60 to 73. f-016 server functions, roles, errors

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_contacts` | Owner, Manager, Admin | Search, status, segment, page | Contacts | `not_allowed` |
| `get_contact` | Owner, Manager, Admin; Staff for rule 7 | `contact_id` | The contact with its totals | `not_allowed`, `not_found` |
| `save_contact` | Owner, Manager, Admin | Fields | The contact | `not_allowed`, `field_invalid`, `email_in_use` |
| `set_do_not_contact` | Owner, Manager, Admin | `contact_id`, `on` | — | `not_allowed` |
| `get_timeline` | As `get_contact` | `contact_id`, `before` | Events and messages | `not_allowed` |
| `add_note` | As `get_contact` | `contact_id`, `body` | — | `not_allowed`, `empty` |
| `merge_contacts` | Owner, Manager | `keep_id`, `remove_id` | Task id | `not_allowed`, `same_contact`, `two_accounts` |
| `delete_contact` | Owner | `contact_id` | — | `not_allowed`, `has_records` |
| `import_contacts` | Owner, Manager, Admin | File, mapping, `marketing_consent` | Task id | `not_allowed`, `file_invalid`, `imports_paused` |
| `export_contacts` | Owner, Manager, fresh second factor | Contact ids or segment | Download link | `not_allowed`, `fresh_second_factor_needed` |
| `list_leads` | Owner, Manager, Admin; Staff their own | Stage, assignee | Leads | `not_allowed` |
| `move_lead_stage`, `assign_lead`, `set_next_action`, `archive_lead` | Owner, Manager, Admin; Staff their own | `lead_id` and the value | — | `not_allowed`, `stage_invalid` |
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-026\scope.md` > Rules

Lines 28 to 38. f-026 rules on policies and acknowledgement

~~~~
1. The client's policies are its own. Mybizz suggests clauses; the client decides. A policy is optional, and no policy has to be published before the instance goes live.
2. The Owner or a Manager creates a policy by naming it, or by choosing one of the product's standard policies: the Privacy Policy and the Terms and Conditions in every product, the Cookie Policy in every product with the cookie banner (f-026.4), and the policies each product adds (for example the Returns Policy and the Delivery Policy of Mybizz-Ecom).
3. Clauses are picked from Mybizz's suggested clauses, each pick copied into the client's policy, or written by the client. Every clause can be edited, switched off, reordered or deleted.
4. Mybizz's suggested clauses are read-only to the client, exist in the five languages, and are updated by Mybizz releases; an update never changes a clause already copied into a client's policy. When a value a suggestion fills changes after its policy is published, the Owner and Managers are alerted to review the policy.
5. When a feature that sets cookies is switched on, the Clause Builder suggests the matching Cookie Policy clause; the client decides whether to add it.
6. Publishing a policy raises its version by one, shows the published text on its public page at once, and keeps a copy of that exact text for the life of the client's data. Editing a published policy changes nothing public until it is published again.
7. Every published policy has its own public page, linked from the footer of every public page; only published policies are linked anywhere.

### f-026.2 Legal acknowledgement

8. During onboarding the Owner switches on the acknowledgement that the business alone is responsible for its policies and its legal obligations, on a screen that also states what Mybizz holds about the business in its management application (f-012) and that the business's operational data stays in its own instance. The acknowledgement is recorded once, with the Owner and the time, in the instance and in Mgmt, and is never reversed.
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-026\specification.md` > 1.2 Publishing and the public pages (f-026.1)

Lines 25 to 27. f-026 publishing and the public page

~~~~
1. `publish_policy(policy_id)` (Owner, Manager) renders the active clauses, in order, as HTML; raises `version` by one; stores the HTML in `published_html` with `published_at`; and writes the same HTML to the client's private bucket at `legal/{policy_key or slug}/v{version}.html` (f-008). The write to the bucket and the row update succeed together, or the publish is refused with `storage_failed`.
2. `PolicyPage` shows one published policy at `/legal/{slug}` from `published_html`, with its version date. `unpublish_policy` takes the page and every link to it down; its kept copies stay.
3. The public footer (f-027) and every acceptance box and form link show only published policies, through `get_published_policies()`.
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-026\specification.md` > 1.3 Legal acknowledgement (f-026.2)

Lines 33 to 34. f-026 legal acknowledgement

~~~~
1. The onboarding step `legal` (f-003) shows the acknowledgement text, the data governance statement (what Mybizz holds about the business in its management application, f-012, and that the business's operational data stays in its own instance) and one switch. `acknowledge_legal()` (Owner) sets `business_profile.legal_ack_accepted`, `legal_ack_accepted_at`, `data_governance_ack_accepted` and `data_governance_ack_accepted_at` (f-004) once, writes the audit row (f-001) and pushes `legal_acknowledged` with the time to Mgmt (f-012). A second call is refused with `already_acknowledged`.
2. Settings → Legal acknowledgement shows the record, read-only (f-004 tab `legal_ack`).
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-026\specification.md` > 2. Server functions

Lines 70 to 83. f-026 server functions, roles, errors

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_policies` | Owner, Manager | — | Policies and status | — |
| `create_policy` | Owner, Manager | `policy_key`, `name` | Row | `exists`, `invalid` |
| `get_policy_editor` | Owner, Manager | `policy_id` | Clauses, suggestions | `not_found` |
| `add_suggested_clause`, `save_clause`, `set_clause_active`, `reorder_clauses`, `delete_clause` | Owner, Manager | Clause fields | Clause | `not_found`, `invalid` |
| `publish_policy`, `unpublish_policy` | Owner, Manager | `policy_id` | Version | `not_found`, `empty_policy`, `storage_failed` |
| `delete_policy` | Owner, Manager | `policy_id` | — | `published` (unpublish first) |
| `acknowledge_legal` | Owner | — | — | `already_acknowledged` |
| `get_published_policies`, `get_policy_page` | Anyone | Slug | Policy HTML | `not_found` |
| `acceptance_box` | Anyone | — | Box text and links, or none | — |
| `record_cookie_choice` | Anyone | `consent_id`, `choice`, `version` | — | `invalid`, `rate_limited` |
| `get_pending_acceptance`, `accept_pending` | Customer | — | Versions to accept | — |
| `get_legal_acknowledgement` | Owner, Manager | — | `legal_ack_accepted_at`, `data_governance_ack_accepted_at` | `not_allowed` |
~~~~

### 9. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 1.2 Tabs

Lines 32 to 32. Who sees the legal_ack tab of Settings

~~~~
| `legal_ack` | Legal acknowledgement (view) | f-026.2 | Owner | ✔ | ✔ | ✔ | ✔ |
~~~~

### 10. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Setting up

Lines 19 to 19. UF-02

~~~~
| UF-02 Set up the business (CF-2) | Owner | Wizard at first sign-in: language, business profile, AI helper, tone, services, lead rules, team and calendars, channels, storage, approval, follow-up, legal, website code, contact import; optional steps can be skipped and resumed (40) | The instance is live |
~~~~

### 11. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Setting up

Lines 21 to 21. UF-04

~~~~
| UF-04 Change settings | Owner, Manager | Settings, one tab for each subject: profile, colours, language, email, channels, booking, legal pages (07, 08, 16, 17) | Saved and audited |
~~~~

### 12. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Enquiry to booking

Lines 31 to 31. UF-13

~~~~
| UF-13 Book a time (CF-1) | Visitor | Follow the link in the reply, choose service and time, accept the terms, confirm (19) | One booking, confirmation email, follow-up stops |
~~~~

### 13. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Day to day

Lines 40 to 40. UF-20

~~~~
| UF-20 Work with contacts | Team | List, open a contact and its timeline, move a lead on, import, merge (12 to 14) | Records are current |
~~~~
