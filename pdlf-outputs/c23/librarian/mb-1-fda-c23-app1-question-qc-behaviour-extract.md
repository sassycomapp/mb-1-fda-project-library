---
title: "mb-1-fda-c23-app1-question-qc-behaviour-extract"
doc-id: "mb-5ab3975b"
updated: "2026-12-31"
type: record
aliases: ["mb-5ab3975b"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC inspection, Step 23 task 1, app1: (2) f-049 list_items and the action queue badge; (3) f-003 setup in progress, open steps after completion, Return to setup, get_wizard; (4) f-026 get_published_policies and footer links

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-049\specification.md` > 1.3 The action queue (f-049.2)

Lines 60 to 63. What the queue lists, urgent badge, visibility by role

~~~~
4. The queue (`ActionQueueForm`; Mybizz-FDA's home screen, a dashboard tile elsewhere) lists open items by priority, then age, with Approve, Edit and send, Reject, Dismiss (with an optional note) and Snooze (1 hour, tomorrow morning or a chosen time). A snoozed item returns at `snoozed_until`.
5. The hourly task `escalate_items` raises `approve_reply` items open for more than 24 hours to high priority and emails every Owner once per item (f-018 system email). Every time a reply waits for approval, a notice email (f-018 system email) goes at once to the person assigned, else `front_desk_assignee`, else every Owner. It is never delayed or bundled, holds only a link, with no enquiry text or customer detail; the notice of an urgent enquiry counts as it.
6. `urgent_enquiry` notifies the lead's assignee, else `front_desk_assignee` (f-004), and every Owner, by the queue badge and by email.
7. Visibility (rule 8): Owners and Managers see every item; Admin and Staff see `approve_reply`, `urgent_enquiry` and `new_question` items assigned to them or to no one, and `booking_changed` items assigned to them.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-049\specification.md` > 2. Server functions

Lines 65 to 70. list_items inputs and result

~~~~
## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `give_pledge` | Owner | Mode | — | `already_given` |
| `list_items` | Team members | Filters | Items within the role | — |
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-049\screens.md` > 4. Actions

Lines 60 to 62. What list_items returns to the form

~~~~
| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load, filter, refresh | `form_show`, `dd_kind_change`, `btn_refresh_click` | `list_items` | Open items by priority then age |
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 4. Actions

Lines 66 to 75. AdminLayout calls no function for a badge count; Return to setup action

~~~~
### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_palette`, `get_public_header`, `get_my_account` | The saved palette, the device's light or dark mode, the role's links only and the user's tooltip setting are applied |
| Choose a navigation link | `nav_<name>_click` | none | The page opens |
| Dashboard | `ibtn_dashboard_click` | none | The dashboard opens and remembers this page for its Return button |
| My account | `mnu_account_click` | none | `settings.AccountForm` opens |
| Sign out | `mnu_signout_click` | none (`anvil.users.logout`) | The sign-in page opens |
| Return to setup | `mnu_setup_click` | none | `onboarding.WizardForm` opens |
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > AdminLayout

Lines 17 to 17. Return to setup shows only to an Owner while setup is in progress

~~~~
The links are the areas of the product, in this order, each shown only where the product has the area and the role may use it. "Return to setup" shows only to an Owner while setup is in progress. `get_my_account` is a function of f-001 and is wired with the f-001 sign-in ticket.
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements

Lines 54 to 54. The Return to setup menu row

~~~~
| `mnu_setup` | `MenuItem` | Menu row “Return to setup”, only for an Owner while setup is in progress | — | — | `nav.account.menu.complete_setup.tooltip` |
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 1.2 The wizard (f-003.2)

Lines 27 to 33. What sets setup in progress and completed, step states, after completion

~~~~
1. New client creates one `onboarding_steps` row, `state` `open`, for each step of the product in 1.4, and sets `business_profile.onboarding_status` to `in_progress`.
2. While `onboarding_status` is `in_progress`, every Owner sign-in opens the wizard at the first step not `done` or `skipped`. Other team members see a page saying setup is under way.
3. Each step shows its title, a short text, its help video and an action: a form shown in the wizard, or a button that opens the Settings tab with "Return to setup" (rule 11).
4. "Done" calls `complete_step`, which runs the owning feature's check. A check that passes sets the step `done`; one that fails returns the feature's message and the step stays `open`.
5. "Skip" is offered only on a step marked skippable in 1.4; it sets the step `skipped`. A skipped step stays in the progress list and can be completed later.
6. When every required step is `done`, `complete_step` sets `onboarding_status` to `completed` and `onboarding_completed_at`, pushes `onboarding_completed` to Mgmt, in the platform applications starts f-019 `load_ready_made`, f-022 `first_website_text` and f-015 `load_sample_set`, and opens the finish screen of 1.4.
7. After completion, Settings → Setup shows the steps with their states; an Owner may reopen any step that is not fixed (rule 12).
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 1.3 Going live

Lines 37 to 39. Going live follows onboarding_status

~~~~
1. While `onboarding_status` is `in_progress`, every public page answers with a holding page in the application's language, and every channel, booking and order entry point refuses the public with "This business is getting ready".
2. A signed-in Owner's own tests go through (for example `mb-1-fda`'s test enquiry).
3. On completion every entry point opens at once.
~~~~

