---
title: "mb-1-fda-c23-app1-task-03-review-extract"
doc-id: "mb-5f452849"
updated: "2027-01-01"
type: record
aliases: ["mb-5f452849"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 03: how a section of the design review is written, and the recorded findings that reach VaultForm

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > How to read it

Lines 12 to 23. How every section is written

~~~~
## How to read it

- **Reviews.** Usability: the seven passes of `/plan-design-review`, rated 0 to 10. Theme usage: every element against the whole inventory of `m3-custom-theme`. The always-available controls: UI Standards section 12. Accessibility: UI Standards section 13.
- **Review entry.** Each form lists every element, the component chosen and the better one found, or "none better", then the controls, the accessibility checks, the other checks and the answers to the points of the screen check (`check-screens.py`).
- **Findings.** Numbered by feature (`f-010-1`); the findings on `DESIGN.md` are `D-1` and on. "Changes behaviour or access" says whether the correction changes what the screen does or who may use it.
- **Severity.** High: a theme-usage finding, a broken rule of UI Standards, or a flow that cannot be completed. Medium: a usability gap that slows or confuses. Low: a refinement. A failed input without a stated message breaks UI Standards section 8 item 6 and is High. A part that UI Standards 14.1 requires and a screen requirement lacks is a broken rule. A text that spec-translation requires in the user's language, and that stays English or is cut, breaks UI Standards section 6 item 1 and is High. A rule of a feature's scope or a choice of `DESIGN.md` that a screen does not meet while the user can still finish, and a failed action without a stated message, are usability gaps.
- **Added texts and controls.** A correction that adds a text names its phrase key and English text. A correction that adds a control also gives its tooltip: the control's key with `.tooltip`, and the sentence shown in the correction.
- **The theme.** Where a finding says "seen in the theme's source", it rests on reading the code of `m3-custom-theme`, not on a running screen.
- **Changes of the theme.** A correction written "Change `m3-custom-theme`" is made and documented in the theme before any screen requirement uses what it adds, and this run proposes it without making it ([[[default:adr-global/adr-ui-customization-approach]]](C:/dev/project-library-global/adr-global/adr-ui-customization-approach.md) > Decision; [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) > 2. Theme, rule 4; for a need that is not styling the same way applies, which is the Controller's engineering reading, not the ADR's words).
- **Checked for every form:** keyboard, focus, names of icon-only buttons, error texts, contrast, target size, motion, and state not by colour alone. Focus ring, contrast and motion come from the theme (contrast is measured by test DC-12 on the running application); an entry that names no icon-only button has none. Also checked on every form: module path and package, component prefixes (spec-nomenclature section 1.6), outlined inputs, hidden passwords and no sample data. `translate_form` and writeback bindings (UI Standards sections 6 and 10) belong to the template the form builder writes; no screen requirement contradicts them. A fault of any of these is a finding.
- **Where the skill differs from a document, the document is followed.** The skill would edit the plan, ask about each gap, make pictures and diagrams and write `TODOS.md`; under the step's fixed answers each gap is a finding and nothing is edited. The skill's own task list, copied beside this review, holds one line for each finding of this review. The skill counts Roboto as a typeface to avoid; f-010 scope rule 1 and `DESIGN.md` require it. The skill leaves pass 7 unrated; it is rated here, as the step asks, and the overall figure is the lowest of passes 1 to 6.
- **Not applicable: Anvil application.** Distribution, worktrees, test-framework detection and pull-request assumptions.
~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Ratings

Lines 68 to 70. Head of a ratings table

~~~~
| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 6 | Twelve ungrouped menu links (f-010-8); a menu that differs from the architecture reference (f-010-2); two ways to the dashboard that behave differently (f-010-3) |
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Ratings

Lines 78 to 78. The overall rating

~~~~
Overall: 3 of 10, the lowest of passes 1 to 6.
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > settings.ThemeTab

Lines 149 to 167. Example of a form entry for a Settings tab

~~~~
### settings.ThemeTab

| Element | Component chosen | Better one found |
|---|---|---|
| `rp_palettes` | `RepeatingPanel` in a `FlowPanel` | None better (`Carousel` shows pictures) |
| `icard_palette` | `InteractiveCard` | `Card` with a `RadioButton` (f-010-22) |
| `hdg_palette_name` | `Heading` | None better |
| `text_palette_fit` | `Text` | None better |
| `btn_sample_filled` | `Button` (tonal) | None better (f-010-23, f-010-25) |
| `btn_sample_outlined` | `Button` (outlined) | None better (f-010-23) |
| `lnk_sample` | `Link` | None better (f-010-23) |
| `hdg_sample_heading` | `Heading` | None better |
| `btn_save` | `Button` (filled) | None better (`SplitButton` and `FloatingActionButton` add nothing) |
| `btn_cancel` | `Button` (text) | None better (appearance: f-010-29) |

The save confirmation is a `Snackbar`, named in the action table: none better.

- **Controls:** the tab sits inside `settings.SettingsForm` on the admin layout, which holds the three controls (shown at every width once f-010-35 is corrected). Tooltips on the card, Save and Cancel; none on the three samples (f-010-23).
- **Accessibility:** keyboard: the choice cannot be made (f-010-22). Selected state: not shown (f-010-22). Focus: the theme's. Target size: f-010-11. Contrast: test DC-12 covers every palette. Motion: the theme's. Error texts: none stated (f-010-28).
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 175 to 176. Columns of a findings table

~~~~
| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 186 to 187. f-010-10 names ibm_row; f-010-11 target size

~~~~
| f-010-10 | AdminLayout, Elements; applies to every icon-only control of the application | `ibtn_dashboard`, `avm_account`, `ibm_help`, `ibm_row` | No name that says what the button does. The theme's tooltip is a separate box that is not linked to its button, so it gives no name, on or off. The key `nav.dashboard.button` is used by no element. Seen in the theme's source | spec-ui-standards section 13 item 4 | Change `m3-custom-theme`: icon buttons and icon menus take a `label` property, their name for screen readers, which stays when tooltips are off. The screens then set it: `ibtn_dashboard` `nav.dashboard.button`, `avm_account` the new key `nav.account.menu` "Account", `ibm_help` `help.menu.button`, `ibm_row` `users.row.menu` | High | No |
| f-010-11 | Every form with a standard `Button` or `IconButton` | Buttons | The theme draws them 40 px high, with no larger touch area. Seen in the theme's source | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a 48 px touch area on standard buttons and icon buttons | High | No |
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 211 to 211. Finding f-010-35 as recorded

~~~~
| f-010-35 | All four layouts, Elements | The top app bar (slots `app_bar_title`, `app_bar_links`, `slot_4`, `slot_2`) | The theme hides the top app bar and shows it only on narrow windows: at 980 px and narrower under `NavigationDrawerLayout`, at 600 px and narrower under `NavigationRailLayout` with the modal drawer. So on a desktop no layout shows the help videos, and the admin layout shows no tooltips switch, Dashboard button, account menu with Sign out, business name or logo. Seen in the theme's source | spec-ui-standards section 12 items 1 and 2; f-006 scope rules 6 and 12 | Change `m3-custom-theme`: both layouts show the top app bar, with its title and links slots, at every window width. On wide windows it stands above the content, beside the drawer or rail, and the content begins below it; its menu button shows only where the drawer or rail is collapsed, and never with an empty navigation slot (f-010-12). The places are then: AdminLayout, `img_logo` and `text_business_name` in `slot_4`, and `tooltip_switch`, `help_menu`, `ibtn_dashboard` and `avm_account` in `slot_2`; CustomerLayout, `img_business_logo` and `text_business_name` in `app_bar_title`, `help_menu` in `app_bar_links`; BlankLayout and ErrorLayout, `help_menu` in `app_bar_links` | High | Yes: the controls, name and logo show on wide windows |
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Always-available controls on every layout

Lines 232 to 245. Controls on each layout once f-010-35 is corrected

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

**Language and tone.** The five languages and which of them each screen uses follow f-006 specification 1.1; the controls' texts are phrase keys. Room for German was checked on each form: the gaps are f-006-4, f-006-13 and, for the team menu, f-010-1. The English texts of the eight forms of f-010 and f-006 are short, plain and calm, as f-010 specification section 7 asks: no gap of tone.
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 297 to 301. Findings on menus, the Watch offer and tooltips that reach every form

~~~~
| f-006-4 | HelpMenu, Elements | `mnu_video` | A theme menu is at most 280 px wide and cuts a long row with an ellipsis, so long process names, German most of all, are not readable. Seen in the theme's source | spec-translation section 5; f-006 scope rule 13 | Change `m3-custom-theme` so that a menu row wraps; the screen states that rows wrap | High | No |
| f-006-5 | HelpMenu, Elements; applies to every theme menu and drop-down of the application | The menu rows | The rows have no menu role and take no focus; the arrow keys move a colour only, so a screen reader announces nothing. Seen in the theme's source | spec-ui-standards section 13 items 1 and 2 | Change `m3-custom-theme`: menu and menu-item roles, and focus on the highlighted row | High | No |
| f-006-6 | Each form that lists a help video (requirement index); VideoPlayer, note | The "Watch" offer | No element of any screen says how a tooltip offers "Watch". The theme's plain tooltip is text only and goes when the pointer leaves, so it cannot hold it; a touch screen has no pointer to rest | f-006 scope rule 14; specification 1.3 item 3; spec-ui-standards section 3 item 1 | One rule: on a form that lists a help video, every element of that form that has a tooltip takes the theme's `m3.RichTooltip` in place of the plain tooltip, its text the element's tooltip key, `action_text` `tooltip.watch.action` and `on_action` opening `components.VideoPlayer` with the video that the requirement index lists for the form. Where the index lists two videos for a form, the second plays on the elements that carry out what its key names (for example `calendar_connect`: connecting and disconnecting a calendar) and the first on every other element. The four layouts, HelpMenu and VideoPlayer list no video; TooltipSwitch lists `tooltips_switch`, so the rule applies to `sw_tooltips`. Change `m3-custom-theme`: from the component, Tab reaches the action, Escape closes the tooltip, and a long press shows it on a touch screen | High | Yes: a Watch action on tooltips |
| f-006-7 | TooltipSwitch, Actions | `sw_tooltips` | Nothing says how the switch reaches tooltips attached in code (`m3.RichTooltip`, used on date fields and others) | spec-ui-standards section 12 items 1 and 3 | State that one shared function sets plain and rich tooltips by the switch | High | No |
| f-006-8 | Every form with a tooltip | The theme's tooltip | It cannot be dismissed with Escape and vanishes when the pointer moves onto it. Seen in the theme's source | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.4.13) | Change `m3-custom-theme`: Escape hides the tooltip and it stays while the pointer is on it | High | No |
~~~~
