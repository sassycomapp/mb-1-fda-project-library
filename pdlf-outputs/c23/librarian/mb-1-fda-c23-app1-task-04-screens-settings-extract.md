---
title: "mb-1-fda-c23-app1-task-04-screens-settings-extract"
doc-id: "mb-8450e103"
updated: "2027-01-01"
type: record
aliases: ["mb-8450e103"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 04: the screen requirements of f-004 (SettingsForm, BusinessProfileTab) and f-002 (VaultForm)

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-004\screens.md` > shared-f-004 — Screens

Lines 9 to 269. f-004, two forms

~~~~
# shared-f-004 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## SettingsForm

Each tab holds the form its feature owns; the Setup tab opens `onboarding.WizardForm`. Only the tabs the product has are returned.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.SettingsForm` |
| Purpose | The one Settings page: a tab for each subject the user may change |
| Screen type and width | Settings, 1000px |
| Layout | `layouts.AdminLayout` |
| Route | `/settings`, with the tab named in the address |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `tabs_settings` | `Tabs` (secondary) | One subject in view at a time; the theme's own tab component (f-004 specification 1.1). Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `settings.tabs.tooltip` |
| `col_tab` | `ColumnPanel` (standard) | Holds the chosen tab's form; the theme has no container component | — | mobile | — |
| `btn_return_setup` | `Button` (outlined) | Outlined: “Return to setup” ranks below the main action (shown only during setup) | — | — | `settings.return_setup.button.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_settings_tabs` | The product's tabs the role may see, in the order of f-004 specification 1.2 |
| Choose a tab | `tabs_settings_change` | none | That feature's form loads |
| Return to setup | `btn_return_setup_click` | none | `onboarding.WizardForm` opens |

### 5. Empty State

No empty state: a role that may open Settings always has tabs.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `settings.title` | Settings |
| `settings.tabs.tooltip` | Choose what to change. |
| `settings.tab.business_profile` | Business profile |
| `settings.tab.palette` | Brand palette |
| `settings.tab.hours` | Hours |
| `settings.tab.system_currency` | System currency |
| `settings.tab.storefront_currency` | Storefront currency |
| `settings.tab.legal_ack` | Legal acknowledgement |
| `settings.tab.payment_gateways` | Payment gateways |
| `settings.tab.invoicing` | Invoicing |
| `settings.tab.memberships` | Memberships |
| `settings.tab.stock_locations` | Stock locations |
| `settings.tab.selling` | Selling |
| `settings.tab.gift_cards` | Gift cards |
| `settings.tab.shipping` | Shipping |
| `settings.tab.users` | Users and permissions |
| `settings.tab.email` | Email |
| `settings.tab.domain` | Domain |
| `settings.tab.channels` | Channels and embeds |
| `settings.tab.webchat` | Webchat |
| `settings.tab.approval` | Approval and follow-up |
| `settings.tab.voice` | Voice |
| `settings.tab.ai` | AI key and spending |
| `settings.tab.theme` | Theme |
| `settings.tab.feature_switches` | Feature switches |
| `settings.tab.legal_pages` | Legal pages |
| `settings.tab.data` | Data |
| `settings.tab.plan_billing` | Plan and billing |
| `settings.tab.vault` | Vault |
| `settings.tab.setup` | Setup |
| `settings.return_setup.button.tooltip` | Go back to the setup steps. |
| `settings.return_setup.button` | Return to setup |
| `help.process.settings` | Find your way around Settings |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.settings` | `settings_overview` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The hub of changing settings |
| UF-05 | The way to the Vault |

## BusinessProfileTab

Required fields: business name, contact email, phone, country and time zone (scope rule 9).

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.BusinessProfileTab` |
| Purpose | Who the business is: name, contacts, address, time zone, language and logos |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `business_profile` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_identity` | `Card` with `CardContentContainer` | Keeps everything about “Business” together as one subject | — | — | — |
| `hdg_identity` | `Heading` | Names the “Business” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_name` | `TextBox` (outlined) | One line for “Business name”, with the label and `error` state built in | — | — | `profile.name.tooltip` |
| `txt_tagline` | `TextBox` (outlined) | One line for “Tagline”, with the label and `error` state built in | — | — | `profile.tagline.tooltip` |
| `txt_description` | `TextArea` (outlined) | “Description” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `profile.description.tooltip` |
| `dd_entity` | `DropdownMenu` (outlined) | “Business type”: one of two fixed values, picked in one field without taking screen space | — | — | `profile.entity.tooltip` |
| `txt_accreditations` | `TextBox` (outlined) | One line for “Accreditations”, with the label and `error` state built in | — | — | `profile.accreditations.tooltip` |
| `card_contact` | `Card` with `CardContentContainer` | Keeps everything about “Contact and address” together as one subject | — | — | — |
| `hdg_contact` | `Heading` | Names the “Contact and address” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_email` | `TextBox` (outlined) | One line for “Contact email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `profile.email.tooltip` |
| `txt_phone` | `TextBox` (outlined) | One line for “Phone”, with the label and `error` state built in; `type` tel gives the number keyboard | — | — | `profile.phone.tooltip` |
| `txt_website` | `TextBox` (outlined) | One line for “Website”, with the label and `error` state built in | — | — | `profile.website.tooltip` |
| `txt_address_1` | `TextBox` (outlined) | One line for “Address line 1”, with the label and `error` state built in | — | — | `profile.address1.tooltip` |
| `txt_address_2` | `TextBox` (outlined) | One line for “Address line 2”, with the label and `error` state built in | — | — | `profile.address2.tooltip` |
| `txt_city` | `TextBox` (outlined) | One line for “Town or city”, with the label and `error` state built in | — | — | `profile.city.tooltip` |
| `txt_postal` | `TextBox` (outlined) | One line for “Postcode”, with the label and `error` state built in | — | — | `profile.postal.tooltip` |
| `dd_country` | `DropdownMenu` (outlined) | “Country”: a fixed list of ISO countries, picked in one field without taking screen space | — | — | `profile.country.tooltip` |
| `dd_timezone` | `DropdownMenu` (outlined) | “Time zone”: a fixed list of IANA zones, picked in one field without taking screen space | — | — | `profile.timezone.tooltip` |
| `dd_language` | `DropdownMenu` (outlined) | “Business language”: one of the offered languages, picked in one field without taking screen space | — | — | `profile.language.tooltip` |
| `card_social` | `Card` with `CardContentContainer` | Keeps everything about “Social links” together as one subject | — | — | — |
| `hdg_social` | `Heading` | Names the “Social links” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_facebook` | `TextBox` (outlined) | One line for “Facebook”, with the label and `error` state built in | — | — | `profile.facebook.tooltip` |
| `txt_instagram` | `TextBox` (outlined) | One line for “Instagram”, with the label and `error` state built in | — | — | `profile.instagram.tooltip` |
| `txt_x` | `TextBox` (outlined) | One line for “X”, with the label and `error` state built in | — | — | `profile.x.tooltip` |
| `txt_linkedin` | `TextBox` (outlined) | One line for “LinkedIn”, with the label and `error` state built in | — | — | `profile.linkedin.tooltip` |
| `card_logos` | `Card` with `CardContentContainer` | Keeps everything about “Logos” together as one subject | — | — | — |
| `hdg_logos` | `Heading` | Names the “Logos” panel, as `Card` has no title of its own | title-medium | — | — |
| `img_logo` | `Image` (standard) | Shows the stored logo; the theme has no picture component | — | — | — |
| `fu_logo` | `FileLoader` | “Admin and documents logo” opens the device's file chooser | — | — | `profile.logo.tooltip` |
| `img_business_logo` | `Image` (standard) | Shows the stored logo | — | — | — |
| `fu_business_logo` | `FileLoader` | “Public website logo” opens the device's file chooser | — | — | `profile.business_logo.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| text and choice fields | `business_profile` | `business_name`, `tagline`, `description`, `entity_type`, `accreditations`, `contact_email`, `phone`, `website_url`, `address_line_1`, `address_line_2`, `city`, `postal_code`, `country`, `timezone`, `app_language`, `social_facebook`, `social_instagram`, `social_x`, `social_linkedin` |
| `img_logo`, `img_business_logo` | `business_profile` | `logo`, `business_logo` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_business_profile`, `get_offered_languages` | Fields filled; required fields marked |
| Save | `btn_save_click` | `update_business_profile`, `set_app_language` | Saved, or the message on each refused field |
| Upload a logo | `fu_logo_change`, `fu_business_logo_change` | `upload_logo` | The new logo shows, or why the file is refused |

### 5. Empty State

No empty state: the profile is one record, shown with empty fields until filled.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `profile.identity.title` | Business |
| `profile.name.tooltip` | The name your customers see. |
| `profile.name.label` | Business name |
| `profile.tagline.tooltip` | A short line about your business. |
| `profile.tagline.label` | Tagline |
| `profile.description.tooltip` | What your business does. |
| `profile.description.label` | Description |
| `profile.entity.tooltip` | Whether you trade as yourself or as a business. |
| `profile.entity.label` | Business type |
| `profile.accreditations.tooltip` | Memberships and qualifications to show. |
| `profile.accreditations.label` | Accreditations |
| `profile.contact.title` | Contact and address |
| `profile.email.tooltip` | Where customers can write to you. |
| `profile.email.label` | Contact email |
| `profile.phone.tooltip` | Your business phone, with country code. |
| `profile.phone.label` | Phone |
| `profile.website.tooltip` | The address of your website. |
| `profile.website.label` | Website |
| `profile.address1.tooltip` | First line of your address. |
| `profile.address1.label` | Address line 1 |
| `profile.address2.tooltip` | Second line, if you need one. |
| `profile.address2.label` | Address line 2 |
| `profile.city.tooltip` | Your town or city. |
| `profile.city.label` | Town or city |
| `profile.postal.tooltip` | Your postcode. |
| `profile.postal.label` | Postcode |
| `profile.country.tooltip` | The country your business is in. |
| `profile.country.label` | Country |
| `profile.timezone.tooltip` | Times of bookings and messages use this zone. |
| `profile.timezone.label` | Time zone |
| `profile.language.tooltip` | The language of your public pages and customer emails. |
| `profile.language.label` | Business language |
| `profile.social.title` | Social links |
| `profile.facebook.tooltip` | Your Facebook page address. |
| `profile.facebook.label` | Facebook |
| `profile.instagram.tooltip` | Your Instagram address. |
| `profile.instagram.label` | Instagram |
| `profile.x.tooltip` | Your X address. |
| `profile.x.label` | X |
| `profile.linkedin.tooltip` | Your LinkedIn address. |
| `profile.linkedin.label` | LinkedIn |
| `profile.logos.title` | Logos |
| `profile.logo.tooltip` | PNG, JPEG or WebP, up to 2 MB. |
| `profile.logo.label` | Admin and documents logo |
| `profile.business_logo.tooltip` | PNG, JPEG or WebP, up to 2 MB. |
| `profile.business_logo.label` | Public website logo |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `entity.individual` | Individual |
| `entity.business` | Business |
| `profile.saved.message` | Saved. |
| `profile.required.error` | This field is needed. |
| `profile.name.error` | Use 2 to 100 characters. |
| `profile.email.error` | Enter a full email address. |
| `profile.phone.error` | Start with + and the country code. |
| `profile.file_type.error` | Choose a PNG, JPEG or WebP picture. |
| `profile.file_size.error` | The file is larger than 2 MB. |
| `help.process.business_profile` | Fill in your business profile |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.business_profile` | `settings_business_profile` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-02 | The wizard's business profile step uses these fields |
| UF-04 | The profile tab |
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-002\screens.md` > shared-f-002 — Screens

Lines 9 to 157. f-002, one form

~~~~
# shared-f-002 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## VaultForm

The icon of the "Set" state takes `theme:status-success` and that of "Not set" `theme:status-pending`.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.VaultForm` |
| Purpose | The Owner keeps the business's keys for outside services, behind a second code |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `vault` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `text_intro` | `Text` | Says what the Vault is | body-medium | — | — |
| `card_enrol` | `Card` with `CardContentContainer` | Keeps everything about “Set up your Vault code” together as one subject | — | — | — |
| `hdg_enrol` | `Heading` | Names the “Set up your Vault code” panel, as `Card` has no title of its own | title-medium | — | — |
| `img_qr` | `Image` (standard) | The theme has no picture component | — | — | — |
| `txt_code` | `TextBox` (outlined) | One line for “6-digit Vault code”, with the label and `error` state built in | — | — | `vault.code.tooltip` |
| `btn_confirm_enrol` | `Button` (filled) | Filled: “Confirm code” is the main action while setting up the code | — | — | `vault.enrol.confirm.button.tooltip` |
| `btn_open` | `Button` (filled) | Filled: “Open Vault” is the main action while the Vault is closed | — | — | `vault.open.button.tooltip` |
| `btn_reset` | `Button` (text) | Text button: “Lost your authenticator?” is a side action, kept quiet | — | — | `vault.reset.button.tooltip` |
| `btn_close` | `Button` (outlined) | Outlined: “Close Vault” ranks below the main action while open | — | — | `vault.close.button.tooltip` |
| `dg_entries` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `text_state` | `Text` with icon | A short state with a word and an icon; `icon_color` carries the status colour, which `Chip` has no property for | body-medium | — | — |
| `ibm_row` | `IconButtonMenu` | Row actions | — | — | `vault.row.menu.tooltip` |
| `mnu_set` | `MenuItem` | Menu row “Enter key” acts on its own row only | — | — | `vault.row.set.tooltip` |
| `mnu_delete` | `MenuItem` | Menu row “Delete” acts on its own row only | — | — | `vault.row.delete.tooltip` |
| `dlg_value` | `Dialog`, modal form 480px | Keeps the list in view | — | — | — |
| `txt_value` | `TextBox` (outlined) | `hide_text` hides the value | — | — | `vault.value.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog` | Confirms a deletion and names what stops working | — | — | — |
| `text_message` | `Text` | Error or state, with an icon | body-medium | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| entry rows | `vault` | `name`, `feature`, `updated_at`, `updated_by`, `entered_by`; never `value` |
| enrolled, locked, open | `vault_codes` | `enrolled_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `vault_status` | The set-up, closed or open view; a fresh sign-in is asked first where needed |
| Start setting up | `form_show` | `vault_start_enrolment` | The QR picture shows |
| Confirm code | `btn_confirm_enrol_click` | `vault_confirm_enrolment` | The Vault opens |
| Open | `btn_open_click` | `vault_open`, `vault_list` | Entries show, or the code is refused |
| Store a key | `btn_save_click` | `vault_save` | Stored; the field is cleared |
| Delete a key | `mnu_delete_click` | `vault_delete` | Removed after confirmation |
| Close | `btn_close_click`, `form_hide` | `vault_close` | Closed |
| Reset code | `btn_reset_click` | `vault_request_code_reset` | An email is sent |
| Open the reset link | `form_show` | `vault_complete_code_reset` | The code is cleared; set up again |
| Enter or replace a key | `mnu_set_click` | none | The dialog opens for that key |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:key` |
| Heading | `vault.empty.heading` |
| Body text | `vault.empty.body` |
| Primary action | `btn_close` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | none |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `vault.intro.body` | Keys for your outside services are kept here, encrypted. A saved key is never shown again. |
| `vault.enrol.title` | Set up your Vault code |
| `vault.enrol.qr.label` | Scan this with your authenticator app |
| `vault.code.tooltip` | The code your authenticator shows for the Vault. |
| `vault.code.label` | 6-digit Vault code |
| `vault.enrol.confirm.button.tooltip` | Finish setting up your code. |
| `vault.enrol.confirm.button` | Confirm code |
| `vault.open.button.tooltip` | Open for five minutes. |
| `vault.open.button` | Open Vault |
| `vault.reset.button.tooltip` | Get an email to set a new Vault code. |
| `vault.reset.button` | Lost your authenticator? |
| `vault.close.button.tooltip` | Close it now. |
| `vault.close.button` | Close Vault |
| `vault.grid.name.column` | Key |
| `vault.grid.state.column` | State |
| `vault.grid.feature.column` | Used for |
| `vault.grid.updated.column` | Last changed |
| `vault.grid.by.column` | Changed by |
| `vault.state.set` | Set |
| `vault.state.empty` | Not set |
| `vault.row.menu.tooltip` | Enter or delete this key. |
| `vault.row.menu` | Actions |
| `vault.row.set.tooltip` | Enter a new value. |
| `vault.row.set` | Enter key |
| `vault.row.replace` | Replace key |
| `vault.row.delete.tooltip` | Remove this key. |
| `vault.row.delete` | Delete |
| `vault.value.dialog.title` | Enter key |
| `vault.value.tooltip` | Paste the key. It is hidden. |
| `vault.value.label` | Value |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `vault.empty.heading` | No keys to enter |
| `vault.empty.body` | Nothing in your setup needs a key yet. |
| `vault.code.error` | That code was not accepted. |
| `vault.locked.message` | Locked for 15 minutes after five wrong codes. |
| `vault.closed.message` | The Vault closed. Open it again. |
| `vault.reset.sent.message` | Check your email. The link lasts 10 minutes. |
| `vault.reset.link.error` | This link has expired or was used. |
| `vault.value.refused.error` | This key was not accepted by the service. |
| `vault.delete.body` | Delete this key? {feature} stops working until you enter a new one. |
| `common.delete.button` | Delete |
| `help.process.vault_setup` | Set up and open the Vault |
| `help.process.vault_key` | Store a key |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.vault_setup` | `vault_open` |
| `help.process.vault_key` | `vault_store_key` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-05 | The whole of storing a key |
~~~~
