---
title: "mb-1-fda-c23-app1-question-qc-elements-f-010-layouts-f-006-extract"
doc-id: "mb-c855e71d"
updated: "2027-01-02"
type: record
aliases: ["mb-c855e71d"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Section 2. Elements of the four layouts of shared-f-010 (AdminLayout, CustomerLayout, BlankLayout, ErrorLayout) and of TooltipSwitch, HelpMenu and VideoPlayer of shared-f-006, for the QC

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements

Lines 53 to 78. AdminLayout

~~~~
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
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements

Lines 189 to 200. CustomerLayout

~~~~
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
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements

Lines 272 to 275. BlankLayout

~~~~
| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `layout_shell` | `m3.Layouts.NavigationDrawerLayout` | Every layout is built on a theme layout; only the help menu fills a slot | — | — | — |
| `help_menu` | `components.HelpMenu` in slot `app_bar_links` | Help videos on every page (UI Standards section 12) | — | — | — |
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements

Lines 333 to 342. ErrorLayout

~~~~
| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `layout_shell` | `m3.Layouts.NavigationDrawerLayout` | Every layout is built on a theme layout | — | — | — |
| `help_menu` | `components.HelpMenu` in slot `app_bar_links` | Help videos on every page (UI Standards section 12) | — | — | — |
| `col_content` | `ColumnPanel` (standard) | The outer column that carries the width | width-public | — | — |
| `hdg_heading` | `Heading`, `icon` `mi:error` | The page's title; the icon marks the error beside the words | headline-large | — | — |
| `text_body` | `Text`, `live` True | Says what to do next | body-medium | — | — |
| `btn_home` | `Button` (filled) | Filled: “Go to start page” is the main action | — | — | `error.page.home.button.tooltip` |
| `btn_retry` | `Button` (outlined) | Outlined: a second way on, shown only after a failed load | — | — | `common.retry.button.tooltip` |
| `btn_sign_in` | `Button` (outlined) | Outlined: shown only to a signed-out person, who may be a team member whose session has ended | — | — | `error.page.signin.button.tooltip` |
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-006\screens.md` > 2. Elements

Lines 29 to 33. TooltipSwitch

~~~~
| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `flow_tooltips` | `FlowPanel` (standard) | Holds the word and the switch in one row; the theme has no container component | — | — | — |
| `text_tooltips` | `Text` in `flow_tooltips` | Shows what the switch is for; the role hides the word on a phone, where the bar is narrow | app-bar-label | — | — |
| `sw_tooltips` | `Switch` in `flow_tooltips`, `label` `tooltip.switch.label` | An on or off state; a `Button` would not show which is set. Its `label` names it for screen readers, also where the word is hidden | — | — | `tooltip.switch.tooltip` |
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-006\screens.md` > 2. Elements

Lines 99 to 106. HelpMenu

~~~~
| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `ibm_help` | `IconButtonMenu`, `label` `help.menu.button` | An icon in the app bar that opens a list; a `ButtonMenu` would take the width of words | — | — | `help.menu.button.tooltip` |
| `div_page` | `Divider`, one before each page's group while all videos show | Parts the pages in the long list | — | — | — |
| `mnu_page` | `MenuItem`, `enabled` false, one for each page while all videos show | Heads the group with the page's name | — | — | — |
| `mnu_video` | `MenuItem`, one for each process | A menu row of the theme's own menu; a long name wraps | — | — | `help.menu.item.tooltip` |
| `mnu_all` | `MenuItem` with `selected`, `trailing_icon` `mi:check` while selected, `keep_open` True | Shows whether all videos are listed; a `Switch` cannot sit in a theme menu. The menu stays open, so the changed list is seen | — | — | `help.menu.all.tooltip` |
| `mnu_none` | `MenuItem`, `enabled` false | Says that a page has no video | — | — | — |
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-006\screens.md` > 2. Elements

Lines 171 to 177. VideoPlayer

~~~~
| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `dlg_video` | `Dialog`, its headline the process's name | Keeps the user on the page; holds focus and closes with Escape | — | — | — |
| `col_video` | `ColumnPanel` (standard) in `dlg_video` | The outer column that carries the width | width-modal-detail | — | — |
| `player_host` | Custom component: a hidden widget around the HTML5 `video` element with a `track` | The theme has no video player; f-006 specification 1.4 sets a plain HTML5 player; it is listed in the custom component register. It shows the browser's own controls (`controls`) | — | — | — |
| `text_video_error` | `Text`, `icon` `mi:error`, `live` True, hidden until needed | Says that the video cannot be played | body-medium | — | — |
| `btn_close` | `Button` (text) | Closes the player | — | — | `video.player.close.button.tooltip` |
~~~~
