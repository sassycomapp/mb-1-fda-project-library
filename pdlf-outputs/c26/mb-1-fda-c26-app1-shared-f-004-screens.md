---
title: "shared-f-004-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-fbfd6e84"
type: record
aliases: ["mb-fbfd6e84"]
---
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
| `tabs_settings` | `Tabs` (secondary) | One subject in view at a time; the theme's own tab component (f-004 specification 1.1). Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property. Where the tabs are wider than the window, the row scrolls | — | — | `settings.tabs.tooltip` |
| `col_tab` | `ColumnPanel` (standard) | Holds the chosen tab's form; the theme has no container component | — | mobile | — |
| `btn_return_setup` | `Button` (outlined) | Outlined: “Return to setup” ranks below the main action (shown only during setup) | — | — | `settings.return_setup.button.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_settings_tabs` | The product's tabs the role may see, in the order of f-004 specification 1.2. The tab named in the address opens, otherwise the first one. `btn_return_setup` shows to an Owner while `onboarding_status` is `in_progress`, as in `layouts.AdminLayout` |
| Choose a tab | `tabs_settings_change` | none | That feature's form loads, and the address names the tab |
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

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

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
| `txt_website` | `TextBox` (outlined) | One line for “Website”, with the label and `error` state built in; `type` url gives the keyboard for web addresses | — | — | `profile.website.tooltip` |
| `txt_address_1` | `TextBox` (outlined) | One line for “Address line 1”, with the label and `error` state built in | — | — | `profile.address1.tooltip` |
| `txt_address_2` | `TextBox` (outlined) | One line for “Address line 2”, with the label and `error` state built in | — | — | `profile.address2.tooltip` |
| `txt_city` | `TextBox` (outlined) | One line for “Town or city”, with the label and `error` state built in | — | — | `profile.city.tooltip` |
| `txt_postal` | `TextBox` (outlined) | One line for “Postcode”, with the label and `error` state built in | — | — | `profile.postal.tooltip` |
| `dd_country` | `DropdownMenu` (outlined) | “Country”: a fixed list of ISO countries, picked in one field without taking screen space | — | — | `profile.country.tooltip` |
| `dd_timezone` | `DropdownMenu` (outlined) | “Time zone”: a fixed list of IANA zones, picked in one field without taking screen space | — | — | `profile.timezone.tooltip` |
| `dd_language` | `DropdownMenu` (outlined) | “Business language”: one of the offered languages, picked in one field without taking screen space | — | — | `profile.language.tooltip` |
| `card_social` | `Card` with `CardContentContainer` | Keeps everything about “Social links” together as one subject | — | — | — |
| `hdg_social` | `Heading` | Names the “Social links” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_facebook` | `TextBox` (outlined) | One line for “Facebook”, with the label and `error` state built in; `type` url gives the keyboard for web addresses | — | — | `profile.facebook.tooltip` |
| `txt_instagram` | `TextBox` (outlined) | One line for “Instagram”, with the label and `error` state built in; `type` url gives the keyboard for web addresses | — | — | `profile.instagram.tooltip` |
| `txt_x` | `TextBox` (outlined) | One line for “X”, with the label and `error` state built in; `type` url gives the keyboard for web addresses | — | — | `profile.x.tooltip` |
| `txt_linkedin` | `TextBox` (outlined) | One line for “LinkedIn”, with the label and `error` state built in; `type` url gives the keyboard for web addresses | — | — | `profile.linkedin.tooltip` |
| `card_logos` | `Card` with `CardContentContainer` | Keeps everything about “Logos” together as one subject | — | — | — |
| `hdg_logos` | `Heading` | Names the “Logos” panel, as `Card` has no title of its own | title-medium | — | — |
| `img_logo` | `Image` (standard), `alt_text` `profile.logo.label` | Shows the stored logo; the theme has no picture component | — | — | — |
| `fu_logo` | `FileLoader`, `file_types` `image/png, image/jpeg, image/webp` | “Admin and documents logo” opens the device's file chooser | — | — | `profile.logo.tooltip` |
| `img_business_logo` | `Image` (standard), `alt_text` `profile.business_logo.label` | Shows the stored logo | — | — | — |
| `fu_business_logo` | `FileLoader`, `file_types` `image/png, image/jpeg, image/webp` | “Public website logo” opens the device's file chooser | — | — | `profile.business_logo.tooltip` |
| `text_logo_support` | `Text` | Says the kinds and the size of picture, also while tooltips are off | body-small | — | — |
| `text_logo_error` | `Text` with icon `mi:error`, `live` True | Says why a picture was refused; hidden until then | body-small | — | — |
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

Errors of this form:

- `field_invalid` shows on the field it names: an empty required field `profile.required.error`, the name `profile.name.error`, the contact email `profile.email.error`, the phone `profile.phone.error`, the website and the social links `profile.link.error`, any other field `common.field.invalid.error`. The first field with an error takes the focus.
- On `dd_language`: `language_not_offered` `common.field.invalid.error`.
- In `text_logo_error`: `file_type` `profile.file_type.error`, `file_too_large` `profile.file_size.error`.
- After a save a `Snackbar` shows `profile.saved.message`.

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
| `profile.file_size.error` | The file is larger than 2 MB. Choose a smaller one. |
| `help.process.business_profile` | Fill in your business profile |
| `profile.logos.support` | PNG, JPEG or WebP, up to 2 MB each. The first logo shows in this application and on documents, the second on public pages. |
| `profile.link.error` | Enter the full address, starting with https://. |
| `common.field.invalid.error` | This value was not accepted. Check it and try again. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.business_profile` | `settings_business_profile` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-02 | The wizard's business profile step uses these fields |
| UF-04 | The profile tab |
