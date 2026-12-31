---
title: "mb-1-fda-c23-app1-task-04-rules-f-004-extract"
doc-id: "mb-11a259ff"
updated: "2027-01-01"
type: record
aliases: ["mb-11a259ff"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 04: what f-004 asks of SettingsForm and BusinessProfileTab (rules, tabs, errors, languages, AI assist, Return to setup)

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-004\scope.md` > Rules

Lines 23 to 35. Settings hub and business profile rules

~~~~
1. Settings is one form with one tab per subject. Each tab belongs to the feature named beside it in the tab table of `specification.md`, which holds the tab's fields, checks and actions.
2. Each product shows the tabs the tab table gives it, in the table's order.
3. A tab is shown only to the roles the table names, and every read and save is checked again on the server (f-001 rule 5). Admin, Staff and Customers have no Settings.
4. Every save writes one audit row with each changed field's value before and after (f-001); a credential is never shown or saved in a tab (f-002 rule 4).
5. While setup is in progress, a tab opened from the setup wizard shows "Return to setup" (f-003 rule 11).
6. A value fixed at setup (f-003 rule 12) is shown read-only.
7. The Feature switches tab turns off a whole area the business does not use (marketing, blog, blog comments); a switched-off area leaves the menu and the public site, and its data is kept.

### The business profile

8. The business profile holds the business's name, description, tagline, logos, contact details, address, time zone, business language (f-006), entity type, social links and accreditations.
9. The business name (2 to 100 characters), contact email (a valid address), phone (E.164), country (ISO 3166-1) and time zone (an IANA zone) are required; the setup wizard's `business_profile` step is done when they are set (f-003).
10. A logo is a PNG, JPEG or WebP file of at most 2 MB.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-004\scope.md` > Limits

Lines 46 to 47. Demo read-only; what f-004 provides

~~~~
- In a demo app the business profile is read-only (f-014 rule 7).
- Every tab other than Business profile and Feature switches is its feature's own screen; f-004 provides only the hub around it.
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 1.1 Opening Settings

Lines 17 to 19. Opening Settings and its tabs

~~~~
1. Settings opens from the menu for an Owner or Manager; other roles do not see the menu item.
2. `get_settings_tabs` returns the product's tabs the user's role may see, in the order of 1.2. The form shows them with the theme's Tabs and opens the first, or the tab named in the address (for example from the setup wizard).
3. Each tab loads its own feature's screen and calls that feature's functions.
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 1.2 Tabs

Lines 23 to 54. Tabs, order, roles and products

~~~~
The order of the table is the order of the tabs. ✔: the product has the tab.

| Key | Tab | Feature | Roles | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|---|---|
| `business_profile` | Business profile | f-004 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `palette` | Brand palette | f-010 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `hours` | Hours | f-031 | Owner, Manager | ✔ | ✔ | ✔ | |
| `system_currency` | System currency (view) | f-034 | Owner | | ✔ | ✔ | ✔ |
| `storefront_currency` | Storefront currency | f-034 | Owner, Manager | | ✔ | ✔ | ✔ |
| `legal_ack` | Legal acknowledgement (view) | f-026.2 | Owner | ✔ | ✔ | ✔ | ✔ |
| `payment_gateways` | Payment gateways | f-032 | Owner | | ✔ | ✔ | ✔ |
| `invoicing` | Invoicing | f-032 | Owner | | ✔ | ✔ | ✔ |
| `memberships` | Memberships | f-050, f-051 | Owner, Manager | | ✔ | | |
| `stock_locations` | Stock locations | f-039 | Owner, Manager | | ✔ | ✔ | ✔ |
| `selling` | Selling | f-040 | Owner, Manager | | ✔ | ✔ | ✔ |
| `gift_cards` | Gift cards | `mb-4-ecom` f-067 | Owner, Manager | | | | ✔ |
| `shipping` | Shipping | f-042 | Owner | | ✔ | | ✔ |
| `users` | Users and permissions | f-001 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `email` | Email | f-018 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `domain` | Domain | f-018 | Owner | | ✔ | ✔ | ✔ |
| `channels` | Channels and embeds | f-020.1, f-046, f-047 | Owner | ✔ | ✔ | ✔ | ✔ |
| `webchat` | Webchat | f-044 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `approval` | Approval and follow-up | f-049, f-021.1, f-048 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `voice` | Voice | f-045 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `ai` | AI key and spending | f-022.2 | Owner | ✔ | | | |
| `theme` | Theme | f-027 | Owner, Manager | | ✔ | ✔ | ✔ |
| `feature_switches` | Feature switches | f-004 | Owner | | ✔ | ✔ | ✔ |
| `legal_pages` | Legal pages | f-026.1 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `data` | Data | f-008 | Owner | ✔ | ✔ | ✔ | ✔ |
| `plan_billing` | Plan and billing | f-013 | Owner | ✔ | ✔ | ✔ | ✔ |
| `vault` | Vault | f-002 | Owner | ✔ | ✔ | ✔ | ✔ |
| `setup` | Setup | f-003 | Owner | ✔ | ✔ | ✔ | ✔ |
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 1.3 Business profile tab

Lines 58 to 61. Business profile tab behaviour

~~~~
1. The tab shows the fields of rule 8, with the required fields of rule 9 marked.
2. `update_business_profile` checks each field (rules 9 and 10), saves only the fields this tab owns, writes the audit row, and returns each refused field with its message. A changed `business_name` is pushed to Mgmt as `business_name_changed` with the new name (f-012).
3. A logo is stored in Anvil Media in `business_profile`; the public website uses `business_logo`, the admin area and documents use `logo`.
4. The check `business_profile_complete` is registered for the setup wizard's `business_profile` step (f-003).
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 2. Server functions

Lines 79 to 82. Server functions and errors of the two forms

~~~~
| `get_settings_tabs` | Owner, Manager | — | The visible tabs of 1.2 | `not_allowed` |
| `get_business_profile` | Owner, Manager | — | The fields of rule 8 | `not_allowed` |
| `update_business_profile` | Owner, Manager | Changed fields of rule 8 | — | `not_allowed`, `field_invalid` with the field and message, `demo_read_only` |
| `upload_logo` | Owner, Manager | `which` (`logo` / `business_logo`), file | — | `not_allowed`, `file_type`, `file_too_large`, `demo_read_only` |
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 2. Server functions

Lines 92 to 92. The bio assist is registered on the Business profile tab

~~~~
| `register_assist("bio", …)` (f-022) | At start-up | Registers the profile and bio writer on the Business profile tab ([[[default:shared-features/shared-f-022/specification]]](C:/dev/project-library-global/shared-features/shared-f-022/specification.md) 1.2) |
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > shared-f-004 — Specification

Lines 112 to 120. Security and languages

~~~~
- **Role scope:** as the Roles column of 1.2 and section 2.
- **Fresh second factor:** none in the hub; a tab's feature asks for one where its rules need it (for example f-032's gateway change).
- **Audited:** every save, as `setting_changed`, with before and after.
- **Level 3 controls:** the payment gateway, invoicing, users and Vault tabs follow their features.
- **Uploads:** logos are checked by type from the file's content, not its name, and never served as SVG.

