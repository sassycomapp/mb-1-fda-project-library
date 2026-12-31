---
title: "mb-1-fda-c23-app1-question-qc-data-extract"
doc-id: "mb-330cc217"
updated: "2026-12-31"
type: record
aliases: ["mb-330cc217"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC inspection, Step 23 task 1, app1: (1) component name prefix table; (3) schema tables business_profile, action_queue, onboarding_steps, policies; (4) access matrix for the admin menu forms and list_items, get_wizard, get_my_account; (5) f-001 rows ibm_row, dlg_confirm and phrase key users.row.menu

## Passages

### 1. `C:\dev\project-library-global\specifications-global\spec-nomenclature.md` > 1.6 Anvil application code

Lines 112 to 189. The whole component name prefix table and its rules

~~~~
**Components:** every component's Python name starts with its type's prefix, followed by its purpose in lowercase with underscores, for example `btn_save` or `txt_email`.

Theme components (`m3-custom-theme`):

| Component | Prefix |
|---|---|
| Avatar | `av_` |
| AvatarMenu | `avm_` |
| Badge | `bdg_` |
| BottomSheet | `bsh_` |
| Button | `btn_` |
| ButtonGroup | `bgrp_` |
| ButtonMenu | `bmenu_` |
| Card | `card_` |
| CardContentContainer | `cc_` |
| Carousel | `car_` |
| Checkbox | `cb_` |
| Chip | `chip_` |
| CircularProgressIndicator | `cpi_` |
| DatePicker | `dp_` |
| Dialog | `dlg_` |
| Divider | `div_` |
| DropdownMenu | `dd_` |
| FabMenu | `fabm_` |
| FileLoader | `fu_` |
| FloatingActionButton | `fab_` |
| Heading | `hdg_` |
| IconButton | `ibtn_` |
| IconButtonMenu | `ibm_` |
| InteractiveCard | `icard_` |
| LinearProgressIndicator | `lpi_` |
| Link | `lnk_` |
| ListItem | `li_` |
| LoadingIndicator | `load_` |
| MenuItem | `mnu_` |
| NavigationBar | `navbar_` |
| NavigationLink | `nav_` |
| PaneLayout | `pane_` |
| RadioButton | `rb_` |
| RadioGroupPanel | `rg_` |
| SearchBar | `srch_` |
| SidesheetContent | `side_` |
| Slider | `sld_` |
| SplitButton | `split_` |
| Switch | `sw_` |
| Tabs | `tabs_` |
| Text | `text_` |
| TextArea | `txt_` |
| TextBox | `txt_` |
| TimePicker | `tp_` |
| ToggleIconButton | `tib_` |
| Toolbar | `tbar_` |
| TopAppBar | `appbar_` |

A decorative IconButton, with no click event, takes `ico_` instead of `ibtn_`, for example `ico_empty_vault`.

Anvil standard components, used only where `approved_components` in `ts-config.yaml` lists them:

| Component | Prefix |
|---|---|
| ColumnPanel | `col_` |
| FlowPanel | `flow_` |
| LinearPanel | `lin_` |
| GridPanel | `grid_` |
| DataGrid | `dg_` |
| DataRowPanel | `drp_` |
| RepeatingPanel | `rp_` |
| Image | `img_` |
| Spacer | `sp_` |
| Timer | `tmr_` |
| Plot | `plot_` |
| RichText | `rt_` |

Rules:

1. Only the components [[[default:specifications-global/spec-ui-standards|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) allows are used. `Label` is banned; the theme's `Text` replaces it.
2. An event handler is named `<component name>_<event>`, with the event exactly as the theme's inventory names it, for example `btn_save_click`, `txt_email_pressed_enter` or `dd_status_change`. The handler is a method of the form, wired with `@handle("<component name>", "<event>")`.
3. A component added to the theme takes its prefix in this table in the same change that adds it.
~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\application-schema.md` > `business_profile`

Lines 125 to 192. business_profile, all columns

~~~~
## `business_profile`

**Part:** common

**Feature:** f-004

| Column | Type | Notes |
|---|---|---|
| `business_name` | string |  |
| `description` | string |  |
| `tagline` | string |  |
| `logo` | media | Admin area and invoices |
| `business_logo` | media | Public website |
| `contact_email` | string |  |
| `phone` | string |  |
| `website_url` | string |  |
| `address_line_1` | string |  |
| `address_line_2` | string |  |
| `city` | string |  |
| `country` | string |  |
| `postal_code` | string |  |
| `timezone` | string | IANA time zone, e.g. `Europe/London` |
| `system_currency` | string | ISO 4217; set at onboarding; fixed once confirmed (f-034) |
| `app_language` | string | `en` / `fr` / `de` / `es` / `it`; default `en`; set in the setup wizard's `language` step (f-006) |
| `trade` | string | The client's trade, chosen at registration; selects the sample data set (f-003, f-015) |
| `entity_type` | string | `individual` / `business` |
| `social_facebook` | string |  |
| `social_instagram` | string |  |
| `social_x` | string |  |
| `social_linkedin` | string |  |
| `accreditations` | string |  |
| `google_maps_embed_url` | string | Map on Contact and in the footer; empty hides the map (f-027) |
| `services_video_url` | string | Services page video; empty hides the section (f-029) |
| `palette` | string | `default` / `professional_blue` / `warm_coral` / `calm_teal` / `sophisticated_purple` / `sky_blue` / `forest_green` / `desert_rose`; default `professional_blue` (f-010) |
| `palette_updated_at` | datetime | (f-010) |
| `homepage_template` | string | The homepage layout; its values are set by the product's layouts feature (`mb-3-cs` f-058, `mb-2-subs` f-053, `mb-4-ecom` f-069) (f-027) |
| `blog_list_view` | string | `tiled` / `list` (f-030) |
| `enable_comments` | bool | Blog comments on or off (f-030) |
| `tax_country` | string | ISO 3166-1 alpha-2; confirmed once at onboarding (f-034) |
| `home_tax_registered` | string | `yes` / `no`; whether the business is tax-registered in `tax_country`; answered at onboarding (`stripe-config` section 7.4) |
| `rate_source` | string | `hmrc_monthly` / `boc_daily` / `ecb_daily`; from `tax_country`, fixed (f-034) |
| `rate_timing` | string | From `tax_country`, fixed (f-034) |
| `storefront_currency_mode` | string | `system` / `single` / `region` (f-034) |
| `storefront_currency` | string | For `single`: the nominated currency (f-034) |
| `storefront_rounding` | string | Commercial rounding rule (f-034) |
| `storefront_margin_percent` | number | Commercial margin on conversion; default `0` (f-034) |
| `tax_label` | string | e.g. `VAT`, `GST`, `Sales Tax` (f-033) |
| `tax_registration_number` | string | Shown on invoices when set (f-033) |
| `default_payment_terms_days` | number | Default for new invoices; `0` = due on receipt (f-032) |
| `onboarding_status` | string | `in_progress` / `completed` (f-003) |
| `onboarding_completed_at` | datetime | (f-003) |
| `referral_banner_in_emails` | bool | The referral kit's email banner is added to the client's campaign emails, sequences and broadcasts (f-013); default False |
| `referral_badge_on` | bool | The referral kit's badge shows in the public website's footer (f-013); default False |
| `referral_popup_on` | bool | The referral kit's pop-up shows on the public website (f-013); default False |
| `legal_ack_accepted` | bool | Recorded once, cannot be reversed (f-026.2) |
| `legal_ack_accepted_at` | datetime | (f-026.2) |
| `one_to_one_pledge_at` | datetime | The Owner's one-to-one pledge (f-049) |
| `one_to_one_pledge_by` | link → users | (f-049) |
| `data_governance_ack_accepted` | bool | Recorded once, cannot be reversed (f-026.2) |
| `data_governance_ack_accepted_at` | datetime | (f-026.2) |
| `audience` | string | (f-043) |
| `tone` | string | `warm` / `formal` / `concise` / `technical` (f-043) |
| `signature` | string | (f-043) |
| `prohibited_claims` | simpleObject | List of strings (f-043) |
| `lead_rules` | simpleObject | Qualified, urgent and decline rules (f-048) |
| `created_at` | datetime |  |
| `updated_at` | datetime |  |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\application-schema.md` > `action_queue`

Lines 1059 to 1083. action_queue status column and values

~~~~
## `action_queue`

**Part:** common

**Feature:** f-049

| Column | Type | Notes |
|---|---|---|
| `item_type` | string | `approve_reply` / `urgent_enquiry` / `new_question` / `ai_error` / `ai_ceiling_reached` / `send_failed` / `channel_disconnected` / `webhook_refused` / `template_paused` / `number_quality` / `device_stale` / `voice_note_failed` / `booking_changed` / `backup_failed` (specification 1.3 step 3) |
| `dedupe_key` | string | One open item per type and key |
| `detail` | string |  |
| `priority` | string | `high` / `normal` |
| `title` | string |  |
| `contact_id` | link → contacts |  |
| `lead_id` | link → leads |  |
| `message_id` | link → messages |  |
| `assigned_to_id` | link → users |  |
| `status` | string | `open` / `snoozed` / `done` / `dismissed` |
| `snoozed_until` | datetime |  |
| `closed_by_id` | link → users | Empty when closed by the system |
| `close_note` | string | Dismiss note or rejection reason |
| `escalated_at` | datetime |  |
| `closed_at` | datetime |  |
| `created_at` | datetime |  |
| `updated_at` | datetime |  |
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\application-schema.md` > `onboarding_steps`

Lines 110 to 123. onboarding_steps columns and state values

~~~~
## `onboarding_steps`

**Part:** common

**Feature:** f-003

| Column | Type | Notes |
|---|---|---|
| `key` | string | Unique; a key of specification 1.4 |
| `state` | string | `open` / `done` / `skipped` |
| `completed_at` | datetime |  |
| `completed_by` | link → users |  |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\application-schema.md` > `policies`

Lines 634 to 652. policies name and slug

~~~~
## `policies`

**Part:** common

**Feature:** f-026

| Column | Type | Notes |
|---|---|---|
| `policy_key` | string | `privacy` / `terms` / `cookies` / a product's own key (`returns`, `delivery`) / `custom`; unique except `custom` |
| `name` | string | Shown as the page title |
| `slug` | string | Unique; the page address `/legal/{slug}` |
| `version` | number | `0` until first published; raised by one at each publish |
| `published_html` | string | The text of the published version, shown on the public page |
| `published_at` | datetime |  |
| `values_hash` | string | SHA-256 of the placeholder values at the last publish (specification 1.2 step 5) |
| `is_published` | bool | The page and its links show |
| `created_at` | datetime |  |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > AdminLayout

Lines 17 to 17. Which admin links show

~~~~
The links are the areas of the product, in this order, each shown only where the product has the area and the role may use it. "Return to setup" shows only to an Owner while setup is in progress. `get_my_account` is a function of f-001 and is wired with the f-001 sign-in ticket.
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements

Lines 31 to 47. AdminLayout layout component and the twelve links

~~~~
| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `layout_shell` | `m3.Layouts.NavigationDrawerLayout` | A drawer holds more than the 3 to 7 places a navigation rail is meant for | — | — | — |
| `text_business_name` | `Text` in slot `app_bar_title` | Plain text in the app bar; a `Heading` would compete with the page title | body-large | — | — |
| `img_logo` | `Image` (standard) | The theme has no component that shows a stored picture | — | — | — |
| `nav_queue` | `NavigationLink` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected`; its `badge_count` shows the number of waiting items | — | — | `nav.queue.link.tooltip` |
| `nav_dashboard` | `NavigationLink` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.dashboard.link.tooltip` |
| `nav_inbox` | `NavigationLink` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.inbox.link.tooltip` |
| `nav_contacts` | `NavigationLink` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.contacts.link.tooltip` |
| `nav_leads` | `NavigationLink` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.leads.link.tooltip` |
| `nav_calendar` | `NavigationLink` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.calendar.link.tooltip` |
| `nav_services` | `NavigationLink` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.services.link.tooltip` |
| `nav_knowledge` | `NavigationLink` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.knowledge.link.tooltip` |
| `nav_policies` | `NavigationLink` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.policies.link.tooltip` |
| `nav_analytics` | `NavigationLink` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.analytics.link.tooltip` |
| `nav_settings` | `NavigationLink` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.settings.link.tooltip` |
| `nav_help` | `NavigationLink` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.help.link.tooltip` |
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1479 to 1509. Role scopes of the forms

~~~~
forms:
  auth.LoginForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  auth.SetPasswordForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  settings.AccountForm: {Owner: own, Manager: own, Admin: own, Staff: own, Customer: none, SignedOut: none}
  settings.UsersForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.AuditForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.VaultForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  onboarding.WizardForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  dashboard.DashboardForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
  analytics.AnalyticsForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  help.HelpForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
  settings.SettingsForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  storage.ExitForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  privacy.DataRequestsForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  billing.PlanForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  crm.ContactListForm: {Owner: all, Manager: all, Admin: all, Staff: none, Customer: none, SignedOut: none}
  crm.ContactForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  crm.ImportForm: {Owner: all, Manager: all, Admin: all, Staff: none, Customer: none, SignedOut: none}
  crm.LeadsForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  policies.PolicyListForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  policies.PolicyEditorForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  public_pages.PolicyForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  bookings.CalendarForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  services.ServicesForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  bookings.AvailabilityForm: {Owner: all, Manager: all, Admin: own, Staff: own, Customer: none, SignedOut: none}
  bookings.PublicBookingForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  bookings.ManageBookingForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  knowledge.KnowledgeForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
  inbox.InboxForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  inbox.ThreadForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}
  queue.ActionQueueForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 48 to 53. get_my_account roles

~~~~
  get_my_account:
    module: server_code/server_auth/users.py
    scope: {Owner: own, Manager: own, Admin: own, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    returns: [full_name, phone, language, tooltips_on, preferences, role, is_practitioner, photo, specialisations, meeting_link]
    changes: "\u2014"
~~~~

### 10. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 138 to 143. get_wizard roles

~~~~
  get_wizard:
    module: server_code/server_onboarding/wizard.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: Steps of the product with states, the current step
~~~~

### 11. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 924 to 929. list_items roles

~~~~
  list_items:
    module: server_code/server_pipeline/approval.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
    step_up: false
    changes: Filters
    returns: Items within the role
~~~~

### 12. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 2. Elements

Lines 227 to 228. Head of the element table

~~~~
| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
~~~~

### 13. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 2. Elements

Lines 233 to 233. Element row ibm_row

~~~~
| `ibm_row` | `IconButtonMenu` | Several actions of a row without a button for each | — | — | `users.row.menu.tooltip` |
~~~~

### 14. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 2. Elements

Lines 245 to 245. Element row dlg_confirm

~~~~
| `dlg_confirm` | `Dialog` | Confirms a change that ends access | — | — | — |
~~~~

### 15. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 7. Text

Lines 305 to 306. Phrase keys users.row.menu.tooltip and users.row.menu

~~~~
| `users.row.menu.tooltip` | Actions for this person. |
| `users.row.menu` | Actions |
~~~~

## Conflicts

- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-architecture-reference.md` > 9. Navigation and `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements: The architecture reference gives NavigationRailLayout on wide screens with eight links (including Bookings and Follow-ups); f-010 screens gives NavigationDrawerLayout with twelve links

## No source

- A statement of which form each of the twelve admin links opens; the form rows given from the access matrix are matched to the links by name only Looked in: f-010 screens AdminLayout; grep of f-010, UI Standards and mb-1-fda docs-local for nav_ names and the form names
