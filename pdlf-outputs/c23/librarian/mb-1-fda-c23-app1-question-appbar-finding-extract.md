---
title: "mb-1-fda-c23-app1-question-appbar-finding-extract"
doc-id: "mb-ca9eec1b"
updated: "2027-01-01"
type: record
aliases: ["mb-ca9eec1b"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, run app1: finding f-010-35 as recorded, with every note and verdict on it, the findings it rests on, and the screens that place the always-available controls

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 173 to 176. Head of the f-010 findings table

~~~~
### Findings

| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 211 to 211. Finding f-010-35, whole row

~~~~
| f-010-35 | All four layouts, Elements | The top app bar (slots `app_bar_title`, `app_bar_links`, `slot_4`, `slot_2`) | The theme hides the top app bar and shows it only on narrow windows: at 980 px and narrower under `NavigationDrawerLayout`, at 600 px and narrower under `NavigationRailLayout` with the modal drawer. So on a desktop no layout shows the help videos, and the admin layout shows no tooltips switch, Dashboard button, account menu with Sign out, business name or logo. Seen in the theme's source | spec-ui-standards section 12 items 1 and 2; f-006 scope rules 6 and 12 | Change `m3-custom-theme`: both layouts show the top app bar, with its title and links slots, at every window width. On wide windows it stands above the content, beside the drawer or rail, and the content begins below it; its menu button shows only where the drawer or rail is collapsed, and never with an empty navigation slot (f-010-12). The places are then: AdminLayout, `img_logo` and `text_business_name` in `slot_4`, and `tooltip_switch`, `help_menu`, `ibtn_dashboard` and `avm_account` in `slot_2`; CustomerLayout, `img_business_logo` and `text_business_name` in `app_bar_title`, `help_menu` in `app_bar_links`; BlankLayout and ErrorLayout, `help_menu` in `app_bar_links` | High | Yes: the controls, name and logo show on wide windows |
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 177 to 177. f-010-1: team layout, rail or drawer, and the slots that rest on f-010-35

~~~~
| f-010-1 | AdminLayout, Form and Elements | `layout_shell` | The team menu is a drawer on wide and narrow screens. Two sides: the screen's reason is that a drawer holds more than the 3 to 7 places of a rail; the architecture reference asks for a rail on wide screens and a drawer on narrow ones, and the specification table names a rail for the admin interface. UI Standards allows either layout. The theme's expressive rail answers the screen's reason: it expands to full labels on wide windows and leaves more room for content on medium ones | architecture reference section 9; spec-anvil-spec-table 1.4; NavigationRail.md sections 1 and 4; spec-ui-standards section 7 item 5 | `NavigationRailLayout` with `rail_style` `expressive`, `rail_adaptive` True and `navigation_rail_collapse_to` `modal_navigation_drawer` and `show_sidesheet` False, so that no empty side sheet stands beside the pages; the app bar controls in slot `slot_2`, the business name in `slot_4`, in the app bar that f-010-35 shows at every width. An expanded rail cuts a long label, and labels wrap or grow and are never cut (spec-translation section 5; f-006 scope rule 13). Change `m3-custom-theme`: a `NavigationLink` in the rail, collapsed or expanded, and in its drawer wraps its label onto further lines, so that every label of the five languages shows in full | High | No |
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 183 to 183. f-010-7: logo slot

~~~~
| f-010-7 | AdminLayout, Elements | `img_logo` | No place is stated for the logo | spec-ui-standards section 14.1 item 2 | State slot `slot_4`, before the business name, with `height` 40; the app bar that holds the slot shows at every width (f-010-35) | High | No |
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 188 to 188. f-010-12, named in the correction: empty navigation slot

~~~~
| f-010-12 | CustomerLayout, BlankLayout, ErrorLayout, Form | `layout_shell` with an empty `navigation` slot | The theme keeps a 360 px drawer column from 980 px width even when it holds nothing, and shows a menu button that opens an empty drawer below that. Sign-in and public pages sit off centre. Seen in the theme's source | spec-ui-standards section 7 item 8 (centred card) | Change `m3-custom-theme`: a layout with an empty navigation slot shows no drawer and no menu button | High | No |
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 191 to 191. f-010-15: customer layout slots

~~~~
| f-010-15 | CustomerLayout, Elements | `help_menu`, `flow_footer`, `img_business_logo` | No slot is stated; the other layouts put the help control in `app_bar_links` | spec-ui-standards section 14.1 item 2 | State slot `app_bar_links` for `help_menu`, slot `app_bar_title` for `img_business_logo`, before `text_business_name`, and `flow_footer` below the layout's content area; the app bar that holds the two slots shows at every width (f-010-35) | High | No |
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 306 to 306. f-006-13: crowded app bar on a phone

~~~~
| f-006-13 | TooltipSwitch, Form | The app bar of the admin layout | On a phone the app bar holds the menu button, logo, business name, the word and switch, two icon buttons and the avatar; nothing says how they fit | spec-translation section 5 | Change `m3-custom-theme`: a role `app-bar-label` hides a `Text` on a compact window; `text_tooltips` then takes it, and the switch keeps its name (f-006-10). The form sets no breakpoint of its own | Medium | No |
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Ratings

Lines 75 to 75. Rating that names f-010-35

~~~~
| 6 Responsive and accessibility | 3 | No app bar, and so none of its controls, on wide windows (f-010-35); menu button and palette cards out of keyboard reach, unnamed icon buttons, targets under 44 px, empty side column, missing widths, an English control name (f-010-9 to f-010-13, f-010-20 to f-010-23, f-010-26, f-010-30, f-010-33) |
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > layouts.AdminLayout

Lines 96 to 96. Note in the AdminLayout entry

~~~~
- **Controls:** all three are placed; the tooltips switch and help videos sit in the app bar with the dashboard button and the account menu. The theme hides that bar on wide windows, so there none of them shows (f-010-35). Every link, button and menu row has a tooltip key.
~~~~

### 10. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Always-available controls on every layout

Lines 232 to 243. Which controls each layout holds once f-010-35 is corrected

~~~~
### Always-available controls on every layout

The table gives each layout once f-010-35 is corrected. As the theme stands, the app bar that holds these controls shows only on narrow windows, so on a wide window none of them is there.

| Layout | Who sees it | Help videos | Tooltips switch | Dashboard |
|---|---|---|---|---|
| Admin | Owner, Manager, Admin, Staff | Yes | Yes | Yes; the dashboard has its Return button (`btn_return`, f-005) |
| Customer | Everyone | Yes | No: the application has no customer sign-in | No |
| Blank | Everyone | Yes | No, as UI Standards 12 item 2 | No |
| Error | Everyone | Yes | No, as UI Standards 12 item 2 | No |

This agrees with UI Standards section 12 and f-006 scope rules 6 and 15. The switch for all videos is present (`mnu_all`). The gaps of the controls themselves are the findings below and f-010-3, f-010-10, f-010-15 and f-010-35.
~~~~

### 11. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-verdict.yaml`

Lines 66 to 66. QC verdict note

~~~~
      Met. The new gaps in the ratings stand as f-010-35 and f-010-36.
~~~~

### 12. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-verdict.yaml`

Lines 71 to 71. QC verdict note

~~~~
      Met. The changed and new findings hold every column; their cited passages (UI Standards 12, f-006 rules 6 and 12, f-003 1.2, the NavigationLink properties) say what is claimed; severities follow the table. The widths in f-010-35 agree with theme.css.
~~~~

### 13. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-verdict.yaml`

Lines 76 to 76. QC verdict note

~~~~
      Met. f-010-1, f-010-2 and f-010-16 give both sides and a correction; f-010-1 now agrees with f-010-35.
~~~~

### 14. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-verdict.yaml`

Lines 86 to 86. QC verdict note

~~~~
      Met. f-010-35 records that the controls do not show on wide windows and gives each layout one place for each; the entries, the table and the f-006 entries agree with it.
~~~~

### 15. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-verdict.yaml`

Lines 106 to 106. QC verdict note

~~~~
      Met. The UF-24 statement now says the flow completes on a wide window only once f-010-35 is corrected, and the TooltipSwitch and HelpMenu entries agree.
~~~~

### 16. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements

Lines 48 to 51. Screens as written place the controls in app_bar_links

~~~~
| `tooltip_switch` | `components.TooltipSwitch` in slot `app_bar_links` | The always-available tooltips control (UI Standards section 12) | — | — | — |
| `help_menu` | `components.HelpMenu` in slot `app_bar_links` | The always-available help video control | — | — | — |
| `ibtn_dashboard` | `IconButton` in slot `app_bar_links` | The always-available Dashboard control; an icon fits the app bar where a `Button` with words would not | — | — | `nav.dashboard.button.tooltip` |
| `avm_account` | `AvatarMenu` in slot `app_bar_links` | Shows who is signed in and holds the account actions in one place; `ButtonMenu` shows no person | — | — | `nav.account.menu.tooltip` |
~~~~

### 17. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\custom-component-register.md` > Custom component register: app1

Lines 15 to 16. Register places TooltipSwitch and HelpMenu in the app bar

~~~~
| `components.TooltipSwitch` | The app bar of `layouts.AdminLayout` | Theme components | f-006 |
| `components.HelpMenu` | Every layout's app bar | Theme components | f-006 |
~~~~

### 18. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-architecture-reference.md` > 9. Navigation

Lines 228 to 228. Layout of team members on wide and narrow screens

~~~~
- Team members use the `m3` `NavigationRailLayout` on wide screens and `NavigationDrawerLayout` on narrow screens, with `NavigationLink` items: Action queue (home), Inbox, Contacts, Bookings, Follow-ups, Knowledge, Dashboard, Settings.
~~~~
