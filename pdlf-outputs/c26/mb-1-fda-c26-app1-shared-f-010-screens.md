---
title: "shared-f-010-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-e2818191"
type: record
aliases: ["mb-e2818191"]
---
# shared-f-010 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

Where a product has a `palette` step in its setup wizard, the wizard shows the same cards.

**Page load of every layout.** The page load of each of the four layouts runs these calls in this order:

1. `m3x_theming.apply_saved()`, so that the saved palette shows with no flash.
2. `m3x_theming.set_menu_style("standard")`.
3. `m3x_motion.set_scheme("standard")`.
4. `m3x_theming.set_palette` with the value of `get_palette`.
5. `m3x_theming.set_mode("system")`.
6. The page's `lang` attribute is set to the page's language, by the cases of the f-006 specification section 1.1:
   - `CustomerLayout`: the business language, which is `app_language` of `get_public_header`.
   - `AdminLayout`, and `BlankLayout` and `ErrorLayout` for a signed-in user: the `language` of `get_my_account`.
   - `BlankLayout`, signed out: the first two letters of the browser's language (`anvil.js.window.navigator.language`) when `get_offered_languages` lists them, otherwise the business language.
   - `ErrorLayout`, signed out: the business language.
   - A language that is no longer offered falls back to the business language, then to `en`.

A server function that another feature owns is wired with the ticket that builds it; until then the page's language is `en`.

## AdminLayout

The links are the areas of the product, in this order, each shown only where the product has the area and the role may use it. "Return to setup" shows only to an Owner while setup is in progress. `get_my_account`, `list_items` and `get_wizard` are functions of f-001, f-049 and f-003 and are wired with the tickets that build them; until then the badge and "Return to setup" stay hidden.

The roles of each link, as the access matrix gives them for the forms:

- Every team role: Action queue, Dashboard, Inbox, Leads, Calendar, Knowledge, Help.
- Owner, Manager and Admin: Contacts.
- Owner and Manager: Services, Policies, Analytics, Settings.

### 1. Form