## 6. Text and languages

Every tab name, field label, tooltip, help video and message of f-004 exists in English, French, German, Spanish and Italian, in the user's language. The business name, description and tagline are the client's own text and are not translated.
~~~~

### 9. `C:\dev\project-library-global\shared-features\shared-f-022\specification.md` > 1.2 The AI helper and assists

Lines 25 to 27. Where the AI helper button sits and how a draft is inserted

~~~~
1. `register_assist(key, feature, label, host_pages, inputs, prompt_template, output_check, save_target)` is called by each feature at start-up. The assists and their features are: `bio` (f-004), `service_description` (f-031), `faq` (f-043), `quote_text` (f-017), `blog_draft` and `social_captions` (f-030), `email_reply` (f-018 team inbox, f-048), `invoice_message` (f-032), `terms_explained` (f-026), `customer_sentiment` (f-016), `booking_insights` and `availability_insights` (f-031), `website_text` (f-027, f-028), `product_description` (f-038).
2. The helper button sits on each page in an assist's `host_pages`; the panel opens over the page with that page's assist chosen, and lists the other assists as in 1.5 step 3.
3. `run_assist(key, inputs, context_ids)` composes the prompt from the template, the page's context and the inputs, calls `ai_request` with `audience` `team`, checks the output, and returns it; the user then edits it and chooses insert, replace, append, copy or cancel. `save_target` names the field an insert fills; nothing is saved until the host page saves.
~~~~

### 10. `C:\dev\project-library-global\shared-features\shared-f-022\scope.md` > f-022.1 On Mybizz's keys

Lines 63 to 63. One helper button on every page with an assist

~~~~
7. The AI helper is one button on every page where an assist applies. It opens a floating panel over the page, with the assist that fits the page already chosen; the result can be edited, copied, inserted or discarded.
~~~~

### 11. `C:\dev\project-library-global\shared-features\shared-f-022\scope.md` > The AI helper (f-022.3 to f-022.7)

Lines 86 to 86. The bio writer on the business profile

~~~~
21. The assist that fits the page is chosen when the helper opens: the invoice message generator on an invoice, the bio/profile writer on the business profile.
~~~~

### 12. `C:\dev\project-library-global\shared-features\shared-f-006\specification.md` > 1.2 Changing a language

Lines 33 to 34. Changing the business language

~~~~
2. The Owner or a Manager changes the business language on the Business profile tab (f-004) with `set_app_language`; the public website and every later document and email use it. Users keep their own language.
3. Both accept only an offered language (`get_offered_languages`).
~~~~

### 13. `C:\dev\project-library-global\shared-features\shared-f-003\scope.md` > The wizard (f-003.2)

Lines 38 to 39. Return to setup and values fixed at setup

~~~~
11. A step that sets a Settings value opens that Settings tab, which shows "Return to setup" until the wizard is complete.
12. Values that are fixed once confirmed (f-034's tax country and currency, f-026's acknowledgement) are confirmed in their step and never changed afterwards.
~~~~

### 14. `C:\dev\project-library-global\shared-features\shared-f-003\screens.md` > 4. Actions

Lines 60 to 60. The wizard opens a Settings tab with Return to setup

~~~~
| Open a Settings tab | `btn_open_tab_click` | none | `settings.SettingsForm` opens at the step's tab, with "Return to setup" |
~~~~

### 15. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements

Lines 54 to 54. AdminLayout also offers Return to setup

~~~~
| `mnu_setup` | `MenuItem` | Menu row “Return to setup”, only for an Owner while setup is in progress | — | — | `nav.account.menu.complete_setup.tooltip` |
~~~~