### 9. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 1.4 Steps

Lines 43 to 65. Which steps are required and which skippable

~~~~
The order of the table is the order of the wizard. R: required. S: skippable. Empty: the product has no such step.

| Key | Step | Feature | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|---|
| `language` | App language | f-006 | R | R | R | R |
| `business_profile` | Business profile | f-004 | R | R | R | R |
| `tone` | Tone of voice and signature | f-043 | R | | | |
| `services` | Services, "from" prices and qualifying questions | f-043 | R | | | |
| `lead_rules` | Lead rules: qualified, urgent, politely declined | f-048 | R | | | |
| `team` | Team members and their calendars | f-031 | S | | | |
| `channels` | Channel connections | f-018.1, f-044, f-046, f-047 | R | | | |
| `storage` | Storage check | f-008 | R | | | |
| `approval` | Approval policy and the one-to-one pledge | f-049 | R | R | R | R |
| `follow_up` | Follow-up rules | f-021.1 | R | | | |
| `palette` | Brand palette | f-003.3, f-010 | | S | S | S |
| `tax_country` | Tax country and system currency | f-034 | | R | R | R |
| `sells_to` | Who the shop sells to | f-037 | | | | R |
| `legal` | Legal acknowledgement; the Clause Builder is offered, and no policy has to be published | f-026.2 | R | R | R | R |
| `payment_gateway` | Payment gateway | f-003.3, f-032 | | R | R | R |
| `domain` | Email for the client's domain: forwarding or domain mailboxes | f-003.3, f-018.1, f-018.3 | | R | R | R |
| `website_code` | Lead capture line for the client's website | f-020.1 | S | | | |
| `contact_import` | Import existing contacts | f-016 | S | S | S | S |
| `ai_line` | AI key and monthly spending ceiling | f-022.2 | R | | | |
~~~~

### 10. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 2. Server functions

Lines 99 to 101. get_wizard, complete_step, skip_step

~~~~
| `get_wizard` | Owner | — | Steps of the product with states, the current step | `not_allowed` |
| `complete_step` | Owner | `key`, the step's values where shown in the wizard | New state | `not_allowed`, `unknown_step`, `check_failed` with the feature's message, `step_fixed` |
| `skip_step` | Owner | `key` | — | `not_allowed`, `not_skippable` |
~~~~

### 11. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 2. Server functions

Lines 111 to 111. is_live is decided by onboarding_status

~~~~
| `is_live()` | Every public page, channel, booking and order entry point | True when `onboarding_status` is `completed` |
~~~~

### 12. `C:\dev\project-library-global\shared-features\shared-f-003\scope.md` > The wizard (f-003.2)

Lines 36 to 40. Rules on done, skipped, Return to setup and completion