| Item | Value |
|---|---|
| Module path | `layouts.AdminLayout` |
| Purpose | The layout of every team page: navigation, the three always-available controls and the account menu |
| Screen type and width | Layout; the page sets its own width |
| Layout | `m3.Layouts.NavigationRailLayout` |
| Route | None: a layout has no route |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `layout_shell` | `m3.Layouts.NavigationRailLayout`: `rail_style` `expressive`, `rail_adaptive` True, `navigation_rail_collapse_to` `modal_navigation_drawer`, `show_sidesheet` False, `menu_label` `nav.menu.button`, `expand_label` `nav.rail.expand.button`, `collapse_label` `nav.rail.collapse.button` | The expressive rail shows full labels on a wide window, leaves room for the content on a medium one and becomes a drawer on a phone; labels wrap and are never cut | — | — | — |
| `text_business_name` | `Text` in slot `slot_4` | Plain text in the app bar; a `Heading` would compete with the page title | body-large | — | — |
| `img_logo` | `Image` (standard) in slot `slot_4`, before the business name, `height` 40, `alt_text` empty | The theme has no component that shows a stored picture; the name beside it says the same, so a screen reader skips it | — | — | — |
| `nav_queue` | `NavigationLink`, `icon` `mi:checklist` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected`; its `badge` and `badge_count` show the number of waiting items | — | — | `nav.queue.link.tooltip` |
| `nav_dashboard` | `NavigationLink`, `icon` `mi:dashboard` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.dashboard.link.tooltip` |
| `nav_inbox` | `NavigationLink`, `icon` `mi:inbox` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.inbox.link.tooltip` |
| `nav_contacts` | `NavigationLink`, `icon` `mi:contacts` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.contacts.link.tooltip` |
| `nav_leads` | `NavigationLink`, `icon` `mi:person_search` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.leads.link.tooltip` |
| `nav_calendar` | `NavigationLink`, `icon` `mi:calendar_month` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.calendar.link.tooltip` |
| `div_setup` | `Divider` | Parts the daily work from the set-up of services and texts | — | — | — |
| `nav_services` | `NavigationLink`, `icon` `mi:design_services` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.services.link.tooltip` |
| `nav_knowledge` | `NavigationLink`, `icon` `mi:menu_book` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.knowledge.link.tooltip` |
| `nav_policies` | `NavigationLink`, `icon` `mi:policy` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.policies.link.tooltip` |
| `div_other` | `Divider` | Parts the set-up pages from analytics, settings and help | — | — | — |
| `nav_analytics` | `NavigationLink`, `icon` `mi:analytics` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.analytics.link.tooltip` |
| `nav_settings` | `NavigationLink`, `icon` `mi:settings` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.settings.link.tooltip` |
| `nav_help` | `NavigationLink`, `icon` `mi:help` | The layout's own navigation component (UI Standards section 9); marks the open page with `selected` | — | — | `nav.help.link.tooltip` |
| `tooltip_switch` | `components.TooltipSwitch` in slot `slot_2` | The always-available tooltips control (UI Standards section 12) | — | — | — |
| `help_menu` | `components.HelpMenu` in slot `slot_2` | The always-available help video control | — | — | — |
| `ibtn_dashboard` | `IconButton` in slot `slot_2`, `label` `nav.dashboard.button` | The always-available Dashboard control; an icon fits the app bar where a `Button` with words would not | — | — | `nav.dashboard.button.tooltip` |
| `avm_account` | `AvatarMenu` in slot `slot_2`, `label` `nav.account.menu` | Shows who is signed in and holds the account actions in one place; `ButtonMenu` shows no person | — | — | `nav.account.menu.tooltip` |
| `mnu_account` | `MenuItem` | Menu row “My account” | — | — | `nav.account.menu.account.tooltip` |
| `mnu_signout` | `MenuItem` | Menu row “Sign out” | — | — | `nav.account.menu.signout.tooltip` |
| `mnu_setup` | `MenuItem` | Menu row “Return to setup”, only for an Owner while setup is in progress | — | — | `nav.account.menu.complete_setup.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| `text_business_name` | `business_profile` | `business_name` |
| `img_logo` | `business_profile` | `logo` |
| `avm_account` | `users` | `full_name`, `photo` |
| palette, applied to the page | `business_profile` | `palette` |
| `tooltip_switch` | `users` | `tooltips_on` |
| `nav_queue` badge | `action_queue` | the count of the open rows within the user's role |
| `mnu_setup` | `business_profile` | `onboarding_status` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_palette`, `get_public_header`, `get_my_account`, `get_offered_languages` | The page load of every layout runs, and the user's tooltip setting is applied. The links are hidden until the role has arrived; then the role's links only show |
| Page load, waiting items | `form_show` | `list_items` with no filter | While there are open items, `nav_queue` has `badge` True and `badge_count` their number; with none, `badge` False |
| Page load, setup | `form_show` | `get_wizard`, for an Owner only | `mnu_setup` is hidden until the answer arrives and shows only while `onboarding_status` is `in_progress` |
| Choose a navigation link | `nav_<name>_click` | none | The page opens; `nav_dashboard` does the same as the Dashboard button |
| Dashboard | `ibtn_dashboard_click` | none | The dashboard opens and remembers this page for its Return button |
| My account | `mnu_account_click` | none | `settings.AccountForm` opens |
| Sign out | `mnu_signout_click` | none (`anvil.users.logout`) | The sign-in page opens |
| Return to setup | `mnu_setup_click` | none | `onboarding.WizardForm` opens |

### 5. Empty State

No empty state: the layout shows no list or record of its own.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `nav.menu.button` | Menu |
| `nav.rail.expand.button` | Expand navigation |
| `nav.rail.collapse.button` | Collapse navigation |
| `nav.queue.link.tooltip` | Open action queue. |
| `nav.queue.link` | Action queue |
| `nav.dashboard.link.tooltip` | Open dashboard. |
| `nav.dashboard.link` | Dashboard |
| `nav.inbox.link.tooltip` | Open inbox. |
| `nav.inbox.link` | Inbox |
| `nav.contacts.link.tooltip` | Open contacts. |
| `nav.contacts.link` | Contacts |
| `nav.leads.link.tooltip` | Open leads. |
| `nav.leads.link` | Leads |
| `nav.calendar.link.tooltip` | Open calendar. |
| `nav.calendar.link` | Calendar |
| `nav.services.link.tooltip` | Open services. |
| `nav.services.link` | Services |
| `nav.knowledge.link.tooltip` | Open knowledge. |
| `nav.knowledge.link` | Knowledge |
| `nav.policies.link.tooltip` | Open policies. |
| `nav.policies.link` | Policies |
| `nav.analytics.link.tooltip` | Open analytics. |
| `nav.analytics.link` | Analytics |
| `nav.settings.link.tooltip` | Open settings. |
| `nav.settings.link` | Settings |
| `nav.help.link.tooltip` | Open help. |
| `nav.help.link` | Help |
| `nav.dashboard.button.tooltip` | Open the dashboard. |
| `nav.dashboard.button` | Dashboard |
| `nav.account.menu` | Account |
| `nav.account.menu.tooltip` | Your account and sign out. |
| `nav.account.menu.account` | My account |
| `nav.account.menu.account.tooltip` | Open your own details. |
| `nav.account.menu.signout` | Sign out |
| `nav.account.menu.signout.tooltip` | Leave your account on this device. |
| `nav.account.menu.complete_setup` | Return to setup |
| `nav.account.menu.complete_setup.tooltip` | Go back to the setup steps. |

### 8. Help Videos

No process of its own, so no help video.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-01 | The frame a signed-in team member lands in |
| UF-24 | Holds the tooltips and help video controls on every page |

## CustomerLayout

`get_published_policies` is a function of f-026 and is wired with the f-026 ticket that builds it; until then the footer shows no policy link. The theme shows no drawer and no menu button while the `navigation` slot is empty.

### 1. Form

| Item | Value |
|---|---|
| Module path | `layouts.CustomerLayout` |
| Purpose | The layout of pages for the public and for customers: business name, logo, content and footer |
| Screen type and width | Layout; the page sets its own width |
| Layout | `m3.Layouts.NavigationDrawerLayout` with an empty `navigation` slot |
| Route | None: a layout has no route |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `layout_shell` | `m3.Layouts.NavigationDrawerLayout` | Every layout is built on a theme layout (UI Standards section 7) | — | — | — |
| `img_business_logo` | `Image` (standard) in slot `app_bar_title`, before the business name, `height` 40, `alt_text` empty | The theme has no component that shows a stored picture; the name beside it says the same, so a screen reader skips it | — | — | — |
| `text_business_name` | `Text` in slot `app_bar_title` | Plain text in the app bar | body-large | — | — |
| `help_menu` | `components.HelpMenu` in slot `app_bar_links` | Help videos on every page | — | — | — |
| `flow_footer` | `FlowPanel` (standard), below the layout's content area | A row of footer items; the theme has no container component. The role gives each link a 44 px touch area and its distance | footer-links | — | — |
| `rp_policies` | `RepeatingPanel` (standard) in `flow_footer` | One item for each published policy; its item template holds `lnk_policy` | — | — | — |
| `lnk_policy` | `Link` in `rp_policies` | A quiet text link suits a footer; a `Button` would compete with the page's action | — | — | `public.footer.policy.link.tooltip` |
| `text_contact` | `Text` in `flow_footer` | The business's address, shown only | body-small | — | — |
| `lnk_phone` | `Link` in `flow_footer`, `url` `tel:` and the number | A visitor on a phone calls with one tap | — | — | `public.footer.phone.link.tooltip` |
| `lnk_email` | `Link` in `flow_footer`, `url` `mailto:` and the address | Opens an email to the business | — | — | `public.footer.email.link.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| `img_business_logo` | `business_profile` | `business_logo` |
| `text_business_name` | `business_profile` | `business_name` |
| `lnk_policy` | `policies` | `name`, `slug` of each published policy |
| `text_contact` | `business_profile` | `address_line_1`, `address_line_2`, `city`, `country`, `postal_code` |
| `lnk_phone` | `business_profile` | `phone` |
| `lnk_email` | `business_profile` | `contact_email` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_palette`, `get_public_header`, `get_offered_languages`, `get_published_policies` | The page load of every layout runs, and the name, logo and footer appear; a contact detail that is not filled in shows no link |
| Open a policy | `lnk_policy_click` | none | `public_pages.PolicyForm` opens at `/legal/{slug}` |
| Call the business | `lnk_phone_click` | none (the link's `url`) | The device's phone application opens with the number |
| Write to the business | `lnk_email_click` | none (the link's `url`) | The device's email application opens with the address |

### 5. Empty State

No empty state: with no published policy the footer shows no policy link.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | all |
| SignedOut | all |

### 7. Text

| Phrase key | English text |
|---|---|
| `public.footer.policy.link.tooltip` | Read this document. |
| `public.footer.phone.link.tooltip` | Call this number. |
| `public.footer.email.link.tooltip` | Write an email. |

### 8. Help Videos

No process of its own, so no help video.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-13 | Frames the public booking page |
| UF-14 | Frames the manage-booking page |

## BlankLayout

`get_public_header`, `get_offered_languages` and `get_my_account` are wired with the tickets that build them.

### 1. Form

| Item | Value |
|---|---|
| Module path | `layouts.BlankLayout` |
| Purpose | A page with no navigation: sign-in, set-password and the setup wizard |
| Screen type and width | Layout; the page sets its own width |
| Layout | `m3.Layouts.NavigationDrawerLayout` with an empty `navigation` slot |
| Route | None: a layout has no route |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `layout_shell` | `m3.Layouts.NavigationDrawerLayout` | Every layout is built on a theme layout; only the help menu fills a slot | — | — | — |
| `help_menu` | `components.HelpMenu` in slot `app_bar_links` | Help videos on every page (UI Standards section 12) | — | — | — |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_palette`, `get_public_header`, `get_offered_languages`, and `get_my_account` only when a user is signed in | The page load of every layout runs |

