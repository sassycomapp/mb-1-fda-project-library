---
title: "mb-1-fda-c23-app1-task-04-data-settings-extract"
doc-id: "mb-89f18b60"
updated: "2027-01-01"
type: record
aliases: ["mb-89f18b60"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 04: the columns SettingsForm, BusinessProfileTab and VaultForm show and the access matrix for them

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\application-schema.md` > Mybizz-FDA — Application Schema

Lines 76 to 109. vault and vault_codes

~~~~
## `vault`

**Part:** common

**Feature:** f-002

| Column | Type | Notes |
|---|---|---|
| `name` | string | Unique; a registered name (below) |
| `value` | string | Encrypted |
| `feature` | string | The feature that registered the name, e.g. `f-032` |
| `entered_by` | string | `owner` or `instance` |
| `created_at` | datetime |  |
| `updated_at` | datetime | Starts the one-year age of an `owner` entry |
| `updated_by` | link → users | Empty when `entered_by` is `instance` |
| `age_warned_at` | datetime | Last age warning sent; empty when none |

## `vault_codes`

**Part:** common

**Feature:** f-002

| Column | Type | Notes |
|---|---|---|
| `user` | link → users | Unique; an Owner |
| `secret` | string | The authenticator's base32 secret, encrypted |
| `enrolled_at` | datetime |  |
| `last_step` | number | Time step of the last accepted code; a code of that step or earlier is refused |
| `reset_token_hash` | string | SHA-256 of the pending reset link's token; empty when none |
| `reset_expires_at` | datetime | 10 minutes after the reset email |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\application-schema.md` > `business_profile`

Lines 125 to 192. business_profile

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

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 78 to 137. Vault functions

~~~~
  vault_status:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: Enrolled or not; locked until; open until
  vault_start_enrolment:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: "\u2014"
    returns: otpauth:// address
  vault_confirm_enrolment:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: code
    returns: "\u2014"
  vault_open:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: code
    returns: "\u2014"
  vault_close:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "\u2014"
  vault_list:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    returns: [name, saved_at, age]
    changes: "\u2014"
  vault_save:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: name, value
    returns: "\u2014"
  vault_delete:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: name
    returns: "\u2014"
  vault_request_code_reset:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: "\u2014"
    returns: "\u2014"
  vault_complete_code_reset:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: token
    returns: "\u2014"
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 168 to 191. Settings tabs, business profile, logo

~~~~
  get_settings_tabs:
    module: server_code/server_settings/settings.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: The visible tabs of 1.2
  get_business_profile:
    module: server_code/server_settings/settings.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: The fields of rule 8
  update_business_profile:
    module: server_code/server_settings/settings.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: Changed fields of rule 8
    returns: "\u2014"
  upload_logo:
    module: server_code/server_settings/settings.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: which (logo / business_logo), file
    returns: "\u2014"
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 246 to 257. Languages

~~~~
  get_offered_languages:
    module: server_code/server_shared/language.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    returns: [code, name]
    changes: "\u2014"
  set_app_language:
    module: server_code/server_shared/language.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: language
    returns: "\u2014"
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1485 to 1485. VaultForm

~~~~
  settings.VaultForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1490 to 1490. SettingsForm

~~~~
  settings.SettingsForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1517 to 1518. AssistButton, BusinessProfileTab

~~~~
  components.AssistButton: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
  settings.BusinessProfileTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1537 to 1553. Settings tabs by role

~~~~
settings_tabs:
  business_profile: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  palette: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  hours: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  legal_ack: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  users: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  email: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  channels: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  webchat: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  approval: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  voice: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  ai: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  legal_pages: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  data: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  plan_billing: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  vault: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  setup: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
~~~~