~~~~
9. A step is done when its feature's check passes, or skipped where the table allows a skip. Each step saves when it is done; an Owner who leaves returns to the first step not done.
10. Every step has a help video and a tooltip (f-006). The wizard shows its progress throughout and allows going back to any earlier step.
11. A step that sets a Settings value opens that Settings tab, which shows "Return to setup" until the wizard is complete.
12. Values that are fixed once confirmed (f-034's tax country and currency, f-026's acknowledgement) are confirmed in their step and never changed afterwards.
13. The wizard is complete when every required step of the product is done. Then the instance goes live: its public pages, channels, bookings and orders open to the public. Before that, the public sees a holding page and only the Owner's own tests reach a channel.
~~~~

### 13. `C:\dev\project-library-global\shared-features\shared-f-004\scope.md` > The Settings hub

Lines 27 to 27. Return to setup on a Settings tab

~~~~
5. While setup is in progress, a tab opened from the setup wizard shows "Return to setup" (f-003 rule 11).
~~~~

### 14. `C:\dev\project-library-global\shared-features\shared-f-026\specification.md` > 1.2 Publishing and the public pages (f-026.1)

Lines 27 to 27. Public footer shows only published policies

~~~~
3. The public footer (f-027) and every acceptance box and form link show only published policies, through `get_published_policies()`.
~~~~

### 15. `C:\dev\project-library-global\shared-features\shared-f-026\specification.md` > 2. Server functions

Lines 68 to 85. Section 2 whole, with get_published_policies

~~~~
## 2. Server functions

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

Server-only: `record_acceptance`, `record_notice` (agreement points and forms), `pending_acceptance` (f-025), `register_standard_policy` (a product feature, at start-up).
~~~~

### 16. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 618 to 623. get_published_policies scope and returns

~~~~
  get_published_policies:
    module: server_code/server_policies/policies.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    returns: [kind, title]
    changes: Slug
~~~~

### 17. `C:\dev\project-library-global\shared-features\shared-f-027\specification.md` > 1.4 Header and footer

Lines 40 to 40. Footer content

~~~~
2. The footer shows the business's address, phone, email and social links (f-004), the links of f-026 `get_published_policies()`, the Cookie settings link (f-026), the map when `business_profile.google_maps_embed_url` is set, and the referral badge when `referral_badge_on` is true (f-013), and the line "Report abuse: abuse@mybizz.live", which the client cannot remove (`adr-fair-use-limits`). On the Home page the referral pop-up shows once per page load when `referral_popup_on` is true, with nothing stored on the visitor's device (f-013 specification 1.7).
~~~~

### 18. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > CustomerLayout

Lines 143 to 143. Footer before f-026 is built

~~~~
`get_published_policies` is a function of f-026 and is wired with the f-026 ticket that builds it; until then the footer shows no policy link.
~~~~

### 19. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > CustomerLayout

Lines 173 to 185. Footer link data, action and empty state

~~~~
| `lnk_policy` | `policies` | title and address of each published policy |
| `text_contact` | `business_profile` | `contact_email`, `phone`, address columns |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_palette`, `get_public_header`, `get_published_policies` | Palette and footer links appear |
| Open a policy | `lnk_policy_click` | none | `public_pages.PolicyForm` opens |

### 5. Empty State

No empty state: with no published policy the footer shows no policy link.
~~~~

## Conflicts

- `C:\dev\project-library-global\shared-features\shared-f-026\specification.md` > 2. Server functions and `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`: get_published_policies: the specification row (shared with get_policy_page) gives input Slug, result Policy HTML, error not_found; the access matrix gives returns [kind, title] and changes: Slug

## No source

- Which statuses list_items returns when no filter is given, stated for the function itself (only the queue and the form action say open items; snoozed items return at snoozed_until) Looked in: f-049 specification, screens, scope, tests, schema; mb-1-fda design-doc.md and ticket 26
- Which items the action queue badge counts and which server function supplies badge_count (f-010 screens line 36, saved in the qc-data extract, says only the number of waiting items) Looked in: grep badge: all shared-features specification, screens and scope files; mb-1-fda design-doc.md, architecture reference, DESIGN.md, ticket 26
- Whether a step can still be open after setup is completed Looked in: f-003 specification, scope, screens, tests; f-003 schema line on onboarding_status
- Which server function tells AdminLayout that setup is in progress Looked in: grep onboarding_status and get_wizard: all shared-features; f-001 specification get_my_account result; f-004 specification get_public_header result