### 5. Empty State

No empty state: the layout shows no data.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | all |
| SignedOut | all |

### 7. Text

The form holds no text of its own.

### 8. Help Videos

No process of its own, so no help video.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-01 | Frames sign-in |
| UF-02 | Frames the setup wizard |

## ErrorLayout

The page is opened with its cause: not found, not allowed or a failed load. `get_public_header`, `get_offered_languages` and `get_my_account` are wired with the tickets that build them.

### 1. Form

| Item | Value |
|---|---|
| Module path | `layouts.ErrorLayout` |
| Purpose | The layout of a page that cannot be shown: not found, not allowed or a failed load |
| Screen type and width | Layout; content 900px, role `width-public` |
| Layout | `m3.Layouts.NavigationDrawerLayout` with an empty `navigation` slot |
| Route | None: a layout has no route |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `layout_shell` | `m3.Layouts.NavigationDrawerLayout` | Every layout is built on a theme layout | — | — | — |
| `help_menu` | `components.HelpMenu` in slot `app_bar_links` | Help videos on every page (UI Standards section 12) | — | — | — |
| `hdg_heading` | `Heading`, `icon` `mi:error` | The page's title; the icon marks the error beside the words | headline-large | — | — |
| `text_body` | `Text`, `live` True | Says what to do next | body-medium | — | — |
| `btn_home` | `Button` (filled) | Filled: “Go to start page” is the main action | — | — | `error.page.home.button.tooltip` |
| `btn_retry` | `Button` (outlined) | Outlined: a second way on, shown only after a failed load | — | — | `common.retry.button.tooltip` |
| `btn_sign_in` | `Button` (outlined) | Outlined: shown only to a signed-out person, who may be a team member whose session has ended | — | — | `error.page.signin.button.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_palette`, `get_public_header`, `get_offered_languages`, and `get_my_account` only when a user is signed in | The page load of every layout runs. After a failed load `text_body` shows `error.page.load.body` and `btn_retry` shows. Otherwise `text_body` shows `error.page.body` to a signed-in user and `error.page.visitor.body` to a signed-out person |
| Go to start page | `btn_home_click` | none | The home screen opens for a team member; for a signed-out person the product's public start page opens, which is the booking page (`/book`) where the product has no website |
| Try again | `btn_retry_click` | none | The page that failed loads again |
| Team sign in | `btn_sign_in_click` | none | The sign-in page opens |

