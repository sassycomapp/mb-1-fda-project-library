---
title: "mb-1-fda-c23-app1-task-01-screens-extract"
doc-id: "mb-37545c4c"
updated: "2026-12-31"
type: record
aliases: ["mb-37545c4c"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 01: the screen requirements of the 8 forms of f-010 and f-006

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > shared-f-010 — Screens

Lines 9 to 439. AdminLayout, CustomerLayout, BlankLayout, ErrorLayout, ThemeTab

~~~~
# shared-f-010 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

Where a product has a `palette` step in its setup wizard, the wizard shows the same cards.

## AdminLayout

The links are the areas of the product, in this order, each shown only where the product has the area and the role may use it. "Return to setup" shows only to an Owner while setup is in progress. `get_my_account` is a function of f-001 and is wired with the f-001 sign-in ticket.

### 1. Form

| Item | Value |
|---|---|
| Module path | `layouts.AdminLayout` |
| Purpose | The layout of every team page: navigation, the three always-available controls and the account menu |
| Screen type and width | Layout; the page sets its own width |
| Layout | `m3.Layouts.NavigationDrawerLayout` |
| Route | None: a layout has no route |

### 2. Elements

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
| `tooltip_switch` | `components.TooltipSwitch` in slot `app_bar_links` | The always-available tooltips control (UI Standards section 12) | — | — | — |
| `help_menu` | `components.HelpMenu` in slot `app_bar_links` | The always-available help video control | — | — | — |
| `ibtn_dashboard` | `IconButton` in slot `app_bar_links` | The always-available Dashboard control; an icon fits the app bar where a `Button` with words would not | — | — | `nav.dashboard.button.tooltip` |
| `avm_account` | `AvatarMenu` in slot `app_bar_links` | Shows who is signed in and holds the account actions in one place; `ButtonMenu` shows no person | — | — | `nav.account.menu.tooltip` |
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

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_palette`, `get_public_header`, `get_my_account` | The saved palette, the device's light or dark mode, the role's links only and the user's tooltip setting are applied |
| Choose a navigation link | `nav_<name>_click` | none | The page opens |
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

`get_published_policies` is a function of f-026 and is wired with the f-026 ticket that builds it; until then the footer shows no policy link.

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
| `img_business_logo` | `Image` (standard) | The theme has no component that shows a stored picture | — | — | — |
| `text_business_name` | `Text` in slot `app_bar_title` | Plain text in the app bar | body-large | — | — |
| `help_menu` | `components.HelpMenu` | Help videos on every page | — | — | — |
| `flow_footer` | `FlowPanel` (standard) | A row of footer items; the theme has no container component | — | — | — |
| `lnk_policy` | `Link` in a `RepeatingPanel` | A quiet text link suits a footer; a `Button` would compete with the page's action | — | — | `public.footer.policy.link.tooltip` |
| `text_contact` | `Text` | The business's contact details, shown only | body-small | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| `img_business_logo` | `business_profile` | `business_logo` |
| `text_business_name` | `business_profile` | `business_name` |
| `lnk_policy` | `policies` | title and address of each published policy |
| `text_contact` | `business_profile` | `contact_email`, `phone`, address columns |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_palette`, `get_public_header`, `get_published_policies` | Palette and footer links appear |
| Open a policy | `lnk_policy_click` | none | `public_pages.PolicyForm` opens |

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

### 8. Help Videos

No process of its own, so no help video.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-13 | Frames the public booking page |
| UF-14 | Frames the manage-booking page |

## BlankLayout

### 1. Form

| Item | Value |
|---|---|
| Module path | `layouts.BlankLayout` |
| Purpose | A page with no navigation: sign-in, the setup wizard, and the web form and chat placed on the client's own site |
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
| Page load | `form_show` | `get_palette` | Palette and light or dark mode are applied |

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
| UF-10 | Frames the embedded web form and chat |

## ErrorLayout

### 1. Form

| Item | Value |
|---|---|
| Module path | `layouts.ErrorLayout` |
| Purpose | The layout of a page that cannot be shown: not found, not allowed or a failed load |
| Screen type and width | Layout; content 900px |
| Layout | `m3.Layouts.NavigationDrawerLayout` with an empty `navigation` slot |
| Route | None: a layout has no route |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `layout_shell` | `m3.Layouts.NavigationDrawerLayout` | Every layout is built on a theme layout | — | — | — |
| `help_menu` | `components.HelpMenu` in slot `app_bar_links` | Help videos on every page (UI Standards section 12) | — | — | — |
| `hdg_heading` | `Heading` | The page's title | headline-large | — | — |
| `text_body` | `Text` | Says what to do next | body-medium | — | — |
| `btn_home` | `Button` (filled) | Filled: “Go to start page” is the main action | — | — | `error.page.home.button.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Go to start page | `btn_home_click` | none | The home screen opens for a team member, the sign-in page otherwise |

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
| `rp_palettes` | `RepeatingPanel` (standard) in a `FlowPanel` | Repeated cards (UI Standards section 3, item 6) | — | — | — |
| `icard_palette` | `InteractiveCard` | The whole card is the choice; a `RadioButton` list could not show a preview | — | — | `settings.palette.card.tooltip` |
| `hdg_palette_name` | `Heading` | Card title | title-medium | — | — |
| `text_palette_fit` | `Text` | Kind of business the palette suits | body-small | — | — |
| `btn_sample_filled` | `Button` (tonal) | The card's sample of a main button; a second filled button on the screen is not allowed | — | — | — |
| `btn_sample_outlined` | `Button` (outlined) | Sample of a secondary button | — | — | — |
| `lnk_sample` | `Link` | Sample of a link | — | — | — |
| `hdg_sample_heading` | `Heading` | Sample of a heading (scope rule 8) | headline-small | — | — |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `settings.palette.save.button.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `settings.palette.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| selected card | `business_profile` | `palette` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Choose a card | `icard_palette_click` | none | The palette is previewed on the whole screen |
| Save | `btn_save_click` | `set_palette` | Saved and confirmed by a `Snackbar`; others see it at their next page load |
| Cancel | `btn_cancel_click` | none | The saved palette is restored |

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
| `palette.fit.warm_coral` | Salons, spas, beauty |
| `palette.fit.calm_teal` | Fitness, wellness, physiotherapy |
| `palette.fit.sophisticated_purple` | Coaching and premium services |
| `palette.fit.sky_blue` | IT support, tutors, remote services |
| `palette.fit.forest_green` | Trades, gardening, outdoor services |
| `palette.fit.desert_rose` | Aestheticians, photographers, event planners |
| `settings.palette.sample.button` | Main button |
| `settings.palette.sample.secondary` | Second button |
| `settings.palette.sample.link` | A link |
| `settings.palette.sample.heading` | Heading |
| `settings.palette.save.button.tooltip` | Use these colours for everyone. |
| `common.save.button` | Save |
| `settings.palette.cancel.button.tooltip` | Go back to the saved colours. |
| `common.cancel.button` | Cancel |
| `settings.palette.saved.message` | Colours saved. |
| `help.process.palette_change` | Change your colours |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.palette_change` | `settings_palette` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The colours tab |
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-006\screens.md` > shared-f-006 — Screens

Lines 9 to 210. TooltipSwitch, HelpMenu, VideoPlayer

~~~~
# shared-f-006 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## TooltipSwitch

### 1. Form

| Item | Value |
|---|---|
| Module path | `components.TooltipSwitch` |
| Purpose | Switch the signed-in user's tooltips on or off |
| Screen type and width | Embedded in a layout |
| Layout | Inside `layouts.AdminLayout` |
| Route | None: a custom component |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `sw_tooltips` | `Switch` beside a `Text` | An on or off state; a `Button` would not show which is set; the `Text` names it, as `Switch` has no text of its own | — | — | `tooltip.switch.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| `sw_tooltips` | `users` | `tooltips_on` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Change the switch | `sw_tooltips_change` | `update_my_account` | Every tooltip shows or hides at once, without a reload |

### 5. Empty State

No empty state: the switch always has a value (on for a new user).

### 6. Access

| Role | Scope |
|---|---|
| Owner | own |
| Manager | own |
| Admin | own |
| Staff | own |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `tooltip.switch.tooltip` | Show or hide these short explanations. |
| `tooltip.switch.label` | Tooltips |
| `help.process.tooltips` | Turn tooltips on or off |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.tooltips` | `tooltips_switch` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-24 | Controls the tooltips |

## HelpMenu

### 1. Form

| Item | Value |
|---|---|
| Module path | `components.HelpMenu` |
| Purpose | List the help videos of this page, or of the whole application |
| Screen type and width | Embedded menu |
| Layout | Inside every layout |
| Route | None: a custom component |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `ibm_help` | `IconButtonMenu` | An icon in the app bar that opens a list; a `ButtonMenu` would take the width of words | — | — | `help.menu.button.tooltip` |
| `mnu_video` | `MenuItem`, one for each process | A menu row of the theme's own menu | — | — | `help.menu.item.tooltip` |
| `mnu_all` | `MenuItem` with `selected` | Shows whether all videos are listed; a `Switch` cannot sit in a theme menu | — | — | `help.menu.all.tooltip` |
| `mnu_none` | `MenuItem`, `enabled` false | Says that a page has no video | — | — | — |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Choose a video | `mnu_video_click` | none | `components.VideoPlayer` opens with that video |
| Show all help videos | `mnu_all_click` | none | The list changes between this page and every page |

### 5. Empty State

No empty state of four parts: the menu shows the fixed catalogue, not stored data; a page without a video shows `mnu_none`.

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
| `help.menu.button.tooltip` | Watch a short video about this page. |
| `help.menu.button` | Help videos |
| `help.menu.item.tooltip` | Play this video. |
| `help.menu.all.tooltip` | List the videos of every page. |
| `help.menu.all` | Show all help videos |
| `help.menu.none` | No video for this page |

### 8. Help Videos

No process of its own, so no help video.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-24 | Opens a help video |

## VideoPlayer

The Watch offer of a tooltip opens the same player.

### 1. Form

| Item | Value |
|---|---|
| Module path | `components.VideoPlayer` |
| Purpose | Play a help video over the page, in the user's language |
| Screen type and width | Modal detail, 640px |
| Layout | A dialog over the page |
| Route | None: a custom component |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `dlg_video` | `Dialog` | Keeps the user on the page; holds focus and closes with Escape | — | — | — |
| `player_host` | Custom component: a hidden widget around the HTML5 `video` element with a `track` | The theme has no video player; f-006 specification 1.4 sets a plain HTML5 player. listed in the custom component register | — | — | — |
| `btn_close` | `Button` (text) | Closes the player | — | — | `video.player.close.button.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Open | `form_show` | none | Plays the file of the user's language; where there is none, the English file with subtitles |
| Close | `btn_close_click` | none | The dialog closes and the page is as before |

### 5. Empty State

No empty state: the player is opened only for a catalogued video.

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
| `video.player.close.button.tooltip` | Close the video. |
| `common.close.button` | Close |
| `tooltip.watch.action` | Watch |

### 8. Help Videos

No process of its own, so no help video.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-24 | Plays the video |
~~~~
