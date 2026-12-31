---
title: "mb-1-fda-c23-app1-task-04-data-f-004-extract"
doc-id: "mb-11da0d10"
updated: "2027-01-01"
type: record
aliases: ["mb-11da0d10"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 04: the columns BusinessProfileTab shows, the access matrix and the index rows of the two f-004 forms

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\application-schema.md` > `business_profile`

Lines 125 to 155. business_profile columns the tab shows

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
~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 168 to 191. Settings tabs, business profile and logo functions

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

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 246 to 257. Language functions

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

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1490 to 1490. SettingsForm roles

~~~~
  settings.SettingsForm: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1518 to 1518. BusinessProfileTab roles

~~~~
  settings.BusinessProfileTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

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

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Mybizz-FDA App 1: screen requirement index

Lines 27 to 28. Both forms are new, with their help videos

~~~~
| 13 | settings.SettingsForm | 07 | f-004 | [[[default:shared-features/shared-f-004/screens]]](C:/dev/project-library-global/shared-features/shared-f-004/screens.md) | new | settings_overview | yes |
| 14 | settings.BusinessProfileTab | 07 | f-004 | [[[default:shared-features/shared-f-004/screens]]](C:/dev/project-library-global/shared-features/shared-f-004/screens.md) | new | settings_business_profile | yes |
~~~~