### 5. Empty State

No empty state: the page shows no data.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | all |
| SignedOut | all |

### 7. Text

| Phrase key | English text |
|---|---|
| `error.page.heading` | This page cannot be shown |
| `error.page.body` | It may have moved, or your account may not open it. Go back to your start page. |
| `error.page.visitor.body` | It may have moved. Go to the start page. |
| `error.page.load.body` | The page did not load. Try again. |
| `common.retry.button` | Try again |
| `common.retry.button.tooltip` | Load the page again. |
| `error.page.signin.button` | Team sign in |
| `error.page.signin.button.tooltip` | Sign in as a member of the team. |
| `error.page.home.button.tooltip` | Go to your start page. |
| `error.page.home.button` | Go to start page |

### 8. Help Videos

No process of its own, so no help video.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-01 | Where a refused or unknown address ends |

## ThemeTab

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.ThemeTab` |
| Purpose | Choose the colour palette of the whole instance, with a preview |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `palette` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `flow_palettes` | `FlowPanel` (standard) | Holds the choice of palettes; the theme has no container component | — | — | — |
| `rg_palettes` | `RadioGroupPanel` in `flow_palettes` | One choice out of eight, by pointer or keyboard, with the chosen one marked | — | — | — |
| `rp_palettes` | `RepeatingPanel` (standard) in `rg_palettes` | Repeated cards (UI Standards section 3, item 6); the role lays them side by side and wraps them | items-wrap | — | — |
| `card_palette` | `Card` with `CardContentContainer`, `palette` the card's own palette | Shows each palette in its own colours | width-grid-card | — | — |
| `rb_palette` | `RadioButton`, `text` the palette's name, `value` its code | The choice itself, and the card's title | — | — | `settings.palette.card.tooltip` |
| `col_swatch` | `ColumnPanel` (standard) | Shows the palette's main colours | palette-swatch | — | — |
| `text_palette_fit` | `Text` | Kind of business the palette suits | body-small | — | — |
| `btn_sample_filled` | `Button` (filled), `sample` True | Sample of a main button: a picture of one, out of the Tab order, with no click and no tooltip, so “Save” stays the one filled button | — | — | — |
| `btn_sample_outlined` | `Button` (outlined), `sample` True | Sample of a secondary button | — | — | — |
| `lnk_sample` | `Link`, `sample` True | Sample of a link | — | — | — |
| `hdg_sample_heading` | `Heading` | Sample of a heading (scope rule 8) | headline-small | — | — |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `settings.palette.save.button.tooltip` |
| `btn_cancel` | `Button` (outlined) | Outlined: “Cancel” is the secondary action | — | — | `settings.palette.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| `rg_palettes` | `business_profile` | `palette` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_palette` | The saved palette is the selected one |
| Choose a palette | `rg_palettes_change` | none | `m3x_theming.set_palette` previews the palette on the whole screen |
| Save | `btn_save_click` | `set_palette` | Saved and confirmed by a `Snackbar`; others see it at their next page load. A refused save shows its error in a `Snackbar`: `demo_read_only` `common.demo_read_only.error`, `not_allowed` `common.action.refused.error`, `unknown_palette` `settings.palette.unknown.error` |
| Cancel | `btn_cancel_click` | none | The saved palette is restored and selected |
| Leave the tab without Save | `form_hide` | none | The saved palette is restored |

### 5. Empty State

No empty state: the eight palettes are fixed and one is always selected.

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
| `settings.palette.card.tooltip` | Try these colours on the screen. Nothing is saved yet. |
| `palette.name.default` | Default |
| `palette.name.professional_blue` | Professional Blue |
| `palette.name.warm_coral` | Warm Coral |
| `palette.name.calm_teal` | Calm Teal |
| `palette.name.sophisticated_purple` | Sophisticated Purple |
| `palette.name.sky_blue` | Sky Blue |
| `palette.name.forest_green` | Forest Green |
| `palette.name.desert_rose` | Desert Rose |
| `palette.fit.default` | Businesses that want a plain look |
| `palette.fit.professional_blue` | Consultants, clinics, therapists |
| `palette.fit.warm_coral` | Salons, spas, lifestyle, beauty |
| `palette.fit.calm_teal` | Fitness, wellness, physiotherapy, health services |
| `palette.fit.sophisticated_purple` | Executive coaching, premium consulting, high-end services |
| `palette.fit.sky_blue` | IT support, online tutors, digital and remote services |
| `palette.fit.forest_green` | Gardeners, trades, outdoor and sustainability services, financial advisers |
| `palette.fit.desert_rose` | Aestheticians, make-up artists, photographers, event planners |
| `settings.palette.sample.button` | Main button |
| `settings.palette.sample.secondary` | Second button |
| `settings.palette.sample.link` | A link |
| `settings.palette.sample.heading` | Heading |
| `settings.palette.save.button.tooltip` | Use these colours for everyone. |
| `common.save.button` | Save |
| `settings.palette.cancel.button.tooltip` | Go back to the saved colours. |
| `common.cancel.button` | Cancel |
| `common.demo_read_only.error` | The demo cannot be changed. Make changes in your own account. |
| `common.action.refused.error` | You cannot do this. Reload the page and try again. |
| `settings.palette.unknown.error` | These colours are not available. Choose another. |
| `settings.palette.saved.message` | Colours saved. |
| `help.process.palette_change` | Change your colours |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.palette_change` | `settings_palette` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The colours tab |
