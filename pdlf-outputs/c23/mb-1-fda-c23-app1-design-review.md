---
title: "mb-1-fda-c23-app1-design-review"
updated: "2027-01-02"
doc-id: "mb-f81df9ab"
type: record
aliases: ["mb-f81df9ab"]
---
# Mybizz-FDA App 1: design review

The review of every new screen requirement of the requirement index and of `DESIGN.md`. Each fault is a finding with its correction. By the build plan agreed with David on 1 January 2027, Claude made the corrections of Steps 23 and 26 together with the review, and Step 26 records the outcome of each finding.

## How to read it

- **Reviews.** Usability: the seven passes of `/plan-design-review`, rated 0 to 10 for each of the 24 features. Theme usage: every element against every component of `usage-guide.md` sections 6 and 7. David decided on 2 January 2027 that no feature goes without either. The always-available controls: UI Standards section 12. Accessibility: UI Standards section 13.
- **Review entry.** Each form lists every element, the component chosen and the better one found, or "none better", then the controls, the accessibility checks, the other checks and the answers to the points of the screen check (`check-screens.py`). Every element table shows the screen as it stands after the corrections, and an element that was changed or added names its finding. In f-010, f-006 and f-001 the lines below a table tell what the review found before the corrections, and the last line tells what holds for the parts that the corrections added.
- **Findings.** Numbered by feature (`f-010-1`); the findings on `DESIGN.md` are `D-1` and on. "Changes behaviour or access" is Yes where a person sees, hears or can do something different after the correction, or where who may use it changes. It is No only where the correction writes down what the screen already does.
- **Severity.** As the severity table of the step: High is a theme-usage finding, a broken rule of UI Standards, or a flow that cannot be completed; Medium is a usability gap that slows or confuses; Low is a refinement. Every finding whose gap breaks a rule of UI Standards is High, whatever its size. Where the findings table of a feature has no column for the rule, the rule is named here: section 2 item 4: f-048-10; section 8 item 8: f-031-14; section 8 item 10: f-003-3, f-008-5, f-008-7, f-009-8, f-013-3, f-016-4, f-018-2, f-020-3, f-026-3, f-031-28, f-046-3, f-047-4, f-048-7; section 8 item 12: f-004-5; section 10 item 4: f-031-11; section 11 item 2: f-004-3; section 13 item 1: f-031-36, f-044-8; section 13 item 2: f-031-7; section 13 item 6: f-005-5; section 13 item 11: f-003-4, f-031-40, f-048-11. A part that UI Standards 14.1 requires and a screen requirement lacks is a broken rule, and so is a text that stays English or is cut (section 6 item 1). A rule of a feature's scope, or a choice of `DESIGN.md`, that a screen does not meet while the user can still finish is a usability gap.
- **Added texts and controls.** A correction that adds a text names its phrase key and English text. A correction that adds a control also gives its tooltip: the control's key with `.tooltip`, and the sentence shown in the correction.
- **The theme.** Where a finding says "seen in the theme's source", it rests on reading the code of `m3-custom-theme`, not on a running screen.
- **Changes of the theme.** A correction written "Change `m3-custom-theme`" is made and documented in the theme before any screen requirement uses what it adds, and this run proposes it without making it ([[[default:adr-global/adr-ui-customization-approach]]](C:/dev/project-library-global/adr-global/adr-ui-customization-approach.md) > Decision; [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) > 2. Theme, rule 4; for a need that is not styling the same way applies, which is the Controller's engineering reading, not the ADR's words).
- **Checked for every form:** keyboard, focus, names of icon-only buttons, error texts, contrast, target size, motion, and state not by colour alone. Focus ring, contrast and motion come from the theme (contrast is measured by test DC-12 on the running application); an entry that names no icon-only button has none. Also checked on every form: module path and package, component prefixes (spec-nomenclature section 1.6), outlined inputs, hidden passwords and no sample data. `translate_form` and writeback bindings (UI Standards sections 6 and 10) belong to the template the form builder writes; no screen requirement contradicts them. A fault of any of these is a finding.
- **Where the skill differs from a document, the document is followed.** The skill would edit the plan, ask about each gap, make pictures and diagrams and write `TODOS.md`; under the step's fixed answers each gap is a finding and nothing is edited. The skill's own task list, copied beside this review, holds one line for each finding on `DESIGN.md`, f-010, f-006 and f-001. The skill counts Roboto as a typeface to avoid; f-010 scope rule 1 and `DESIGN.md` require it. The skill leaves pass 7 unrated; it is rated here, as the step asks, and the overall figure is the lowest of passes 1 to 6.
- **Not applicable: Anvil application.** Distribution, worktrees, test-framework detection and pull-request assumptions.

## Features

| Feature | Forms | Server-served page | State |
|---|---|---|---|
| f-010 | layouts.AdminLayout, layouts.CustomerLayout, layouts.BlankLayout, layouts.ErrorLayout, settings.ThemeTab | — | Finished |
| f-006 | components.TooltipSwitch, components.HelpMenu, components.VideoPlayer | — | Finished |
| f-001 | auth.LoginForm, auth.SetPasswordForm, settings.UsersForm, settings.AccountForm, settings.AuditForm | Confirm page `auth.ConfirmEmail` (f-001-23) | Corrected |
| f-004 | settings.SettingsForm, settings.BusinessProfileTab | — | Corrected |
| f-002 | settings.VaultForm | — | Corrected |
| f-016 | crm.ContactListForm, crm.ContactForm, crm.LeadsForm, crm.ImportForm, crm.MergeForm | — | Corrected |
| f-031 | services.ServicesForm, bookings.AvailabilityForm, settings.BookingTab, bookings.CalendarForm, bookings.BookingForm, bookings.PublicBookingForm, bookings.ManageBookingForm, bookings.RecurringForm | — | Corrected |
| f-026 | policies.PolicyListForm, policies.PolicyEditorForm, public_pages.PolicyForm, settings.LegalPagesTab, settings.LegalAckTab | — | Corrected |
| f-018 | settings.EmailTab | — | Corrected |
| f-022 | settings.AiTab, components.AssistButton | — | Corrected |
| f-043 | knowledge.KnowledgeForm | — | Corrected |
| f-048 | inbox.InboxForm, inbox.ThreadForm | — | Corrected |
| f-049 | queue.ActionQueueForm, settings.ApprovalTab | — | Corrected |
| f-020 | settings.ChannelsTab | Enquiry form page `/_/embed/form` | Corrected |
| f-044 | settings.WebchatTab | Chat page `/_/embed/chat` | Corrected |
| f-045 | settings.VoiceTab | — | Corrected |
| f-046 | settings.WhatsAppTab | — | Corrected |
| f-047 | settings.SmsTab | — | Corrected |
| f-005 | dashboard.DashboardForm, analytics.AnalyticsForm | — | Corrected |
| f-007 | help.HelpForm | — | Corrected |
| f-008 | settings.DataTab, storage.ExitForm | — | Corrected |
| f-009 | privacy.DataRequestsForm | — | Corrected |
| f-013 | billing.PlanForm, billing.SuspendedForm | — | Corrected |
| f-003 | onboarding.WizardForm, public_pages.HoldingForm | — | Corrected |

Finished: reviewed with findings, element by element. Corrected: reviewed element by element, rated and corrected; the entries of f-001 stand in its own section, the others under "The features reviewed and corrected together".

## Findings on DESIGN.md

`DESIGN.md` was held against UI Standards, the f-010 scope and the theme's usage guide. Its palette choices (starting palette, starting mode, who chooses, no user mode), its typeface and its tone agree with f-010 scope rules 1 to 5, f-010 specification section 7 and usage guide sections 2 and 3. Three gaps were found.

| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
| D-1 | Choices, "Menu style" | `standard` menu style | No screen requirement, ticket or specification step applies it. The theme's default is `baseline`, so the built menus would not be as `DESIGN.md` states | usage-guide section 3 | The page load of all four layouts calls `m3x_theming.set_menu_style("standard")`, in the start-up order of f-010-17 | Medium | Yes: what the screen shows or does |
| D-2 | "Status colours" | Success and pending status | It asks for the status word beside the colour, and no icon. UI Standards asks for an icon and a text | spec-ui-standards section 13 item 6 | "The status word and an icon are always written beside the colour" | High | Yes: what the screen shows or does |
| D-3 | "Choices" | Motion | The theme's application-wide motion scheme is not recorded. The default is `expressive` (lively); the recorded tone is clear and calm | usage-guide section 4 | Record under Choices "Motion scheme: `standard`"; the page load of all four layouts calls `m3x_motion.set_scheme("standard")`, in the start-up order of f-010-17 | Low | Yes: what the screen shows or does |

## f-010: design system, layouts and palettes

### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 6 | Twelve ungrouped menu links (f-010-8); a menu that differs from the architecture reference (f-010-2); two ways to the dashboard that behave differently (f-010-3) |
| 2 Interaction states | 5 | No source for two states of the menu (f-010-4, f-010-5); links before the role is known (f-010-6); error page without palette or a right message (f-010-17, f-010-18); theme tab failure and unsaved preview (f-010-27, f-010-28); footer data without a source (f-010-31) |
| 3 User journey | 6 | A visitor on the error page is sent to the team's sign-in (f-010-19); contact details that cannot be tapped (f-010-14); palette descriptions that leave out kinds of business (f-010-32) |
| 4 AI slop risk | 9 | Application screens: calm, utility language, no decorative pattern; the palette cards are cards because each is a choice. No hard rejection. One gap: the cards look alike (f-010-24) |
| 5 Design system alignment | 6 | Drawer where the rail serves better (f-010-1); menu style and motion not applied or recorded (D-1, D-3); filled and tonal samples (f-010-25); text button for Cancel (f-010-29); the theme's default star on every menu link (f-010-36) |
| 6 Responsive and accessibility | 3 | No app bar, and so none of its controls, on wide windows (f-010-35); menu button and palette cards out of keyboard reach, unnamed icon buttons, targets under 44 px, empty side column, missing widths, an English control name (f-010-9 to f-010-13, f-010-20 to f-010-23, f-010-26, f-010-30, f-010-33) |
| 7 Unresolved decisions | 6 | The screens leave these open, and each finding settles one: the team layout (f-010-1), the list of links (f-010-2), their icons (f-010-36), and how each theme gap closes (f-010-9 to f-010-12, f-010-24, f-010-35) |

Overall: 3 of 10, the lowest of passes 1 to 6.

Already in place and to be reused: the theme's two layouts, `NavigationLink`, `AvatarMenu`, `Snackbar`, the width roles and the palettes. Outside this review: the theme's colour values and the contrast of each palette, which test DC-12 measures on the running application.

### layouts.AdminLayout

| Element | Component chosen | Better one found |
|---|---|---|
| `layout_shell` | `NavigationRailLayout`, expressive, a drawer on a phone | None better (`NavigationDrawerLayout` takes more room on a medium window; `NavigationBar` holds three to five places); corrected: f-010-1 |
| `text_business_name` | `Text` | None better (`Heading` would compete with the page title) |
| `img_logo` | `Image` | None better (`Avatar` crops a picture to a circle and is for people) |
| `nav_queue`, `nav_dashboard`, `nav_inbox`, `nav_contacts`, `nav_leads`, `nav_calendar`, `nav_services`, `nav_knowledge`, `nav_policies`, `nav_analytics`, `nav_settings`, `nav_help` | `NavigationLink` | None better (`NavigationBar` holds three to five places; their icons: f-010-36) |
| `tooltip_switch` | `components.TooltipSwitch` | None better (reviewed under f-006) |
| `help_menu` | `components.HelpMenu` | None better (reviewed under f-006) |
| `ibtn_dashboard` | `IconButton` | None better (a `Button` with words takes the room of the app bar) |
| `avm_account` | `AvatarMenu` | None better |
| `mnu_account`, `mnu_signout`, `mnu_setup` | `MenuItem` | None better |
| `div_setup`, `div_other` | `Divider` | None better (a `Heading` or `Text` would add words to a list that names itself); added: f-010-8 |

- **Controls:** all three are placed; the tooltips switch and help videos sit in the app bar with the dashboard button and the account menu. The theme hides that bar on wide windows, so there none of them shows (f-010-35). Every link, button and menu row has a tooltip key.
- **Accessibility:** keyboard: links, and where the app bar shows (f-010-35) its buttons and menus, are reachable; the narrow-screen menu button is not (f-010-9). The rail's own button carries an English name (f-010-30). Focus: the theme shows it. Names of icon-only buttons: missing (f-010-10). Target size: f-010-9, f-010-11. State by colour alone: the open page has a filled indicator and the count is a number: passed. Motion: the theme follows the reduced-motion setting. Contrast: theme roles only. Error texts: none on this form. Text alternative of the logo: missing (f-010-33).
- **Other checks:** no filled button; text styles are theme roles; the layout sets no width, its pages do; empty state: not applicable, the layout lists no record; phrase keys: every visible text has one; longer languages: the drawer holds them, a rail cuts long labels until the theme wraps them (f-010-1); the nine parts are present, with the gaps of f-010-4, f-010-5 and f-010-7. Applying the saved palette at page load: f-010-17.
- **Screen check:** `avm_account` has no action of its own because a click opens the theme's menu, whose three rows have their actions. `get_my_account` is "own" while the layout is open to all team roles: the layout shows only the caller's own name and photo. No fault in either.
- **Access:** team roles all, Customer and SignedOut none, as the access matrix.
- **Parts added by the corrections:** the two dividers take no focus and hold no text, so they need no tooltip or name.

### layouts.CustomerLayout

| Element | Component chosen | Better one found |
|---|---|---|
| `layout_shell` | `NavigationDrawerLayout` | None better among the two theme layouts (f-010-12) |
| `img_business_logo` | `Image` | None better |
| `text_business_name` | `Text` | None better |
| `help_menu` | `components.HelpMenu` | None better |
| `flow_footer` | `FlowPanel` | None better (`Toolbar` holds actions, not footer text) |
| `lnk_policy` | `Link` in a `RepeatingPanel` | None better |
| `text_contact` | `Text` | None better for text; for tapping see f-010-14 |
| `rp_policies` | `RepeatingPanel` (standard) | None better (`DataGrid` needs columns to compare; `ListItem` rows make a list out of a footer line) |
| `lnk_phone`, `lnk_email` | `Link` | None better (`Button` competes with the page's action; `Chip` is a button; `Text` cannot be tapped); added: f-010-14 |

- **Controls:** help videos placed; on wide windows the theme hides the app bar, and they do not show (f-010-35). No tooltips switch and no dashboard button, as UI Standards 12 sets for an application without customer sign-in.
- **Accessibility:** keyboard: the footer links are reachable. Focus: the theme's. Icon-only buttons: the help control (f-010-10). Target size: f-010-13. State by colour alone: none. Motion and contrast: the theme's. Error texts: none. Text alternative of the logo: missing (f-010-33).
- **Other checks:** no button; text styles are theme roles; no width of its own; `FlowPanel` wraps by itself; empty state: with no published policy the footer shows no link, which is the normal state of a footer, not an empty list; phrase keys present; nine parts held, gaps f-010-15, f-010-31 and f-010-34. Longer languages: the footer row wraps. Applying the palette and mode: f-010-17.
- **Screen check:** no point raised.
- **Access:** all roles, as the access matrix.
- **Parts added by the corrections:** `lnk_phone` and `lnk_email` are reached with Tab, each has its words and its tooltip key, and the role `footer-links` gives the 44 px touch area (f-010-13).

### layouts.BlankLayout

| Element | Component chosen | Better one found |
|---|---|---|
| `layout_shell` | `NavigationDrawerLayout` | None better among the two theme layouts (f-010-12) |
| `help_menu` | `components.HelpMenu` | None better |

- **Controls:** help videos placed, as UI Standards 12 item 2 sets for this layout; on wide windows the theme hides the app bar, and they do not show (f-010-35).
- **Accessibility:** the help control's name (f-010-10); the menu button of an empty drawer (f-010-9, f-010-12); target size of the help button (f-010-11); keyboard and focus: the theme's; no text, error, state or motion of its own.
- **Other checks:** no button or text; no width of its own; empty state: shows no data; its purpose disagrees with UI Standards (f-010-16). Nine parts present; no `wrap_on` needed. Applying the saved palette at page load: f-010-17.
- **Screen check:** no point raised.
- **Access:** all roles, as the access matrix.

### layouts.ErrorLayout

| Element | Component chosen | Better one found |
|---|---|---|
| `layout_shell` | `NavigationDrawerLayout` | None better among the two theme layouts (f-010-12) |
| `help_menu` | `components.HelpMenu` | None better |
| `hdg_heading` | `Heading` | None better (its `icon` property is unused: f-010-20) |
| `text_body` | `Text` | None better |
| `btn_home` | `Button` (filled) | None better |
| `col_content` | `ColumnPanel` (standard) | None better (the theme has no container component; `PaneLayout` is for two panes); added: f-010-21 |
| `btn_retry` | `Button` (outlined) | None better (a text button would hide a way on; `IconButton` has no words; `SplitButton` needs related actions); added: f-010-18 |
| `btn_sign_in` | `Button` (outlined) | None better (a text button would hide a way on; `IconButton` has no words; `SplitButton` needs related actions); added: f-010-19 |

- **Controls:** help videos placed; on wide windows the theme hides the app bar, and they do not show (f-010-35).
- **Accessibility:** keyboard: the button is reachable. Names: the help control (f-010-10). Target size: f-010-11. Error state without icon: f-010-20. Error text: f-010-18. Contrast and motion: the theme's.
- **Other checks:** one filled button; `headline-large` and `body-medium`; width stated in the form table but carried by no element (f-010-21); empty state: shows no data; phrase keys present; no page load action (f-010-17). One column, no `wrap_on` needed; longer texts wrap.
- **Screen check:** no point raised.
- **Access:** all roles, as the access matrix.
- **Parts added by the corrections:** `btn_retry` and `btn_sign_in` are reached with Tab after `btn_home` and have their tooltip keys; both are outlined, so `btn_home` stays the one filled button. `text_body` has `live` True, so the error is spoken (f-001-14).

### settings.ThemeTab

| Element | Component chosen | Better one found |
|---|---|---|
| `rp_palettes` | `RepeatingPanel` in `rg_palettes` | None better (`Carousel` shows pictures) |
| `text_palette_fit` | `Text` | None better |
| `btn_sample_filled` | `Button` (filled), `sample` | None better; corrected: f-010-23, f-010-25 |
| `btn_sample_outlined` | `Button` (outlined), `sample` | None better; corrected: f-010-23 |
| `lnk_sample` | `Link`, `sample` | None better; corrected: f-010-23 |
| `hdg_sample_heading` | `Heading` | None better |
| `btn_save` | `Button` (filled) | None better (`SplitButton` and `FloatingActionButton` add nothing) |
| `btn_cancel` | `Button` (outlined) | None better (`Button` (text) breaks UI Standards section 8 item 8); corrected: f-010-29 |
| `flow_palettes` | `FlowPanel` (standard) | None better (the theme has no container component; `PaneLayout` is for two panes); added: f-010-22 |
| `rg_palettes` | `RadioGroupPanel` | None better (`ButtonGroup` shows words in a row, not cards; `DropdownMenu` hides the colours; `Chip` holds no samples); added: f-010-22 |
| `card_palette` | `Card` with `CardContentContainer`, `palette` | None better (`InteractiveCard` has no chosen state; `ListItem` is one row; `Carousel` shows pictures); replaces `InteractiveCard`: f-010-22, f-010-24 |
| `rb_palette` | `RadioButton` | None better (`Checkbox` allows several; `Switch` is for on or off); it is also the card's title, in place of a `Heading`: f-010-22 |
| `col_swatch` | `ColumnPanel` (standard), role `palette-swatch` | None better (`Image` is a fixed picture, `Chip` a button, `Badge` a count); added: f-010-24 |

The save confirmation is a `Snackbar`, named in the action table: none better.

- **Controls:** the tab sits inside `settings.SettingsForm` on the admin layout, which holds the three controls (shown at every width once f-010-35 is corrected). Tooltips on the card, Save and Cancel; none on the three samples (f-010-23).
- **Accessibility:** keyboard: the choice cannot be made (f-010-22). Selected state: not shown (f-010-22). Focus: the theme's. Target size: f-010-11. Contrast: test DC-12 covers every palette. Motion: the theme's. Error texts: none stated (f-010-28).
- **Other checks:** one filled button; `title-medium`, `body-small`, `headline-small`; the settings width comes from the Settings page; card width and grid not stated (f-010-26); empty state: eight fixed palettes, one selected; phrase keys present, longer languages wrap inside a card; nine parts held, gap f-010-34.
- **Screen check:** the three samples have no tooltip: a fault, f-010-23.
- **Access:** Owner and Manager, as f-010 scope rule 3, `set_palette` and the access matrix.
- **f-010 scope:** eight palettes: met; who chooses: met; applies on every layout: not on the error page (f-010-17); preview before save: met; cancel: met; what each card shows: not met (f-010-22, f-010-24, f-010-25); selector content names the business each palette suits: partly met (f-010-32); starting mode `system` and no mode setting: met on the admin, blank and theme screens, not stated on the customer and error layouts (f-010-17); status colour always with a word: met (`UsersForm`; see D-2); no styling of the application's own: met.
- **Parts added by the corrections:** the group is one stop for Tab and the arrow keys move the choice; the chosen palette is marked by the filled radio button, not by colour alone; `rb_palette` has its name as text and its tooltip key; `col_swatch` repeats what the name says and needs no text of its own.

### Findings

| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
| f-010-1 | AdminLayout, Form and Elements | `layout_shell` | The team menu is a drawer on wide and narrow screens. Two sides: the screen's reason is that a drawer holds more than the 3 to 7 places of a rail; the architecture reference asks for a rail on wide screens and a drawer on narrow ones, and the specification table names a rail for the admin interface. UI Standards allows either layout. The theme's expressive rail answers the screen's reason: it expands to full labels on wide windows and leaves more room for content on medium ones | architecture reference section 9; spec-anvil-spec-table 1.4; NavigationRail.md sections 1 and 4; spec-ui-standards section 7 item 5 | `NavigationRailLayout` with `rail_style` `expressive`, `rail_adaptive` True and `navigation_rail_collapse_to` `modal_navigation_drawer` and `show_sidesheet` False, so that no empty side sheet stands beside the pages; the app bar controls in slot `slot_2`, the business name in `slot_4`, in the app bar that f-010-35 shows at every width. An expanded rail cuts a long label, and labels wrap or grow and are never cut (spec-translation section 5; f-006 scope rule 13). Change `m3-custom-theme`: a `NavigationLink` in the rail, collapsed or expanded, and in its drawer wraps its label onto further lines, so that every label of the five languages shows in full | High | Yes: what the screen shows or does |
| f-010-2 | AdminLayout, note on links; Elements | The navigation links | Two sides: the architecture reference lists Action queue, Inbox, Contacts, Bookings, Follow-ups, Knowledge, Dashboard, Settings; the screen has twelve links, puts Dashboard second, says Calendar for Bookings, adds Leads, Services, Policies, Analytics and Help, and has no Follow-ups link. Every added link leads to a form of the requirement index. No ticket builds a follow-ups page: ticket 28 builds only its settings, and a follow-up that waits for approval shows in the action queue (UF-15) | architecture reference section 9; requirement-index; user-flows UF-15; spec-ui-standards section 11 item 2 | Keep the screen's links and correct architecture reference section 9 to them, with no Follow-ups link. State under Elements the roles of each link, as the access matrix's forms give them: Action queue, Dashboard, Inbox, Leads, Calendar, Knowledge and Help for every team role; Contacts for Owner, Manager and Admin; Services, Policies, Analytics and Settings for Owner and Manager | High | Yes: what the screen shows or does |
| f-010-3 | AdminLayout, Actions | `nav_dashboard` | Only the icon button remembers the page it was opened from. A dashboard opened by the menu link has nowhere for its Return button to go | spec-ui-standards section 12 item 5 | The link and the button open the dashboard the same way, both remembering the page | High | Yes: Return works after the menu link |
| f-010-4 | AdminLayout, Elements, Data and Actions | `nav_queue` badge | The count of waiting items has no data row and no server function; the page load calls none that returns it | spec-ui-standards section 14.1 items 3 and 4; NavigationLink `badge` (default False) | Under Data, `nav_queue` badge: table `action_queue`, the count of the open rows within the user's role. The page load also calls `list_items` with no filter, as `ActionQueueForm` does on its page load, which gives the open items within the role. While there are items, `nav_queue` has `badge` True and `badge_count` their number; with none, `badge` False | High | Yes: what the screen shows or does |
| f-010-5 | AdminLayout, Elements and Actions | `mnu_setup` | "Only while setup is in progress" has no source: setup is in progress while `business_profile.onboarding_status` is `in_progress`, and no function of the page load returns that column. An open step does not say it: a skippable step can stay open when setup is completed | spec-ui-standards section 14.1 items 3 and 4; f-003 specification 1.2 items 2 and 6 | Data: `mnu_setup`, table `business_profile`, column `onboarding_status`. For an Owner the page load also calls `get_wizard`, which also returns `onboarding_status`; the row is hidden until it arrives and shows only while it is `in_progress`. `get_wizard` is wired with the f-003 ticket that builds it; until then the row stays hidden. Corrected with it: the `get_wizard` entry of the f-003 specification section 2 and its access matrix entry | High | Yes: what the screen shows or does |
| f-010-6 | AdminLayout, Actions | The navigation links | Nothing says what the menu shows until the role is known, so a link the role may not use can appear and then vanish | Loading state (plan-design-review pass 2); spec-ui-standards section 11 item 2 | The links are hidden until the role has arrived | High | Yes: links appear after the role is known |
| f-010-7 | AdminLayout, Elements | `img_logo` | No place is stated for the logo | spec-ui-standards section 14.1 item 2 | State slot `slot_4`, before the business name, with `height` 40; the app bar that holds the slot shows at every width (f-010-35) | High | No |
| f-010-8 | AdminLayout, Elements | The navigation links | Twelve places in one unbroken list: daily work, set-up pages and Help look alike | Design hierarchy (plan-design-review pass 1) | Keep the order and add the `Divider` `div_setup` after `nav_calendar` and the `Divider` `div_other` after `nav_policies`: daily work, then set-up of services and texts, then analytics, settings and help | Low | Yes: what the screen shows or does |
| f-010-9 | All four layouts, Elements | The theme's menu button and narrow-screen drawer | The button that opens the menu on a narrow screen is a `div` with an icon: it takes no keyboard focus, has no name and is smaller than 44 px; the open drawer does not hold focus and Escape does not close it. Seen in the theme's source | spec-ui-standards section 13 items 2, 3, 4 and 8 | Change `m3-custom-theme`: a real button with a name and a 48 px target; the modal drawer holds focus and closes on Escape | High | Yes: what the screen shows or does |
| f-010-10 | AdminLayout, Elements; applies to every icon-only control of the application | `ibtn_dashboard`, `avm_account`, `ibm_help`, `ibm_row` | No name that says what the button does. The theme's tooltip is a separate box that is not linked to its button, so it gives no name, on or off. The key `nav.dashboard.button` is used by no element. Seen in the theme's source | spec-ui-standards section 13 item 4 | Change `m3-custom-theme`: icon buttons and icon menus take a `label` property, their name for screen readers, which stays when tooltips are off. The screens then set it: `ibtn_dashboard` `nav.dashboard.button`, `avm_account` the new key `nav.account.menu` "Account", `ibm_help` `help.menu.button`, `ibm_row` `users.row.menu` | High | Yes: what the screen shows or does |
| f-010-11 | Every form with a standard `Button` or `IconButton` | Buttons | The theme draws them 40 px high, with no larger touch area. Seen in the theme's source | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a 48 px touch area on standard buttons and icon buttons | High | Yes: what the screen shows or does |
| f-010-12 | CustomerLayout, BlankLayout, ErrorLayout, Form | `layout_shell` with an empty `navigation` slot | The theme keeps a 360 px drawer column from 980 px width even when it holds nothing, and shows a menu button that opens an empty drawer below that. Sign-in and public pages sit off centre. Seen in the theme's source | spec-ui-standards section 7 item 8 (centred card) | Change `m3-custom-theme`: a layout with an empty navigation slot shows no drawer and no menu button | High | Yes: what the screen shows or does |
| f-010-13 | CustomerLayout, Elements | `lnk_policy` | A footer text link is about 20 px high and no spacing is stated | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a role `footer-links` on a `FlowPanel` gives each `Link` in it a 44 px touch area and 8 px between links; `flow_footer` then takes the role, and no form holds a spacing value | High | Yes: what the screen shows or does |
| f-010-14 | CustomerLayout, Elements | `text_contact` | A visitor on a phone cannot tap the telephone number or the email address | Journey (plan-design-review pass 3) | Add `lnk_phone` (`tel:`, tooltip "Call this number.", key `public.footer.phone.link.tooltip`) and `lnk_email` (`mailto:`, tooltip "Write an email.", key `public.footer.email.link.tooltip`), both in `flow_footer`, whose `footer-links` role (f-010-13) spaces them; `text_contact` keeps the address | Low | Yes: they open the phone or mail application |
| f-010-15 | CustomerLayout, Elements | `help_menu`, `flow_footer`, `img_business_logo` | No slot is stated; the other layouts put the help control in `app_bar_links` | spec-ui-standards section 14.1 item 2 | State slot `app_bar_links` for `help_menu`, slot `app_bar_title` for `img_business_logo`, before `text_business_name`, and `flow_footer` below the layout's content area; the app bar that holds the two slots shows at every width (f-010-35) | High | No |
| f-010-16 | BlankLayout, Form and User Flows | Purpose and the UF-10 row | Two sides: the screen says this layout frames the web form and the chat placed on the client's site; UI Standards says a server-served page sits on no layout, and the requirement index lists both as server-served pages | spec-ui-standards section 12 item 2; requirement-index | Take the web form and chat out of the purpose and remove the UF-10 row | High | No |
| f-010-17 | All four layouts, Actions | Page load | No layout states the order that shows the saved palette with no flash: `apply_saved` first. ErrorLayout has no page load, so the saved palette and the device's mode are not applied when the error page is the first page; CustomerLayout's page load names the palette and not the mode. No layout sets the page's `lang` attribute, so a screen reader can read the page as the wrong language | f-010 scope rules 4 and 5; f-010 specification 1.2; spec-ui-standards section 13 item 1 (WCAG 2.2, 3.1.1); f-006 specification 1.1 | The page load of each of the four layouts runs these start-up calls in this order: 1 `m3x_theming.apply_saved()`; 2 `m3x_theming.set_menu_style("standard")` (D-1); 3 `m3x_motion.set_scheme("standard")` (D-3); 4 `m3x_theming.set_palette` with the value of `get_palette`; 5 `m3x_theming.set_mode("system")`; 6 the page's `lang` attribute is set, by the cases of f-006 specification 1.1: on CustomerLayout, the public pages, the business language; on AdminLayout, BlankLayout and ErrorLayout, for a signed-in user (`get_my_account` answers), the `language` it returns; signed out on BlankLayout, which frames the sign-in and set-password screens, the browser's language (`anvil.js.window.navigator.language`, its first two letters) when `get_offered_languages` lists it, otherwise the business language; signed out on ErrorLayout, the business language; a language no longer offered falls back to the business language, then to `en`. The business language is `app_language`, which `get_public_header` also returns. So the page load of each of the four layouts also calls `get_offered_languages`, and those of BlankLayout and ErrorLayout also call `get_public_header` and, only when a user is signed in, `get_my_account`. Corrected with it: the `get_public_header` entry of the f-004 specification section 2 and its access matrix entry. ErrorLayout gets a page load | High | Yes: the business's colours show |
| f-010-18 | ErrorLayout, Elements and Text | `text_body` | One text for three causes. After a failed load it says the page moved or is not allowed, and there is no way to try again | Interaction states (plan-design-review pass 2); spec-ui-standards section 13 item 5 | After a failed load, for a signed-in and a signed-out person alike, `text_body` shows `error.page.load.body` "The page did not load. Try again." and `btn_retry` (`Button`, outlined), `common.retry.button` "Try again", tooltip "Load the page again.", loads the page again; the buttons of f-010-19 stay beside it | High | Yes: a retry |
| f-010-19 | ErrorLayout, Actions and Text | `btn_home`, `error.page.body` | A visitor on a public page is sent to the team's sign-in page and told about "your account" | architecture reference section 9 (customers never see the team application) | A signed-out person may be a visitor or a team member whose session has ended, and the page cannot tell them apart. When no user is signed in, `btn_home` opens the public booking page (`/book`, architecture reference section 9), and `btn_sign_in` (`Button`, outlined), `error.page.signin.button` "Team sign in", tooltip "Sign in as a member of the team.", opens the sign-in page. When the page was not found or not allowed, `text_body` shows a signed-out person `error.page.visitor.body` "It may have moved. Go to the start page." and a signed-in user `error.page.body`; after a failed load it shows the text of f-010-18 | Medium | Yes: where a visitor lands |
| f-010-20 | ErrorLayout, Elements | `hdg_heading` | The error state has no icon | spec-ui-standards section 13 item 6 | Give the heading the icon `mi:error` | High | Yes: what the screen shows or does |
| f-010-21 | ErrorLayout, Elements | The content column | 900 px is stated, but no element carries the width role | spec-ui-standards section 7 item 8 | Add the outer `ColumnPanel` with role `width-public`, named `col_content` | High | No |
| f-010-22 | ThemeTab, Elements | `icard_palette` | The theme's `InteractiveCard` takes no keyboard focus and has no selected state, so the palette cannot be chosen by keyboard and nothing marks the one in use. Seen in the theme's source | spec-ui-standards section 13 items 2 and 6; section 3 item 1 | A `Card` `card_palette` for each palette with a `RadioButton` `rb_palette` carrying its name (its `value` the palette's code) and the card's tooltip, all inside one `RadioGroupPanel` `rg_palettes` around `rp_palettes`; the handler `rg_palettes_change` calls no server function and previews the chosen palette with `m3x_theming.set_palette`. `rg_palettes` shows the saved palette as selected at page load and after Cancel. `icard_palette`, `hdg_palette_name` and `icard_palette_click` go | High | Yes: what the screen shows or does |
| f-010-23 | ThemeTab, Elements | `btn_sample_filled`, `btn_sample_outlined`, `lnk_sample` | Samples are live controls with no tooltip and no action, inside a card that is itself clickable: three extra Tab stops on each of eight cards | spec-ui-standards section 12 item 3; section 13 item 2 | Change `m3-custom-theme`: `Button` and `Link` take a `sample` property that draws them as enabled, out of the Tab order, with no click and no tooltip; the three samples then set it | High | Yes: what the screen shows or does |
| f-010-24 | ThemeTab, Elements | The palette cards | No swatch, and the theme applies a palette to the whole page only, so all eight cards show the colours of the palette in use. Seen in the theme's source | f-010 scope rule 8 | Change `m3-custom-theme`: `Card` takes a `palette` property that colours that card only, and a role `palette-swatch` shows the palette's main colours. Each `card_palette` (f-010-22) then sets `palette` and holds the `ColumnPanel` `col_swatch` with role `palette-swatch` | Medium | Yes: each card shows its own colours |
| f-010-25 | ThemeTab, Elements | `btn_sample_filled` | Two sides: the scope asks for a filled and an outlined sample button; the screen shows a tonal one because a screen may have one filled button. A tonal button does not show the palette's main button colour | f-010 scope rule 8; spec-ui-standards section 8 item 1 | Draw `btn_sample_filled` filled, as a sample (f-010-23); it is no button of the screen, so "Save" stays the one filled button | Medium | Yes: what the screen shows or does |
| f-010-26 | ThemeTab, Elements | `card_palette` (f-010-22), `rp_palettes` | No card width; how eight cards lie on wide and narrow screens is not said | spec-ui-standards section 7 item 8 | Role `width-grid-card` on each `card_palette`. Change `m3-custom-theme`: a role `items-wrap` lays a `RepeatingPanel`'s items side by side and wraps them; `rp_palettes` then takes it | High | Yes: what the screen shows or does |
| f-010-27 | ThemeTab, Actions | The preview | Nothing says what happens to an unsaved preview when the user leaves the tab; it stays on screen and looks saved | f-010 specification 1.3; spec-ui-standards section 8 item 12 | Leaving the tab without Save restores the saved palette | High | Yes: an unsaved preview ends |
| f-010-28 | ThemeTab, Actions and Text | `btn_save` | Only success is stated. A refused save (`demo_read_only`, `not_allowed`) has no message | Interaction states (plan-design-review pass 2); f-010 specification section 2; spec-ui-standards section 8 item 10 | A `Snackbar` for each error of `set_palette`: `demo_read_only` `common.demo_read_only.error` "The demo cannot be changed. Make changes in your own account."; `not_allowed` `common.action.refused.error` "You cannot do this. Reload the page and try again."; `unknown_palette` `settings.palette.unknown.error` "These colours are not available. Choose another." | High | Yes: a message |
| f-010-29 | ThemeTab, Elements | `btn_cancel` | Two sides: the specification table lists Cancel as a secondary, outlined button; the screen draws it as a text button, which UI Standards keeps for low-emphasis actions | spec-anvil-spec-table 2.3; spec-ui-standards section 8 item 1 | Outlined | High | Yes: what the screen shows or does |
| f-010-30 | AdminLayout, Elements (with f-010-1) | The expressive rail's menu button | The theme names it "Expand navigation" and "Collapse navigation" in English for screen readers, in every language. Seen in the theme's source | spec-translation sections 2 and 5 | Change `m3-custom-theme`: `NavigationRailLayout` takes the properties `expand_label` and `collapse_label`; the layout then sets `nav.rail.expand.button` "Expand navigation" and `nav.rail.collapse.button` "Collapse navigation" | High | Yes: what the screen shows or does |
| f-010-31 | CustomerLayout, Data | `lnk_policy`, `text_contact` | "Title and address" and "address columns" name no columns, and `get_published_policies` returns no slug for the link's route `/legal/{slug}` | spec-ui-standards section 14.1 item 3 | Name `policies.name` and `policies.slug`, and `business_profile.address_line_1`, `address_line_2`, `city`, `country`, `postal_code`; `get_published_policies` also returns `slug`, and the f-026 specification entry and the access matrix entry of that function are corrected with it | High | No |
| f-010-32 | ThemeTab, Text | `palette.fit.*` | Several texts leave out kinds of business that the feature says a palette suits, so a client of those kinds is not guided | f-010 specification 1.1; f-010 scope rule 8 | `palette.fit.warm_coral` "Salons, spas, lifestyle, beauty"; `.calm_teal` "Fitness, wellness, physiotherapy, health services"; `.sophisticated_purple` "Executive coaching, premium consulting, high-end services"; `.sky_blue` "IT support, online tutors, digital and remote services"; `.forest_green` "Gardeners, trades, outdoor and sustainability services, financial advisers"; `.desert_rose` "Aestheticians, make-up artists, photographers, event planners"; `.default` stays | Medium | Yes: what the screen shows or does |
| f-010-33 | AdminLayout and CustomerLayout, Elements | `img_logo`, `img_business_logo` | Neither logo has a text alternative stated | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.1.1) | Set `alt_text` to empty on `img_logo` and on `img_business_logo`: the business name stands beside each as text (f-010-7, f-010-15) and says the same | High | Yes: what the screen shows or does |
| f-010-34 | CustomerLayout and ThemeTab, Elements | The containers of `lnk_policy` and `rp_palettes` | Each container stands only inside another element's row, with no row and no name | spec-ui-standards section 14.1 item 2; spec-nomenclature section 1.6 | List on CustomerLayout the `RepeatingPanel` `rp_policies`, in `flow_footer`, whose item template holds `lnk_policy`; list on ThemeTab the `FlowPanel` `flow_palettes`, which holds `rg_palettes` (f-010-22) around `rp_palettes` | High | No |
| f-010-35 | All four layouts, Elements | The top app bar (slots `app_bar_title`, `app_bar_links`, `slot_4`, `slot_2`) | The theme hides the top app bar and shows it only on narrow windows: at 980 px and narrower under `NavigationDrawerLayout`, at 600 px and narrower under `NavigationRailLayout` with the modal drawer. So on a desktop no layout shows the help videos, and the admin layout shows no tooltips switch, Dashboard button, account menu with Sign out, business name or logo. Seen in the theme's source | spec-ui-standards section 12 items 1 and 2; f-006 scope rules 6 and 12 | Change `m3-custom-theme`: both layouts show the top app bar, with its title and links slots, at every window width. On wide windows it stands above the content, beside the drawer or rail, and the content begins below it; its menu button shows only where the drawer or rail is collapsed, and never with an empty navigation slot (f-010-12). The places are then: AdminLayout, `img_logo` and `text_business_name` in `slot_4`, and `tooltip_switch`, `help_menu`, `ibtn_dashboard` and `avm_account` in `slot_2`; CustomerLayout, `img_business_logo` and `text_business_name` in `app_bar_title`, `help_menu` in `app_bar_links`; BlankLayout and ErrorLayout, `help_menu` in `app_bar_links` | High | Yes: the controls, name and logo show on wide windows |
| f-010-36 | AdminLayout, Elements | The twelve navigation links | No link has an icon, so each shows the theme's default star, above all in the rail, where the icon marks the destination | NavigationRail.md section 1; base-inventory, NavigationLink (`icon`, default `mi:star`) | Set `icon`: `nav_queue` `mi:checklist`, `nav_dashboard` `mi:dashboard`, `nav_inbox` `mi:inbox`, `nav_contacts` `mi:contacts`, `nav_leads` `mi:person_search`, `nav_calendar` `mi:calendar_month`, `nav_services` `mi:design_services`, `nav_knowledge` `mi:menu_book`, `nav_policies` `mi:policy`, `nav_analytics` `mi:analytics`, `nav_settings` `mi:settings`, `nav_help` `mi:help` | Medium | Yes: what the screen shows or does |

## f-006: tooltips, help videos and application language

### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 7 | Every video of the application in one flat list (f-006-3) |
| 2 Interaction states | 5 | Failed save of the switch (f-006-14); a video that does not load (f-006-19); the menu after "Show all" (f-006-2); the player's controls (f-006-16) |
| 3 User journey | 6 | The "Watch" offer, which teaches where the question arises, is not designed (f-006-6); tooltips for a visitor not stated (f-006-9) |
| 4 AI slop risk | 10 | Three utility controls from theme components; no decoration. No hard rejection |
| 5 Design system alignment | 6 | The theme's rich tooltip is not chosen for "Watch" (f-006-6); the dialog cannot take the stated width (f-006-18) |
| 6 Responsive and accessibility | 3 | Unnamed switch, menus a screen reader cannot follow, captions, tooltips that cannot be dismissed, small targets, cut labels, a crowded phone app bar (f-006-1, f-006-4, f-006-5, f-006-8, f-006-10 to f-006-13, f-006-15); no help videos or tooltips switch on wide windows (f-010-35) |
| 7 Unresolved decisions | 7 | The screens leave these open, and each finding settles one: how the "Watch" offer is reached by keyboard and on a touch screen (f-006-6), and which theme changes carry the accessibility gaps (f-006-4, f-006-5, f-006-8, f-006-10, f-006-11) |

Overall: 3 of 10, the lowest of passes 1 to 6.

Already in place and to be reused: `IconButtonMenu`, `MenuItem`, `Dialog`, `m3.RichTooltip`, the custom component register. Outside this review: producing the videos.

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

### components.TooltipSwitch

| Element | Component chosen | Better one found |
|---|---|---|
| `sw_tooltips` (the switch) | `Switch` | None better: `ToggleIconButton` was compared; a change of its shape does not tell a new user that tooltips are on, the switch with its word does |
| `text_tooltips` | `Text` | None better (`Heading` is for titles); listed by itself: f-006-12 |
| `flow_tooltips` | `FlowPanel` | None better (the theme has no container component); listed: f-006-12 |

- **Controls:** this is the tooltips control. It sits in the app bar of the admin layout, as the register and UI Standards 12 say; on wide windows the theme hides that bar (f-010-35). Its tooltip key is present.
- **Accessibility:** keyboard: the theme's switch is a checkbox and shows focus. Name: missing (f-006-10). Target size: f-006-11. State: the thumb's position, not colour alone. Motion and contrast: the theme's. Error text: none stated (f-006-14).
- **Other checks:** no button; no width of its own; container not stated (f-006-12); longer languages: the word is short, the app bar is tight (f-006-13); empty state: a value always shows; phrase keys present; nine parts present.
- **Screen check:** no point raised.
- **Access:** own, for team roles, as the access matrix and `update_my_account`.

### components.HelpMenu

| Element | Component chosen | Better one found |
|---|---|---|
| `ibm_help` | `IconButtonMenu` | None better |
| `mnu_video` | `MenuItem` | None better (`ListItem` in a `Dialog` or `BottomSheet` would leave the app bar pattern) |
| `mnu_all` | `MenuItem` with `selected` | None better |
| `mnu_none` | `MenuItem`, disabled | None better |
| `div_page` | `Divider` | None better (it parts the groups of one menu; `Tabs` cannot stand in a menu); added: f-006-3 |
| `mnu_page` | `MenuItem`, disabled | None better (`Heading` and `Text` cannot stand among the rows of a theme menu); added: f-006-3 |

- **Controls:** this is the help control, placed on every layout; on wide windows it shows only once f-010-35 is corrected. Tooltip keys on the button, each video and "Show all"; the disabled row takes no action.
- **Accessibility:** keyboard, followed as UF-24: the button opens the menu with Enter, the arrow keys move, Enter plays, Escape closes: on a narrow window the flow completes; on a wide window the help menu and the tooltips switch are not shown, and it completes only once f-010-35 is corrected (the Help button of UF-24 is f-007's, still open). A screen reader cannot follow the rows (f-006-5). Name of the icon button: f-010-10. Target size: rows are 44 px in the `standard` menu style; the button, f-010-11. State by colour alone: f-006-1. Longer languages: f-006-4. Motion and contrast: the theme's.
- **Other checks:** no filled button; theme text styles; no width of its own; empty state: a fixed catalogue, with a row for a page without video; phrase keys present; nine parts present. No `wrap_on` applies to a menu.
- **Screen check:** no point raised.
- **Access:** all roles, as the access matrix.
- **Parts added by the corrections:** both are passed over by the arrow keys; `mnu_page` takes no action, so it has no tooltip.

### components.VideoPlayer

| Element | Component chosen | Better one found |
|---|---|---|
| `dlg_video` | `Dialog` | None better (`BottomSheet` suits choices, not a video) |
| `player_host` | Custom component with a hidden widget around `video` | None better: the theme has no video player, and the register lists it (`Carousel` shows pictures) |
| `btn_close` | `Button` (text) | None better |
| `col_video` | `ColumnPanel` (standard) | None better (the theme has no container component; `PaneLayout` is for two panes); added: f-006-18 |
| `text_video_error` | `Text` with icon, `live` True | None better (`Snackbar` leaves by itself, while the dialog stays empty); added: f-006-19 |

- **Controls:** opened from the help menu; tooltip key on Close. The video's own controls are not stated (f-006-16).
- **Accessibility:** the theme dialog holds focus and closes with Escape. Captions: f-006-15. Player controls by keyboard: f-006-16. Dialog name: f-006-17. Target size: f-010-11. Error text: f-006-19.
- **Other checks:** no filled button; width: f-006-18; empty state: opened only for a listed video; phrase keys present; nine parts present. Theme text styles; one column, no `wrap_on` needed; longer texts wrap in the dialog. The reason text of `player_host`: f-006-20. Video files set no cookies (f-006 specification 1.4).
- **Screen check:** no point raised.
- **Access:** all roles, as the access matrix.
- **Parts added by the corrections:** `text_video_error` carries an icon and a text, says what to do, and is spoken when it appears (f-001-14).

### Findings

| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
| f-006-1 | HelpMenu, Elements | `mnu_all` | "Selected" is shown by colour and corner shape only, with no icon | spec-ui-standards section 13 item 6 | `trailing_icon` `mi:check` while selected | High | Yes: what the screen shows or does |
| f-006-2 | HelpMenu, Actions | `mnu_all` | A click on a row of a theme menu closes the menu, so the changed list is not seen | f-006 scope rule 8 | Change `m3-custom-theme`: `MenuItem` takes a `keep_open` property; `mnu_all` then sets it True, so the changed list shows | Medium | Yes: the list shows at once |
| f-006-3 | HelpMenu, Actions | `mnu_video` rows under "Show all" | Every video of the application in one unbroken list | Design hierarchy (plan-design-review pass 1) | Under "Show all", group the rows by page: a `Divider` and a disabled `MenuItem` with the page's name (the page's own title or menu-link phrase key, held in the help catalogue) head each group; the `Divider` is `div_page` and the disabled `MenuItem` is `mnu_page`, one pair for each page | Medium | Yes: what the screen shows or does |
| f-006-4 | HelpMenu, Elements | `mnu_video` | A theme menu is at most 280 px wide and cuts a long row with an ellipsis, so long process names, German most of all, are not readable. Seen in the theme's source | spec-translation section 5; f-006 scope rule 13 | Change `m3-custom-theme` so that a menu row wraps; the screen states that rows wrap | High | Yes: what the screen shows or does |
| f-006-5 | HelpMenu, Elements; applies to every theme menu and drop-down of the application | The menu rows | The rows have no menu role and take no focus; the arrow keys move a colour only, so a screen reader announces nothing. Seen in the theme's source | spec-ui-standards section 13 items 1 and 2 | Change `m3-custom-theme`: menu and menu-item roles, and focus on the highlighted row | High | Yes: what the screen shows or does |
| f-006-6 | Each form that lists a help video (requirement index); VideoPlayer, note | The "Watch" offer | No element of any screen says how a tooltip offers "Watch". The theme's plain tooltip is text only and goes when the pointer leaves, so it cannot hold it; a touch screen has no pointer to rest | f-006 scope rule 14; specification 1.3 item 3; spec-ui-standards section 3 item 1 | One rule: on a form that lists a help video, every element of that form that has a tooltip takes the theme's `m3.RichTooltip` in place of the plain tooltip, its text the element's tooltip key, `action_text` `tooltip.watch.action` and `on_action` opening `components.VideoPlayer` with the video that the requirement index lists for the form. Where the index lists two videos for a form, the second plays on the elements that carry out what its key names (for example `calendar_connect`: connecting and disconnecting a calendar) and the first on every other element. The four layouts, HelpMenu and VideoPlayer list no video; TooltipSwitch lists `tooltips_switch`, so the rule applies to `sw_tooltips`. Change `m3-custom-theme`: from the component, Tab reaches the action, Escape closes the tooltip, and a long press shows it on a touch screen | High | Yes: a Watch action on tooltips |
| f-006-7 | TooltipSwitch, Actions | `sw_tooltips` | Nothing says how the switch reaches tooltips attached in code (`m3.RichTooltip`, used on date fields and others) | spec-ui-standards section 12 items 1 and 3 | State that one shared function sets plain and rich tooltips by the switch | High | Yes: what the screen shows or does |
| f-006-8 | Every form with a tooltip | The theme's tooltip | It cannot be dismissed with Escape and vanishes when the pointer moves onto it. Seen in the theme's source | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.4.13) | Change `m3-custom-theme`: Escape hides the tooltip and it stays while the pointer is on it | High | Yes: what the screen shows or does |
| f-006-9 | TooltipSwitch, Form | Tooltips for a visitor | Nothing says whether a signed-out person, who has no saved choice, sees tooltips | spec-ui-standards section 12 items 1 and 3 | State that a visitor sees tooltips | High | Yes: what a visitor sees |
| f-006-10 | TooltipSwitch, Elements | `sw_tooltips` | The switch has no name: the word beside it is a separate component, not linked to it | spec-ui-standards section 13 items 1 and 4 | Change `m3-custom-theme`: `Switch` takes a `label` property, its name for screen readers; the screen then sets it to `tooltip.switch.label` | High | Yes: what the screen shows or does |
| f-006-11 | TooltipSwitch, Elements | `sw_tooltips` | The theme's switch is 32 px high. Seen in the theme's source | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a 48 px touch area | High | Yes: what the screen shows or does |
| f-006-12 | TooltipSwitch, Elements | `sw_tooltips` | One row stands for two components; the word and the container that holds both are not listed | spec-ui-standards section 14.1 item 2 | List three elements: the container `flow_tooltips` (`FlowPanel`), the switch `sw_tooltips` (`Switch`) and the word `text_tooltips` (`Text`) | High | No |
| f-006-13 | TooltipSwitch, Form | The app bar of the admin layout | On a phone the app bar holds the menu button, logo, business name, the word and switch, two icon buttons and the avatar; nothing says how they fit | spec-translation section 5; spec-ui-standards section 6 item 1 | Change `m3-custom-theme`: a role `app-bar-label` hides a `Text` on a compact window; `text_tooltips` then takes it, and the switch keeps its name (f-006-10). The form sets no breakpoint of its own | High | Yes: what the screen shows or does |
| f-006-14 | TooltipSwitch, Actions | `sw_tooltips_change` | Only success is stated | Interaction states (plan-design-review pass 2); spec-ui-standards section 8 item 10 | On a failed save the switch returns to its old position and a `Snackbar` shows `tooltip.switch.failed.error` "Not saved. Try again." | High | Yes: a message |
| f-006-15 | VideoPlayer, Actions | `player_host` | A subtitle track is given only with the English fallback; a video in the user's own language has no captions | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.2.2); f-006 scope rule 9 | Every help video has a caption track in its own language. `player_host` adds the `track` from `https://media.mybizz.live/help/subtitles/{language}/{video_key}.vtt`, where `{language}` is always the user's language (the language of the screen that opens the video, f-006 specification 1.1). Where the video of that language plays, the user can turn the track on; where the English file plays instead, the track of the user's language shows from the start (f-006 scope rule 9). Corrected with it: f-006 specification 1.4 item 3 | High | Yes: captions |
| f-006-16 | VideoPlayer, Elements and Actions | `player_host` | Nothing says that the video has its controls (play, pause, volume, captions), whether it starts by itself, or that it stops when the dialog closes | spec-ui-standards section 13 item 2 | State that the `video` element shows the browser's controls (`controls`), starts when the dialog opens and stops when it closes | High | Yes: playing can be controlled |
| f-006-17 | VideoPlayer, Elements | `dlg_video` | No headline, so the dialog has no name and the user is not told which video plays | spec-ui-standards section 13 item 1 | The process name as the dialog's headline | High | Yes: what the screen shows or does |
| f-006-18 | VideoPlayer, Form | `dlg_video` | 640 px is stated, no element carries the width role, and the theme's dialog is at most 560 px | spec-ui-standards section 7 item 8 | An outer `ColumnPanel` with role `width-modal-detail`, named `col_video`. Change `m3-custom-theme`: a `Dialog` that holds a `width-modal-detail` panel grows to 640 px | High | Yes: what the screen shows or does |
| f-006-19 | VideoPlayer, Actions | `form_show` | Nothing is shown when neither file loads | Interaction states (plan-design-review pass 2); spec-ui-standards section 8 item 10 | The dialog shows `text_video_error` (`Text`) with icon `mi:error`, `video.player.failed.error` "The video cannot be played now. Try again.", and the VideoPlayer row of the custom component register (`docs-local/design/app1/custom-component-register.md`) names the theme's `Text` too | High | Yes: a message |
| f-006-20 | VideoPlayer, Elements | `player_host` | The reason text is broken: a sentence ends and the next begins without a capital | docstd-screens-model, Elements | "… a plain HTML5 player; it is listed in the custom component register" | Low | No |

## f-001: accounts, roles and sign-in

Two corrections were carried out in another form than the finding proposes. For f-001-9 the Owner registers two devices and the server removes the other kind of second factor with them (`add_second_device`), so there is no `remove_other_factors`. For f-001-25 the Cancel button of each asking dialog is named `btn_do_cancel`.

### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 6 | Sign-in does not say whose sign-in it is (f-001-12); the audit trail shows codes and row numbers (f-001-33, f-001-34); roles are not explained where they are given (f-001-26) |
| 2 Interaction states | 3 | No way to choose a role, no wrong-code message, no sign-in page load, no passkey message, missing reactivation text, unshown pending email, unnamed result messages, error codes without a message, a reset request with no message, refusals for too many tries without one (f-001-1, f-001-6, f-001-7, f-001-10, f-001-24, f-001-30, f-001-41, f-001-42, f-001-43, f-001-45, f-001-47, f-001-53) |
| 3 User journey | 4 | Ways back are missing after an expired link, on the second step and on the audit trail; a phone-only user cannot scan the code; no step for the fresh sign-in, no routing by role and setup after enrolment (f-001-4, f-001-5, f-001-16, f-001-36, f-001-46, f-001-52) |
| 4 AI slop risk | 9 | Plain forms in cards that each hold one subject, a data grid, utility language. No hard rejection. The sign-in card carries no brand (f-001-12) |
| 5 Design system alignment | 6 | A theme component for a person's picture is not used (f-001-20); widths not set (f-001-18, f-001-19); Cancel as a text button (f-001-29) |
| 6 Responsive and accessibility | 4 | Status messages not announced, a tooltip missing on two dialogs, state by colour, a loading name and date picker texts in English (f-001-14, f-001-15, f-001-25, f-001-28, f-001-44); error texts that say nothing to do (f-001-48 to f-001-51) |
| 7 Unresolved decisions | 4 | The screens leave these open, and each finding settles one: how the role is chosen (f-001-1), how a forgotten password reaches the application's own screen (f-001-3), what an Owner with the wrong kind of second factor sees (f-001-9), how the Confirm page of the email change looks (f-001-23) |

Overall: 3 of 10, the lowest of passes 1 to 6.

Already in place and to be reused: `Card`, `TextBox` with its error state, `Dialog`, `DataGrid` for the two lists, the phrase keys of the password errors. Outside this review: Anvil's own two-factor reset page and security-key prompt (spec-translation section 7).

### The flows, followed as each role

| Flow | Role | From the first screen to the last | After an error |
|---|---|---|---|
| UF-01, first time | Owner, Manager, Admin, Staff | Link, password, second factor, then the wizard (Owner), "setup in progress" (others) or the action queue: stops at the role read (f-001-2); after enrolment nothing routes by role and setup (f-001-52) | Expired link: no way on (f-001-4) |
| UF-01, later | Every team role | Password, second factor, action queue: completes | Wrong password and lock: one message; idle end and fresh sign-in: f-001-7 |
| UF-01 during setup | Manager, Admin, Staff | No screen for "setup in progress" (f-001-8) | — |
| UF-03 | Owner, Manager | Invite and deactivate complete; a change of role cannot (f-001-1); a change of role and inviting an Owner have no step for the fresh sign-in (f-001-46); the Owner reads the audit trail | Email not sent: resend is offered |
| UF-04, own account | Every team role | Name, phone, language and password complete; an email change has no step for the fresh sign-in (f-001-46) and ends on an undesigned page (f-001-23) | Wrong current password: message on the field |
| Lost second factor | Every role | Link by email, Anvil's reset page: completes, with no message on screen after the request (f-001-45) | An Owner who takes an authenticator app there is left without guidance (f-001-9) |
| Forgotten password | Every role | Does not reach the application's own screen (f-001-3) | A refused request for too many tries has no message (f-001-53) |
| Email confirmation | Invited user | Done by `set_password` through the emailed link (specification 1.3 item 3); no screen step | — |

No screen trusts a signed-in state or identity sent by the browser (specification 1.4 item 1), and no screen or correction shows a password, code, key, card data, prompt or AI text in the audit trail: the values of f-001-34 come from audit rows, which hold none (scope rule 21). The key of f-001-5 is shown only to the user enrolling it. The English texts follow `DESIGN.md`'s clear, calm tone, and the screens before and after sign-in are the application's own, in the language of f-006 specification 1.1.

No sign-in, reset or link message shows whether an address has an account: the wrong password, the lock, the reset request and the expired link each have one neutral text. "Another account uses this address" is shown only to a signed-in user changing their own email, as specification 1.9 sets.

### auth.LoginForm

| Element | Component chosen | Better one found |
|---|---|---|
| `card_signin` | `Card` with `CardContentContainer` | None better |
| `hdg_title` | `Heading` | None better |
| `txt_email` | `TextBox` | None better |
| `txt_password` | `TextBox` | None better |
| `btn_signin` | `Button` (filled) | None better |
| `btn_forgot` | `Button` (text) | None better |
| `txt_code` | `TextBox` | None better |
| `btn_verify` | `Button` (filled) | None better |
| `btn_passkey` | `Button` (outlined) | None better |
| `btn_reset_factor` | `Button` (text) | None better |
| `load_wait` | `LoadingIndicator` | None better |
| `text_message` | `Text` | None better for a lasting error (`Snackbar` leaves by itself); see f-001-14 |
| `img_logo` | `Image` (standard) | None better (the theme has no component that shows a stored picture; `Avatar` crops it to a circle and is for people); added: f-001-12 |
| `text_business_name` | `Text` | None better (`Heading` would compete with the page title); added: f-001-12 |
| `text_step` | `Text` | None better (`LinearProgressIndicator` shows work under way, not a step; `Tabs` would let a step be passed over); added: f-001-16 |
| `btn_back`, `btn_signout` | `Button` (outlined) | None better (a text button would hide a way on; `IconButton` has no words; `SplitButton` needs related actions); added: f-001-36, f-001-8 |
| `btn_add_passkey` | `Button` (filled) | None better (`FloatingActionButton` hides the words of the action; `SplitButton` needs related actions); added: f-001-9 |
| `btn_continue` | `Button` (text) | None better (outlined, it would stand level with the way out; it is the quiet side action); added: f-001-9 |

- **Controls:** help videos on the blank layout (`account_sign_in`). No tooltips switch: signed out. Tooltip keys on all inputs and buttons.
- **Accessibility:** keyboard: every control is reachable in order; Enter does not submit (f-001-17). Names: the inputs carry labels; the loading indicator's name is f-001-15. Target size: f-010-11. Error and result with icon and text: yes. Contrast and motion: the theme's. Error texts: f-001-6, f-001-10, f-001-11, f-001-53.
- **Other checks:** one filled button at a time; `headline-large`, `body-medium`; width: f-001-18; one column, no `wrap_on` needed; empty state: lists no data; phrase keys present; longer languages wrap in a 400 px card; no page load action (f-001-7). Language: before sign-in the browser's where offered, otherwise the business's (f-006 specification 1.1); nothing on the screen contradicts it. Also on this form: f-001-8, f-001-9, f-001-12, f-001-16, f-001-36, f-001-38, f-001-39, f-001-45, f-001-46.
- **Screen check:** two filled buttons `btn_signin` and `btn_verify`: the element table shows `btn_verify` in place of `btn_signin`, so one shows at a time. No fault.
- **Access:** all roles, as the access matrix and `sign_in`.
- **Parts added by the corrections:** each button is reached with Tab, has its words and its tooltip key. One state of the card shows at a time, so `btn_signin`, `btn_verify` and `btn_add_passkey`, all filled, never show together. The logo's `alt_text` is empty, as the name beside it says the same.

### auth.SetPasswordForm

| Element | Component chosen | Better one found |
|---|---|---|
| `card_setpw` | `Card` with `CardContentContainer` | None better |
| `hdg_title` | `Heading` | None better |
| `txt_password` | `TextBox` | None better |
| `txt_repeat` | `TextBox` | None better |
| `btn_save_password` | `Button` (filled) | None better |
| `text_factor` | `Text` | None better |
| `btn_use_passkey` | `Button` (outlined) | None better (`ButtonGroup` hides which is the main way for an Owner) |
| `btn_use_app` | `Button` (outlined) | None better |
| `img_qr` | `Image` | None better: the theme has no component for a code picture (`Avatar` crops it to a circle) |
| `txt_code` | `TextBox` | None better |
| `btn_confirm_code` | `Button` (filled) | None better |
| `text_message` | `Text` | None better; see f-001-14 |
| `text_step` | `Text` | None better (`LinearProgressIndicator` shows work under way, not a step); added: f-001-16 |
| `text_qr`, `text_key` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself); added: f-001-5 |
| `btn_copy_key` | `Button` (outlined) | None better (`IconButton` leaves a new user guessing; words say what is copied); added: f-001-5 |
| `btn_signin_page` | `Button` (outlined) | None better (a text button would hide a way on; `IconButton` has no words; `SplitButton` needs related actions); added: f-001-4 |

- **Controls:** help videos (`account_first_sign_in`); no switch. Tooltip keys on all inputs and buttons.
- **Accessibility:** keyboard: reachable; Enter does not submit (f-001-17). The code picture has no written key beside it (f-001-5). Target size: f-010-11. Error texts: f-001-6, f-001-10. Contrast and motion: the theme's.
- **Other checks:** one filled button for each step; width: f-001-18; supporting text without a key (f-001-13); empty state: lists no data; steps not shown (f-001-16); no routing after enrolment (f-001-52); nine parts present. State by colour alone: an error carries an icon and a text. `wrap_on`: one column, none needed. Longer languages wrap in the card. Language before sign-in as on the sign-in form.
- **Screen check:** two filled buttons: one for each step, never both (element reasons). `get_my_account` not allowed to SignedOut: a fault, f-001-2; not allowed to Customer: no fault, as the application creates no customer account (f-001 scope rule 6 and architecture reference section 9). `get_my_account` is "own": it returns only the caller's record; no fault.
- **Access:** all roles, as the access matrix; `set_password` as specification section 2.
- **Parts added by the corrections:** both buttons are reached with Tab and have their tooltip keys. `text_key` gives the key to a person who cannot scan, and `text_qr` says what to do with the picture, so its `alt_text` is empty.

### settings.UsersForm

| Element | Component chosen | Better one found |
|---|---|---|
| `btn_invite` | `Button` (filled) | None better (`FloatingActionButton` does not suit a list inside a settings tab) |
| `btn_audit` | `Button` (outlined) | None better |
| `dg_users` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` | None better: a list screen uses a data grid (UI Standards 7 item 8); `ListItem` rows cannot hold five values each |
| `text_status` | `Text` with icon | None better (`Chip` has no status colour) |
| `ibm_row` | `IconButtonMenu` | None better |
| `mnu_role`, `mnu_resend`, `mnu_status`, `mnu_practitioner`, `mnu_sessions` | `MenuItem` | None better |
| `dlg_invite` | `Dialog` | None better; see f-001-27 |
| `txt_name`, `txt_email` | `TextBox` | None better |
| `dd_role` | `DropdownMenu` | None better (`RadioGroupPanel` and `ButtonGroup` compared: four role names in five languages do not fit a connected row in a phone dialog) |
| `btn_send_invite` | `Button` (filled) | None better |
| `btn_cancel` | `Button` (outlined) | None better (`Button` (text) breaks UI Standards section 8 item 8); corrected: f-001-29 |
| `dlg_confirm` | `Dialog` | None better |
| `mnu_let_in` | `MenuItem` | None better (a `Button` on every row would crowd the list; the action is rare and belongs to one person) |
| `dlg_role` | `Dialog` | None better (`BottomSheet` is for choices on a phone; a field in the row would change a role by a slip); added: f-001-1 |
| `dd_new_role` | `DropdownMenu` | None better (`RadioGroupPanel` and `ButtonGroup`, as for `dd_role`); added: f-001-1 |
| `btn_change_role`, `btn_do` | `Button` (filled) | None better (`FloatingActionButton` hides the words of the action; `SplitButton` needs related actions); added: f-001-1, f-001-25 |
| `btn_role_cancel`, `btn_do_cancel` | `Button` (outlined) | None better (`Button` (text) breaks UI Standards section 8 item 8); added: f-001-1, f-001-25 |
| `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself); added: f-001-24 |

- **Controls:** a tab of Settings on the admin layout, which holds the three controls. Videos `team_invite`, `team_roles`. A tooltip is missing on the confirm button (f-001-25).
- **Accessibility:** keyboard: menus by arrows, rows not announced (f-006-5). Name of the row menu: f-010-10. Status by word, icon and colour: passed. "Takes bookings" by colour only (f-001-28). Target size: f-010-11. Contrast and motion: the theme's. Dialog focus and Escape (`dlg_invite`, `dlg_confirm`, `dlg_role`): passed, the theme's `Dialog` keeps Anvil's focus handling and closes with Escape while `dismissible` is True (Dialog.md). Error texts: email not sent says what to do; address in use and last Owner do not (f-001-48, f-001-49); the added texts are f-001-43.
- **Other checks:** one filled button on the list and one in the dialog; grid `wrap_on` mobile; widths: f-001-19; empty state: its four parts are present but it cannot show (f-001-32); phrase keys: f-001-24; data: f-001-31; result messages: f-001-41; error codes: f-001-43, f-001-47; fresh sign-in: f-001-46. Theme text styles; longer languages: buttons grow and the grid wraps, menu rows f-006-4.
- **Screen check:** `end_user_sessions` not allowed to a Manager: the screen gives `mnu_sessions` to the Owner only, as scope rule 18. Two filled buttons `btn_invite` and `btn_send_invite`: the second sits in the invite dialog, apart from the list. No fault in either.
- **Access, action by action, against scope 16 to 19, specification section 2 and the matrix:** list, invite, send again, change role, deactivate and reactivate: Owner all, Manager Admin and Staff only, as they set. Own role and status: no action. Last Owner: no action offered, and `users.last_owner.error`. Only an Owner makes or removes a Manager or an Owner. End sessions: Owner only. Fresh sign-in: role change and inviting an Owner. Takes bookings: f-001-22. Audit trail: Owner only.
- **Parts added by the corrections:** `mnu_let_in` (“Let back in”, `let_back_in`) came with the rule for a lost second factor. It shows only on an active person and never on the own row; it asks first in `dlg_confirm`, whose text says to make sure who asks; its result and its errors `not_active` and `email_not_sent` have their messages. A Manager uses it only for people of a lower rank, as f-001 specification 1.10 item 2. `dlg_role` and `dlg_confirm` hold the focus, close with Escape, and each has a headline, one filled button and an outlined Cancel. Every button, row and field has its tooltip key.

### settings.AccountForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better |
| `card_profile`, `card_password`, `card_email`, `card_booking`, `card_calendar` | `Card` with `CardContentContainer` | None better (`Tabs` would hide subjects of a short page) |
| `hdg_profile`, `hdg_password`, `hdg_email`, `hdg_booking`, `hdg_calendar` | `Heading` | None better |
| `txt_name`, `txt_phone`, `txt_old`, `txt_new`, `txt_new_email`, `txt_meeting_link` | `TextBox` | None better |
| `txt_specialisations` | `TextBox` | None better (`TextArea` compared: the field is one short line) |
| `dd_language` | `DropdownMenu` | None better |
| `btn_save` | `Button` (filled) | None better |
| `btn_password`, `btn_email`, `btn_save_booking`, `btn_connect` | `Button` (outlined) | None better |
| `btn_disconnect` | `Button` (text) | None better |
| `text_current_email` | `Text` | None better |
| `fu_photo` | `FileLoader` | None better |
| `text_calendar_state` | `Text` with icon | None better |
| `txt_new_repeat` | `TextBox`, hidden text | None better (`TextArea` cannot hide its text); added: f-001-35 |
| `card_devices` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `InteractiveCard` is for a card that is itself a button) |
| `hdg_devices` | `Heading` | None better (`Text` is not found as a heading by screen readers) |
| `text_devices` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `btn_replace_device` | `Button` (outlined) | None better (filled, it would compete with Save; text only, it would look like a side remark for a step that matters) |
| `av_photo` | `Avatar` | None better (`Image` shows nothing while there is no photo; `Avatar` shows the initials); replaces `Image`: f-001-20 |
| `text_photo_support` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself); added: f-001-21 |
| `text_photo_error` | `Text` with icon, `live` True | None better (`FileLoader` has no error state; `Snackbar` leaves by itself); added: f-001-40 |
| `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for choices, not a question); added: f-001-25 |
| `btn_do` | `Button` (filled) | None better (`FloatingActionButton` hides the words of the action; `SplitButton` needs related actions); added: f-001-25 |
| `btn_do_cancel` | `Button` (outlined) | None better (`Button` (text) breaks UI Standards section 8 item 8); added: f-001-25 |

- **Controls:** admin layout, all three. Videos `account_details`, `calendar_connect`. Tooltip keys on all inputs and buttons; the disconnect confirmation is f-001-25.
- **Accessibility:** keyboard: every control reachable. Calendar state by word and icon: passed. Target size: f-010-11. Dialog focus and Escape (`dlg_confirm`): passed, the theme's `Dialog` keeps Anvil's focus handling and closes with Escape while `dismissible` is True (Dialog.md). Error texts: f-001-35, f-001-40; address taken and wrong current password do not say what to do (f-001-50, f-001-51). Contrast and motion: the theme's.
- **Other checks:** one filled button; `headline-large`, `title-medium`, `body-medium`; width: f-001-19; empty state: always shows the own account; public fields: f-001-21; data: f-001-30; result messages: f-001-41; error codes: f-001-42, f-001-47; fresh sign-in: f-001-46; nine parts present. `wrap_on`: one column, none needed; longer languages wrap in the cards. Language: `dd_language` offers only the offered languages, each named in itself, and the page reloads, as f-006 specification 1.2 sets.
- **Screen check:** `fu_photo` has no action of its own: the photo is saved by `btn_save_booking` through `save_practitioner`, which the access matrix lists as changing `photo`. `get_offered_languages` (all), `set_password` (all) and `save_practitioner` (Owner and Manager all) differ from the screen's "own": the language list holds no one's records, a password change changes only the caller's own, and this form sends only the caller's own booking profile. No fault in any.
- **Access:** own, for team roles, as the access matrix, `update_my_account`, `request_email_change` (fresh sign-in) and `save_practitioner`.
- **Parts added by the corrections:** the “Sign-in devices” panel came with the rule that an Owner has two devices; it shows to an Owner only, and `replace_other_device` is the Owner's own, as the access matrix. Its button is reached with Tab, has its words and its tooltip key, and acts after a fresh sign-in. `av_photo` has no action and takes its name from `user_name`. `text_photo_error` is spoken and carries an icon and a text. `dlg_confirm` holds the focus, closes with Escape, and has a headline, one filled button and an outlined Cancel.

### settings.AuditForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better |
| `flow_filters` | `FlowPanel` | None better |
| `dp_from`, `dp_to` | `DatePicker` | None better |
| `dd_user`, `dd_action`, `dd_object` | `DropdownMenu` | None better (filter `Chip`s suit few values) |
| `btn_clear` | `Button` (outlined) | None better |
| `dg_audit` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` | None better |
| `btn_back` | `Button` (outlined) | None better (a text button would hide a way on; `IconButton` has no words; `SplitButton` needs related actions); added: f-001-36 |
| `lnk_details` | `Link` | None better (a `Button` or `IconButton` on every row competes with the list); added: f-001-34 |
| `btn_more` | `Button` (outlined) | None better (the `DataGrid`'s own pages hold only rows already loaded); added: f-001-37 |
| `dlg_entry` | `Dialog` | None better (the sidesheet is for guided tasks; `PaneLayout` narrows the list; `RichTooltip` cannot hold several lines); added: f-001-34 |
| `rp_changes` | `RepeatingPanel` (standard) | None better (`DataGrid` is too wide for the dialog on a phone); added: f-001-34 |
| `text_change` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself); added: f-001-34 |
| `btn_entry_close` | `Button` (text) | None better (the dialog only shows; it has no main action and nothing to cancel); added: f-001-34 |

- **Controls:** admin layout, all three. Video `team_audit_trail`. Tooltips on every filter and the button, the date fields' through `m3.RichTooltip` (f-006-7).
- **Accessibility:** keyboard: every filter reachable. Target size: f-010-11. No state by colour. Contrast and motion: the theme's. Dialog focus and Escape (`dlg_entry`, f-001-34): passed, the theme's `Dialog` keeps Anvil's focus handling and closes with Escape while `dismissible` is True (Dialog.md). The date pickers' own texts are English (f-001-44); they are outlined by the theme's default.
- **Screen check:** no point raised.
- **Other checks:** no filled button; list width: f-001-19; grid `wrap_on` mobile; empty state: the four parts, its action the outlined "Clear filters"; codes and no paging (f-001-33, f-001-37); no way back (f-001-36). Theme text styles; the filter row and the grid wrap with longer languages. Error texts: none arises from the filters; a refused list is f-001-43.
- **Access:** Owner only, as scope rules 3 and 16, `list_audit` and the access matrix.
- **Parts added by the corrections:** each button and link is reached with Tab and has its words and its tooltip key. `dlg_entry` has a headline and closes with Escape.

### auth.ConfirmEmail

The server-served page behind the link of a changed sign-in email, `/_/api/account/confirm-email`. The review found it without a requirement (f-001-23); this entry reviews the requirement as it stands.

| Element | Component chosen | Better one found |
|---|---|---|
| `txt_title` | `<h1>` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `btn_confirm` | `<button type="submit">` | None better (a page served by the server cannot hold theme components; the browser's own element is used); a link in its place would let a mail program that opens links confirm by itself |
| `txt_result` | `<p role="status">` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `lnk_help` | `<a>` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |

- **Controls:** the page holds its own link to the help video, `lnk_help` (`account_details`), as UI Standards section 12 item 2 sets for a server-served page; no tooltips switch and no dashboard. `btn_confirm` and `lnk_help` have their tooltip keys.
- **Accessibility:** both controls are reached and used by keyboard, in the order of the table. No icon-only button. Spoken when it appears: `txt_result`. Each of the four errors says what to do next. Focus, motion, touch area and contrast come from the page's own styles, measured by test DC-12. No state shows by colour alone.
- **Other checks:** one button, named for what it does; width: sign-in, 400px, centred card; empty state: none, with the reason stated; every text has its phrase key; the nine parts are present. Opening the link changes nothing: only the button calls `confirm_email_change`.
- **Errors:** `used`, `expired`, `not_found` and `email_taken`, all four that the f-001 specification section 2 names, each have their text and their place.
- **Screen check:** no point raised.
- **Access:** all roles, as the access matrix (`confirm_email_page` and `confirm_email_change`, anyone with the link).

### Findings

| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
| f-001-1 | UsersForm, Elements and Actions | `mnu_role` | No element lets the user choose the new role, so a role cannot be changed | f-001 scope rule 16; UF-03 | `dlg_role` (`Dialog`, headline `users.row.role`, content in a `ColumnPanel` with role `width-modal-form`) with `dd_new_role` (outlined, label `users.invite.role.label`, the roles the caller may give, tooltip `users.invite.role.tooltip`), `btn_change_role` (filled, `users.row.role`, tooltip `users.row.role.tooltip`) and `btn_role_cancel` (outlined, `common.cancel.button`, tooltip `common.cancel.button.tooltip`). Actions: `mnu_role_click` calls no server function and opens `dlg_role` with `dd_new_role` showing the current role; `dd_new_role_change` calls none and shows the chosen role's line (f-001-26); `btn_change_role_click` calls `change_role`, then closes the dialog and the row shows the new role, or shows the error (f-001-43, f-001-46); `btn_role_cancel_click` calls none, closes the dialog and saves nothing | High | Yes: the role can be chosen |
| f-001-2 | SetPasswordForm, Actions | Page load | `get_my_account` is asked before the password is set. A session that has not passed `sign_in` or `set_password` is refused by every server function, so the role that decides the second factor is not known. No action shows the expired-link message | f-001 specification 1.4 item 1 and 1.5 | Remove `get_my_account` from the page load and call it after `set_password` succeeds and answers that a second factor is needed (f-001-3). When the link signs no one in, expired or used, the page load hides the password fields and shows `auth.setpw.link.error` | High | Yes: what the screen shows or does |
| f-001-3 | LoginForm, Actions; SetPasswordForm, Purpose | `btn_forgot` | It sends Anvil's own reset email. Nothing leads that link to `auth.SetPasswordForm`, so the application's password rules, language and sign-in time are passed by | f-001 specification 1.1 and section 2 (`set_password`); scope rule 9; spec-translation section 7 | `btn_forgot_click` calls a new server function `request_password_reset(email)` (anyone, rate limited), which returns the message `auth.signin.email_sent.message` for every address it accepts (refused as too many tries: f-001-53) and sends the application's own single-use set-password link to an active or invited account only; a deactivated account gets no link. `set_password` also answers `second_factor_needed`. The server tells the two uses apart by the session, never by what the browser says. For a password set through the set-password link on an account that already has a second factor, it saves the password, keeps no sign-in time, signs the session out and answers false: SetPasswordForm then enrols nothing and opens `auth.LoginForm` with reason `reset`, whose page load shows `auth.setpw.reset_done.message` "Your password is changed. Sign in with it and your second factor." (f-001-7). Through the link on an account with no second factor it answers true and SetPasswordForm goes on to enrolment, so someone who set a password but enrolled none can finish. A signed-in change (AccountForm `btn_password`, with `old_password`) keeps the session and its sign-in time, and shows `account.saved.message` (f-001-41). Corrected with it: f-001 specification sections 1.4 item 1 (which session holds a sign-in time) and 2 (`set_password`, and the new `request_password_reset`), and the access matrix entries of both | High | Yes: the application's own reset link, also to invited accounts |
| f-001-4 | SetPasswordForm, Text | `text_message`, expired link | "Ask for a new one", with no control that does so and no way to the sign-in page | f-006 scope rule 12; flow cannot be completed | `btn_signin_page` (outlined), `auth.setpw.signin.button` "Go to sign-in", tooltip "Open the sign-in page."; `auth.setpw.link.error` reads "This link has expired or was used. Go to sign-in and use Forgot password?, or ask the person who invited you for a new one." | High | Yes: a way back |
| f-001-5 | SetPasswordForm, Elements | `img_qr` | Only a picture. A user whose authenticator application is on the same device cannot scan it. The key `auth.setpw.qr.label` has no element | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.1.1); flow cannot be completed | Above the picture, `text_qr` (`Text`) shows `auth.setpw.qr.label`. Below it, `text_key` shows `auth.setpw.key.label` "Or type this key into your app:" and the key; `btn_copy_key` (outlined) `auth.setpw.key.copy.button` "Copy key", tooltip "Copy the key." | High | Yes: the key can be typed |
| f-001-6 | SetPasswordForm, Text; LoginForm, Elements | `txt_code`, `btn_confirm_code` | The set-up step has no message for a wrong code; at sign-in the code error is not on the field | spec-ui-standards section 8 item 6 | `txt_code`'s error state with the message in its supporting text on both forms: `auth.signin.code.error` at sign-in, `auth.setpw.code.error` "That code was not accepted. Enter the code your app shows now." at set-up | High | Yes: a message |
| f-001-7 | LoginForm, Actions | Page load | None stated: nothing applies the start-up routing, shows the idle or fresh-sign-in message, or returns the user to the same place; a refused idle call would show only the general error | architecture reference section 10; f-001 specification 1.5 items 2 and 3; spec-ui-standards section 14.1 item 4 | Action "Page load", handler `form_show`. Opened with reason `fresh`: f-001-46. Opened with reason `reset` (by SetPasswordForm after a password set on an account with a second factor, f-001-3): the sign-in fields show with `auth.setpw.reset_done.message` in `text_message`, and no `get_my_account` call. Opened with reason `idle`: `auth.signin.idle.message` shows, and after sign-in the form it came from opens. Otherwise it calls `get_my_account`: refused with `not_allowed` (no valid session), the sign-in fields show; `owner_factor_needed` true, the form stays and shows the state of f-001-9; `setup_complete` false and role `owner`, `onboarding.WizardForm` opens; `setup_complete` false and another role, the state of f-001-8 shows; else `queue.ActionQueueForm` opens. A successful sign-in applies the same conditions to the answer of `sign_in`, the `owner_factor_needed` one first also where there is a form to return to; only with no form to return to do the others route. A shared client function opens this form with reason `idle` and the current form when a server call raises `not_allowed` and `anvil.users.get_user()` then returns no user. `get_my_account` also returns `setup_complete`; its f-001 specification section 2 entry and access matrix entry are corrected with it | High | Yes: routing and a return to the same place |
| f-001-8 | LoginForm, Actions | The landing page | Manager, Admin and Staff who sign in before setup is complete have no "setup in progress" page | architecture reference section 10 | When `sign_in` returns that setup is not finished, a state with `auth.signin.setup.message` "Setup is still in progress. Try again when the Owner has finished it." and `btn_signout` (outlined, `nav.account.menu.signout`, its tooltip). `sign_in` also returns `setup_complete`; its f-001 specification section 2 entry and access matrix entry are corrected with it | High | Yes: what these roles see |
| f-001-9 | LoginForm, Elements and Actions | The Owner's second factor | An Owner who holds a factor that is not a passkey or security key is refused every Owner action, and no screen shows how to remove it | f-001 scope rule 11; specification 1.4 item 5 | `sign_in` and `get_my_account` also answer `owner_factor_needed` (true for an Owner with any factor that is not FIDO2). While it is true, LoginForm stays after sign-in (f-001-7) and shows this state with `btn_add_passkey` (outlined, `auth.setpw.passkey.button`, tooltip `auth.setpw.passkey.button.tooltip`). With setup complete the text is `auth.signin.owner_factor.message` "Owners use a passkey or security key. Add one now in place of your authenticator app." and there is `btn_continue` (text, `auth.signin.owner_factor.later.button` "Continue for now", tooltip "Go on without the Owner actions."); `btn_continue_click` calls no server function and opens `queue.ActionQueueForm`, the Owner-only functions staying refused. With setup incomplete the wizard's functions are Owner-only and so refused to this Owner: the text is `auth.signin.owner_factor.setup.message` "Owners use a passkey or security key. Add one to set up the business.", there is no `btn_continue`, and `btn_signout` (outlined, `nav.account.menu.signout`, its tooltip) is the way out. `btn_add_passkey_click` enrols the passkey (Anvil Users MFA), then calls a new server function `remove_other_factors`, then routes by f-001-7. `remove_other_factors` acts only for a signed-in Owner on the Owner's own account, and removes nothing unless the server finds a FIDO2 factor on that account (otherwise `no_fido2_factor`, shown in `text_message` as `auth.signin.owner_factor.no_passkey.error` "No passkey or security key was found. Add one first."). It is the repair that specification 1.4 item 5 asks for, so it is not one of the Owner-only functions rule 11 refuses, and its specification entry says so. Corrected with it: f-001 specification sections 1.4 item 5 and 2 (`sign_in`, `get_my_account`, the new `remove_other_factors`), and the access matrix entries of the three | High | Yes: a way to repair |
| f-001-10 | LoginForm and SetPasswordForm, Text | `btn_passkey`, `btn_use_passkey` | No message when the device cannot use a passkey, or the user cancels. An Owner then is not told why or what to do | Interaction states (plan-design-review pass 2); spec-ui-standards section 8 item 10 | `text_message` shows `auth.passkey.unsupported.error` "This device cannot use a passkey. Use a security key, or another device." or `auth.passkey.cancelled.error` "The passkey was not used. Try again." | High | Yes: a message |
| f-001-11 | LoginForm, Actions | `btn_forgot` with an empty email field | Nothing is said | spec-ui-standards section 8 item 6 | `txt_email`'s error state with `auth.signin.email.required.error` "Enter your email address first." | High | Yes: a message |
| f-001-12 | LoginForm, Elements | `card_signin` | No business name or logo: the user cannot see whose sign-in it is | Journey and trust (plan-design-review passes 1 and 3); `DESIGN.md`, "Logo and imagery" | Above the title, `img_logo` (`Image`, `business_profile.logo`, `height` 40) and `text_business_name` (`business_profile.business_name`), filled by `get_public_header` at page load | Medium | Yes: what the screen shows or does |
| f-001-13 | SetPasswordForm, Elements and Text | `txt_password` | The supporting text that states the rule has no phrase key | spec-ui-standards section 6 items 1 and 3 | `auth.setpw.password.support` "At least 8 characters. Not the business name or your email." | High | Yes: what the screen shows or does |
| f-001-14 | Every form with a result or error `Text` | `text_message` and the like | A message that appears is not announced to a screen reader. Seen in the theme's source | spec-ui-standards section 13 item 1 (WCAG 2.2, 4.1.3) | Change `m3-custom-theme`: `Text` takes a `live` property that makes it a status message. The screens then set it True on `text_message` (LoginForm, SetPasswordForm), `text_body` (ErrorLayout), the video player's failure `Text` (f-006-19), `text_photo_error` (f-001-40) and `text_calendar_state` | High | Yes: what the screen shows or does |
| f-001-15 | LoginForm, Elements | `load_wait` | The indicator's name for screen readers is the theme's English "Loading" | spec-translation sections 2 and 5 | `label` `common.loading.label` "Please wait" | High | Yes: what the screen shows or does |
| f-001-16 | SetPasswordForm and LoginForm, Elements | The two steps | Nothing says there is a second step. A fault of the rule, reported for decision: UI Standards 8 item 7 puts a guided multi-step task in the layout's side sheet and calls the server once, at the last step, while 7 item 8 gives sign-in a centred card, and a sign-in in two steps calls the server at each step | spec-ui-standards section 8 item 7; section 7 item 8 | Depends on that decision: if sign-in steps stay on their card, add `text_step` with `auth.step.label` "Step {number} of 2" | High | Yes: the step is shown |
| f-001-17 | LoginForm and SetPasswordForm, Actions | The inputs | The Enter key does not submit a step | Journey (plan-design-review pass 3) | `pressed_enter` of the last input runs the step's button | Low | Yes: Enter submits |
| f-001-18 | LoginForm and SetPasswordForm, Form and Elements | `card_signin`, `card_setpw` | 400 px is stated, but no element carries the width role | spec-ui-standards section 7 item 8 | An outer `ColumnPanel` with role `width-sign-in` | High | No |
| f-001-19 | AccountForm, AuditForm, UsersForm (list and dialog), Form and Elements | The outer column | No width role on any. The users list states 1200 px inside the Settings tab, which is 1000 px wide | spec-ui-standards section 7 item 8 | `width-editor` on the account page, `width-list` on the audit page, `width-modal-form` in `dlg_invite` and `dlg_role` (f-001-1), `width-modal-detail` in `dlg_entry` (f-001-34); the users tab takes the Settings width | High | Yes: what the screen shows or does |
| f-001-20 | AccountForm, Elements | `img_photo` | The theme's `Avatar` shows a person's picture, with initials while there is none; the reason "no theme component shows a stored picture" is not right | spec-ui-standards section 3 items 1 and 2 | `av_photo`, an `Avatar` with `image` and `user_name`, in place of `img_photo` | High | Yes: what the screen shows or does |
| f-001-21 | AccountForm, Elements | `fu_photo`, `txt_specialisations` | That the photo and the text are public is said only in a tooltip, which can be switched off | Journey and trust (plan-design-review pass 3) | `txt_specialisations` takes `supporting_text` `account.booking.specialisations.support` "Shown publicly on the booking page." (its error message stands there while it is in the error state). `FileLoader` has no supporting text, so under `fu_photo` a `Text` `text_photo_support` (body-small) shows `account.booking.photo.support` "Shown publicly on the booking page. JPEG or PNG, up to 5 MB." | Medium | Yes: what the screen shows or does |
| f-001-22 | UsersForm, note and Elements | `mnu_practitioner` | The note limits a Manager's rows to Admin and Staff, while a Manager may choose who takes bookings for anyone, themselves included | [[[default:shared-features/shared-f-031/specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md), section 1.1 item 3 (the Owner or a Manager sets `is_practitioner` on the Users screen); access matrix, `save_practitioner` | The row menu offers "Takes bookings" to a Manager on every row, own included; the other actions stay limited | Medium | Yes: who may use it |
| f-001-23 | AccountForm, Actions | `btn_email`: the Confirm page | The link opens a page served by the server (`/_/api/account/confirm-email`) that has no screen requirement, no text, no help video link and no line in the requirement index | spec-ui-standards section 12 item 2; section 6 item 1; f-001 specification 1.9 item 2 | A requirement for this server-served page and a line in the index: in the user's language, `account.email.confirm.title` "Confirm your new email", a button `account.email.confirm.button` "Confirm" with tooltip `account.email.confirm.button.tooltip` "Use this as your sign-in email.", the help video link (`account_details`), and one message for each result: done `account.email.confirm.done` "Your sign-in email is changed."; `used` `account.email.confirm.used.error` "This link was already used. If your email did not change, ask for the change again in My account."; `expired` `account.email.confirm.expired.error` "This link has expired. Ask for the change again in My account."; `not_found` `account.email.confirm.not_found.error` "This link is not valid. Ask for the change again in My account."; `email_taken` `account.email.taken.error` | High | Yes: the page is designed |
| f-001-24 | UsersForm, Text | `dlg_confirm` | No confirmation text for reactivate, and no headline for either confirmation | spec-ui-standards section 6 item 1; section 14.1 item 7 | `users.confirm.reactivate.body` "Reactivate {name}? They can sign in again."; headlines `users.confirm.deactivate.title` "Deactivate team member", `users.confirm.reactivate.title` "Reactivate team member", `users.confirm.sessions.title` "End sessions" | High | Yes: what the screen shows or does |
| f-001-25 | UsersForm and AccountForm, Elements | The confirm buttons of the dialogs | No tooltip on "Confirm", and the dialogs' buttons are not listed as elements | spec-ui-standards section 12 item 3; section 14.1 item 2 | List `dlg_confirm` on AccountForm too, with headline `account.calendar.disconnect.title` "Disconnect calendar", and each dialog's buttons: the action button (filled) named `users.row.deactivate`, `users.row.reactivate`, `users.row.sessions` or `account.calendar.disconnect.button`, with that action's existing tooltip key (`users.row.status.tooltip`, `users.row.sessions.tooltip`, `account.calendar.disconnect.button.tooltip`), and `btn_confirm_cancel` (outlined, `common.cancel.button`, tooltip `common.cancel.button.tooltip`). `common.confirm.button` goes | High | Yes: what the screen shows or does |
| f-001-26 | UsersForm, Elements | `dd_role` | What Manager, Admin and Staff may do is not said where the role is given | Journey (plan-design-review pass 3) | `dd_role`'s and `dd_new_role`'s `supporting_text` shows the chosen role's line: `role.description.owner` "Everything, including users, the Vault and money settings.", `.manager` "Day-to-day management and Admin and Staff users.", `.admin` "Bookings and customers.", `.staff` "Their own calendar and assigned records." | Medium | Yes: what the screen shows or does |
| f-001-27 | UsersForm, Elements | `dlg_invite` | A form of three fields in a small dialog on a phone | Theme's Dialog rules (Dialog.md section 6) | Set `full_screen` True on a compact window (`m3x_adaptive`) | Low | Yes: what the screen shows or does |
| f-001-28 | UsersForm, Elements | `mnu_practitioner` | On or off is shown by colour only | spec-ui-standards section 13 item 6 | `trailing_icon` `mi:check` while on | High | Yes: what the screen shows or does |
| f-001-29 | UsersForm, Elements | `btn_cancel` | Two sides, as f-010-29: the specification table draws Cancel outlined, the screen as a text button | spec-anvil-spec-table 2.3; spec-ui-standards section 8 item 1 | Outlined | High | Yes: what the screen shows or does |
| f-001-30 | AccountForm, Data and Text | `text_current_email` | `get_my_account` returns no email, so the address has no source; a waiting new address has no words | spec-ui-standards section 14.1 items 3, 4 and 7; f-001 specification section 2 | `get_my_account` also returns `email` and `pending_email`; a waiting address shows `account.email.pending.message` "Not yet confirmed: {email}". The f-001 specification section 2 entry and the access matrix entry of `get_my_account` are corrected with it | High | Yes: what the screen shows or does |
| f-001-31 | UsersForm, Data | `mnu_practitioner` | The column it shows is not in the data table | spec-ui-standards section 14.1 item 3 | Add `users.is_practitioner` | High | No |
| f-001-32 | UsersForm, Empty State | The empty list | The list always holds the signed-in user, so the empty state never shows and a new Owner gets no first step | Journey (plan-design-review pass 2) | Show the empty state's text above the list while the user is alone in it | Low | Yes: guidance shows |
| f-001-33 | AuditForm, Data and Text | `dg_audit`, `dd_action`, `dd_object` | Action and record kinds have no phrases, so the screen would show codes such as `login_failed` | spec-ui-standards section 6 item 1; spec-translation section 3 | Keys `audit.action.{action_type}`: `login` "Sign-in", `logout` "Sign-out", `login_failed` "Failed sign-in", `login_locked` "Sign-in locked", `mfa_reset` "Second factor reset", `user_invited` "Invitation", `role_changed` "Role changed", `user_deactivated` "Deactivated", `user_reactivated` "Reactivated", `sessions_ended` "Sessions ended", `owner_appointed` "Owner appointed", `vault_opened` "Vault opened", `payment_recorded` "Payment recorded", `refund_issued` "Refund issued", `price_changed` "Price changed", `data_exported` "Data exported", `gateway_changed` "Payment gateway changed", `setting_changed` "Setting changed". Keys `audit.object.{object_type}`: `user` "Person", `contact` "Contact", `booking` "Booking", `invoice` "Invoice", `setting` "Setting", `channel` "Channel". Also `audit.user.system` "System", `audit.user.ai` "AI". A feature that names a further kind adds its key and English text to the text table of its own screen requirements | High | Yes: what the screen shows or does |
| f-001-34 | AuditForm, Data | The Record column | It shows only a row's number, which tells the Owner nothing, and not what changed | UF-03; f-001 scope rule 20 | `list_audit` also returns the record's name, read at display, and `activity_log.changes`; the Record column shows kind and name. `lnk_details` (`audit.row.details.link` "Details", tooltip `audit.row.details.link.tooltip` "See what changed.") opens `dlg_entry` (`Dialog`, headline `audit.details.title` "What changed"): a `RepeatingPanel` with one `Text` for each changed field, `audit.details.change.message` "{field}: {before} → {after}". `{field}` is the key `audit.field.{column}`: `role` "Role", `account_status` "Status", `email` "Sign-in email", `is_practitioner` "Takes bookings", `palette` "Colours", `app_language` "Business language". Coded values: `audit.value.role.owner` "Owner", `.manager` "Manager", `.admin` "Admin", `.staff` "Staff", `.customer` "Customer"; `audit.value.account_status.invited` "Invited", `.active` "Active", `.deactivated` "Deactivated"; a palette shows `palette.name.{value}` and a language its name from `get_offered_languages`. True and false show `audit.value.yes` "Yes" and `audit.value.no` "No"; an empty value `audit.value.empty` "(empty)"; a hidden value (`***`) `audit.value.hidden` "Hidden"; a date or time in the user's language format, in the business time zone; other text and numbers as stored. A feature that audits a further field or code adds its `audit.field` or `audit.value` key to its own text table. The dialog also holds `btn_entry_close` (`Button` text, `common.close.button`, tooltip `audit.details.close.button.tooltip` "Close these details."). The f-001 specification section 2 entry and the access matrix entry of `list_audit` are corrected with it | Medium | Yes: more is shown |
| f-001-35 | AccountForm, Elements | `txt_new` | A new password is typed once; a typing slip locks the user out until a reset | Journey (plan-design-review pass 3) | `txt_new_repeat` (outlined, `hide_text`), `account.password.repeat.label` "Repeat new password", tooltip "Type the new password again."; a difference shows `auth.setpw.mismatch.error` | Medium | Yes: a check |
| f-001-36 | LoginForm and AuditForm, Elements | The second step; the audit page | No control leads back | f-006 scope rule 12 | `btn_back` (outlined), `common.back.button` "Back", tooltip "Go back.". On LoginForm: on every second step, a fresh sign-in's included, it returns to the first step; on the first step of a fresh sign-in it returns to the form the user came from and runs nothing (f-001-46); no other state shows it. On the audit page it opens the Settings users tab | Medium | Yes: a way back |
| f-001-37 | AuditForm, Actions | `dg_audit` | Up to 30 days of rows are asked for at once; no page or limit is stated | spec-anvil-platform-standards section 13 (bounded queries) | `list_audit` returns 50 rows and takes the time of the last row shown; `btn_more` (outlined, `common.show_more.button` "Show more", tooltip "Show older entries.") asks for the next 50. The f-001 specification section 2 entry and the access matrix entry of `list_audit` are corrected with it | Medium | Yes: 50 rows at a time and a Show more button |
| f-001-38 | LoginForm, Text | `auth.signin.failed.error` | Nothing says that a deactivated or invited account gets this same message | sec-authentication-session, Implementation Guidance | State under Text that `auth.signin.failed.error` is also shown for a deactivated or invited account | Low | No |
| f-001-39 | LoginForm and SetPasswordForm, Elements | `txt_code` on both forms and the second step | The code field does not ask for the number keyboard, and both kinds of second factor are offered to every user | Journey (plan-design-review pass 3) | `txt_code` `type` `tel` on LoginForm and on SetPasswordForm; `sign_in`'s `mfa_required` answer names the kinds enrolled, and the second step of LoginForm shows only those. The f-001 specification section 2 entry and the access matrix entry of `sign_in` are corrected with it | Low | Yes: what the second step shows |
| f-001-40 | AccountForm, Elements, Actions and Text | `fu_photo` | A file of the wrong kind or size has no stated limit and no message | spec-ui-standards section 8 item 6; section 14.1 item 4 | `file_types` `image/jpeg, image/png`. `fu_photo_change` calls no server function and refuses a file of another type or over 5 MB; `save_practitioner` makes the same check and answers the new error `invalid_photo`. Either way `text_photo_error` (`Text` under `fu_photo`, icon `mi:error`, `icon_color` `theme:error`, hidden until a photo is refused) shows `account.booking.photo.error` "Choose a JPEG or PNG picture of up to 5 MB.", and the text and link boxes are not marked. Corrected with it: the `save_practitioner` entry of the f-031 specification section 2 and its access matrix entry | High | Yes: a check and a message |
| f-001-41 | UsersForm and AccountForm, Elements and Actions | The success messages ("Saved.", "Invitation sent.") | No component is named to show them, though the texts exist | spec-ui-standards section 3 item 1; section 14.1 item 2 | The theme's `Snackbar`, named in each action's result: `account.saved.message` (save, booking profile, password), `users.invite.sent.message` (invite, send again), `account.email.sent.message` (email change) | High | Yes: what the screen shows or does |
| f-001-42 | AccountForm, Actions and Text | `txt_new`, `txt_name`, `txt_phone`, `txt_new_email` | `set_password` errors `password_too_short`, `password_breached`, `password_has_context_word` and the `invalid_value` of `update_my_account` and `request_email_change` have no message | spec-ui-standards section 8 item 6; f-001 specification section 6 item 6 | Each field's error state: `txt_new` shows `auth.setpw.short.error`, `.breached.error` or `.context.error`; the other fields show `common.field.invalid.error` "This value was not accepted. Check it and try again." | High | Yes: a message |
| f-001-43 | UsersForm and AuditForm, Actions and Text | The invite dialog, row actions and the two lists | `not_allowed`, `invalid_role`, `own_account` and `not_invited` have no message | f-001 specification section 6 item 6; spec-ui-standards section 8 item 10 | A `Snackbar`, also when `list_users` or `list_audit` is refused: `not_allowed` `common.action.refused.error` "You cannot do this. Reload the page and try again."; `invalid_role` `users.role.invalid.error` "You cannot give this role. Choose another role."; `own_account` `users.own_account.error` "You cannot change your own role or status. Ask another Owner or Manager to do it."; `not_invited` `users.not_invited.error` "This person has already accepted the invitation. Reload the page." | High | Yes: a message |
| f-001-44 | AuditForm, Elements; every date picker and full-screen dialog of the application | `dp_from`, `dp_to` | The theme's picker shows "Date", "Select date", month and day names, "OK" and "Cancel" in English, and a full-screen dialog names its close button "Close" in English. Seen in the theme's source | spec-translation sections 2 and 5 | Change `m3-custom-theme`: `DatePicker` and the full-screen `Dialog` write their own texts in the language of the page's `lang` attribute, in the five languages; each layout's page load sets `lang`, in the start-up order of f-010-17, by the cases of f-006 specification 1.1: signed in, the `language` of `get_my_account` (`users.language`); sign-in and set-password screens before sign-in, the browser's language (`navigator.language`) when `get_offered_languages` lists it, otherwise the business language; public pages, the business language; the business language is `app_language`, which `get_public_header` also returns (f-010-17) | High | Yes: what the screen shows or does |
| f-001-45 | LoginForm, Elements and Actions | `btn_reset_factor` | The action sends an email and shows nothing, and the step the button shows on is not stated | Interaction states (plan-design-review pass 2); spec-ui-standards section 8 item 9 | `btn_reset_factor_click` then shows `auth.signin.email_sent.message` in `text_message`; state under Elements that the button shows on the second step only | High | Yes: a message |
| f-001-46 | UsersForm, AccountForm and LoginForm, Actions | `btn_change_role` (f-001-1), `btn_send_invite` (role Owner), `btn_email` | A change of role, inviting an Owner and changing the sign-in email need a sign-in within 5 minutes, and no screen gives that step, so these flows cannot be completed. A signed-in user who reaches the sign-in route is sent on to the home screen | f-001 scope rule 15; specification 1.5 step 3; UF-03, UF-04 | When `change_role`, `invite_user` or `request_email_change` answers `fresh_second_factor_needed`, the form closes its open dialog and opens `auth.LoginForm` with reason `fresh`, the form to return to and the waiting action with its values, held in the browser only. So opened, LoginForm does no routing, shows `auth.signin.fresh.message`, asks for password and second factor (`sign_in`), then opens the form it came from, whose `form_show` runs the waiting action once and shows its result. `btn_back` behaves as f-001-36 states: from the second step to the first, and from the first step to the form the user came from without running the action | High | Yes: the actions can be completed |
| f-001-47 | AccountForm and UsersForm, Actions and Text | `btn_save_booking`, `mnu_practitioner` | `save_practitioner` can answer `invalid` or `not_allowed`, and neither form has a message for them | spec-ui-standards section 8 item 6; [[[default:shared-features/shared-f-031/specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md), section 2, `save_practitioner` | On AccountForm, `invalid_photo` shows in `text_photo_error` (f-001-40); `invalid` sets the error state of `txt_specialisations` and `txt_meeting_link` with `account.booking.invalid.error` "The booking profile was not saved. Check the text and the link, then try again."; on UsersForm, `invalid` shows a `Snackbar` with `users.practitioner.invalid.error` "This was not changed. Reload the page and try again."; on both, `not_allowed` shows a `Snackbar` with `common.action.refused.error` "You cannot do this. Reload the page and try again." | High | Yes: a message |
| f-001-48 | UsersForm, Text | `users.invite.in_use.error` | "This email already has an account." does not say what to do | spec-ui-standards section 13 item 5 | "This email already has an account. Use another email, or find the person in the team list." | High | Yes: what the screen shows or does |
| f-001-49 | UsersForm, Text | `users.last_owner.error` | "The business must keep one active Owner." does not say what to do | spec-ui-standards section 13 item 5 | "The business must keep one active Owner. Make another person an Owner first." | High | Yes: what the screen shows or does |
| f-001-50 | AccountForm, Text | `account.email.taken.error` | "Another account uses this address." does not say what to do; the Confirm page of f-001-23 shows it too | spec-ui-standards section 13 item 5 | "Another account uses this address. Ask for the change again in My account with a different address." | High | Yes: what the screen shows or does |
| f-001-51 | AccountForm, Text | `account.password.wrong.error` | "The current password is not right." does not say what to do | spec-ui-standards section 13 item 5 | "The current password is not right. Type it again." | High | Yes: what the screen shows or does |
| f-001-52 | SetPasswordForm, Actions | `btn_use_passkey_click`, `btn_confirm_code_click` | Both end with "the home screen opens". The start-up routing by role and setup is stated only for LoginForm, so the first Owner, who comes in by the link, misses the setup wizard, and a Manager, Admin or Staff member invited during setup does not see "setup in progress" | architecture reference section 10; user-flows UF-02 | When enrolment succeeds, both handlers open `auth.LoginForm` with no reason, whose page load routes the signed-in user as f-001-7 sets: an Owner with setup incomplete to `onboarding.WizardForm`, another role with setup incomplete to the "setup in progress" state (f-001-8), everyone else to `queue.ActionQueueForm` | High | Yes: where a new user lands |
| f-001-53 | LoginForm, Actions and Text | `btn_signin`, `btn_verify`, `btn_passkey`, `btn_forgot` | `sign_in` can answer `rate_limited`, and a reset request can be refused as too many tries; neither has a message | f-001 specification section 6 item 6 and section 2 (`sign_in`); spec-ui-standards section 8 item 10 | Each shows in `text_message` with icon `mi:error`. For `sign_in`, `rate_limited` shows `auth.signin.failed.error` "Email or password not accepted. Check both, or wait 15 minutes after several tries.", the same as a wrong password (specification 1.4 item 2). `request_password_reset` (f-001-3) answers `rate_limited`, counted for each address typed whether or not it has an account, shown as `auth.signin.reset.rate_limited.error` "Too many requests. Wait 15 minutes, then try again.", so neither text shows whether an address has an account | High | Yes: a message |

## The features reviewed and corrected together

The 21 features below were reviewed and corrected together, by the build plan agreed with David on 1 January 2027; f-001, in its own section above, was corrected in the same way. Each screen was read whole, in all nine sections, against UI Standards sections 3, 8, 12 and 13, the function table of its specification, and the access matrix.

The ratings are those of the screens before their corrections, so that they compare with f-010, f-006 and f-001. The element tables show the screens as they stand after the corrections; an element that was changed or added names its finding. “None better” names the components that came closest and why they lose; the other components of the two sections serve another purpose.

### Theme usage

A summary by kind of element. Each form's own table, under its feature, gives the comparison of every element.

| Use on the screens | Component used | Compared with | Result |
|---|---|---|---|
| Main action | `Button` (filled) | `FloatingActionButton`, `FabMenu`, `SplitButton` | None better: the action stands beside what it acts on, in words |
| Other actions | `Button` (outlined or text) | `SplitButton`, `Toolbar`, `ButtonMenu` | None better |
| Cancel in a dialog | `Button` (text) | `Button` (outlined) | Better found: outlined, as UI Standards section 8 asks. Corrected on every dialog |
| Small action on a row or beside a field | `IconButton`, `IconButtonMenu` | `Button`, `ButtonMenu` | None better. Each now has its `label` |
| One line, several lines | `TextBox`, `TextArea` | `SearchBar` | None better |
| One of a list | `DropdownMenu` | `RadioGroupPanel`, `ButtonGroup`, `Chip` | None better; the few choices that must all be seen use `RadioGroupPanel`, the periods and calendar views `ButtonGroup`, the free times `Chip` (filter) |
| On or off; several of a list | `Switch`, `Checkbox` | each other | None better. Each `Switch` now has its `label` |
| Date, time, file | `DatePicker`, `TimePicker`, `FileLoader` | `TextBox` | None better |
| A list of records | `DataGrid` (standard); `RepeatingPanel` of `ListItem` or `Card` | `ListItem`, `Card`, `PaneLayout`, `Carousel` | None better: columns to compare need a table, which the theme does not have. `PaneLayout` for the inbox was not taken, as a conversation has its own address |
| One subject of a page | `Card` with `CardContentContainer`, `Heading` | `Divider` | None better |
| The choice of a service | `InteractiveCard` | `Card`, `ListItem` | None better |
| A question or a short form over the page | `Dialog` | `BottomSheet`, sidesheet | None better; the two guided bookings use the layout's sidesheet |
| Views of one subject | `Tabs` | `ButtonGroup`, `NavigationBar` | None better |
| State | `Chip` (assist) | `Text` with icon, `Badge` | Better found: `Text` with icon, as a `Chip` is a button. Corrected on five screens (f-016-17, f-026-14, f-026-15, f-048-8, f-049-7) |
| Work under way | `LinearProgressIndicator`, `LoadingIndicator` | `CircularProgressIndicator` | None better |
| Message after an action | `Snackbar`; the field's own error | `Dialog`, `Text` | None better |
| Picture, formatted text, layout of parts, clock | Anvil's `Image`, `RichText`, `ColumnPanel`, `FlowPanel`, `GridPanel`, `Timer` | the whole list | The theme has none |

### Controls and accessibility

The tooltips switch, the help videos and the Dashboard button come from the layout of each page; a page on no team layout has its own help link. Checked on every screen: a name on every icon button and switch, the text of every picture, messages in words and spoken when they appear, no state by colour alone, a tooltip on every control. Access was held against the matrix for every screen and function: 0 faults, two screens without a way in (f-008-1 and f-031-2), and three page loads that now name the roles that may call their functions (Working hours, Calendar and Dashboard).

### f-004: settings and business profile

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 8 | The open tab is not in the address (f-004-1); the way back to the setup shows at the wrong time (f-004-3). Fifteen tabs in one row that scrolls: kept, as f-004 scope rule 1 sets one tab for each subject |
| 2 Interaction states | 6 | A refused logo or entry without a message (f-004-2, f-004-4) |
| 3 User journey | 7 | Typed work lost on a change of tab (f-004-5) |
| 4 AI slop risk | 10 | Nothing: plain panels, one subject each |
| 5 Design system alignment | 10 | Nothing: theme components and text styles throughout |
| 6 Responsive and accessibility | 8 | No keyboard for web addresses (f-004-6); errors not spoken (f-004-2) |
| 7 Unresolved decisions | 8 | What happens to unsaved work (f-004-5) |

Overall: 6 of 10, the lowest of passes 1 to 6.

#### settings.SettingsForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `tabs_settings` | `Tabs` (secondary) | None better (`ButtonGroup` is for a choice, `NavigationBar` and `NavigationLink` for the pages of the application, `PaneLayout` for a list with its detail); corrected: f-004-5 |
| `col_tab` | `ColumnPanel` (standard) | None better (`Card` would draw a frame around the whole tab) |
| `btn_return_setup` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** no filled button; width: Settings, 1000px; empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### settings.BusinessProfileTab

| Element | Component chosen | Better one found |
|---|---|---|
| `card_identity`, `card_contact`, `card_social`, `card_logos` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `hdg_identity`, `hdg_contact`, `hdg_social`, `hdg_logos` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `txt_name`, `txt_tagline`, `txt_accreditations`, `txt_email`, `txt_phone`, `txt_address_1`, `txt_address_2`, `txt_city`, `txt_postal` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `txt_description` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `dd_entity`, `dd_country`, `dd_timezone`, `dd_language` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `txt_website`, `txt_facebook`, `txt_instagram`, `txt_x`, `txt_linkedin` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value); corrected: f-004-6 |
| `img_logo`, `img_business_logo` | `Image` (standard) | None better (`Avatar` crops to a circle, `Carousel` is for a row of pictures) |
| `fu_logo`, `fu_business_logo` | `FileLoader` | None better (the only component that takes a file) |
| `text_logo_support` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `text_logo_error` | `Text` with icon `mi:error` | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word) |
| `btn_save` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; text of pictures: `img_logo`, `img_business_logo`; spoken when they appear: `text_logo_error`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_save`; width: Settings, 1000px (a tab of `settings.SettingsForm`); empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-004-1 | `settings.SettingsForm` | `tabs_settings` | The address names the open tab | Low | Yes |
| f-004-2 | `settings.BusinessProfileTab` | `fu_logo`, `fu_business_logo` | A refused logo says why, and the allowed kinds and size are shown | High | Yes |
| f-004-3 | `settings.SettingsForm` | `btn_return_setup` | The button back to the setup shows only to an Owner, and only while the setup is in progress | High | Yes |
| f-004-4 | `settings.BusinessProfileTab` | `profile.link.error`, `common.field.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-004-5 | `settings.SettingsForm` | every tab with a Save button | Leaving a tab or a form with typed, unsaved work asks first; the rule is UI Standards section 8 item 12 and holds on every form | High | Yes |
| f-004-6 | `settings.BusinessProfileTab` | `txt_website`, the four social links | The phone shows the keyboard for web addresses | Low | Yes |

### f-002: the Vault

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 9 | Three views, one at a time; the views were not told apart by their messages (f-002-3) |
| 2 Interaction states | 5 | Refusals without messages (f-002-3) |
| 3 User journey | 5 | A key that only a second device can scan (f-002-1); deleting without a question (f-002-2) |
| 4 AI slop risk | 10 | Nothing: one task, plain words |
| 5 Design system alignment | 7 | Dialog without headline, text button for Cancel (f-002-4, f-002-5) |
| 6 Responsive and accessibility | 6 | The picture was the only way to the key (f-002-1) |
| 7 Unresolved decisions | 8 | What a refused code does (f-002-3) |

Overall: 5 of 10, the lowest of passes 1 to 6.

#### settings.VaultForm

| Element | Component chosen | Better one found |
|---|---|---|
| `text_intro`, `text_qr`, `text_key`, `text_confirm`, `text_message` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `card_enrol` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `hdg_enrol` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `img_qr` | `Image` (standard) | None better (`Avatar` crops to a circle, `Carousel` is for a row of pictures) |
| `btn_copy_key`, `btn_close`, `btn_cancel`, `btn_do_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `txt_code`, `txt_value` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `btn_confirm_enrol`, `btn_open`, `btn_save`, `btn_do` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `btn_reset` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `dg_entries` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | None better (the theme has no table; `ListItem` cannot line up columns to compare) |
| `text_state` | `Text` with icon | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word) |
| `ibm_row` | `IconButtonMenu` | None better (`ButtonMenu` needs words on every row; `FabMenu` is for a whole screen) |
| `mnu_set`, `mnu_delete` | `MenuItem` | None better (the only row of a menu) |
| `dlg_value`, `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibm_row`, each with its `label`; text of pictures: `img_qr`; spoken when they appear: `text_message`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_confirm_enrol`, `btn_open`, `btn_save`, `btn_do`, one at a time; width: Settings, 1000px (a tab of `settings.SettingsForm`); `dg_entries` wraps on a phone (`wrap_on` mobile); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager none; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-002-1 | `settings.VaultForm` | `text_key`, `btn_copy_key` | The set-up key can be typed or copied | High | Yes |
| f-002-2 | `settings.VaultForm` | `dlg_confirm` | Deleting a key asks first | High | Yes |
| f-002-3 | `settings.VaultForm` | `text_message`, `txt_code` | Each refusal has its own message | High | Yes: what the screen shows or does |
| f-002-4 | `settings.VaultForm` | `dlg_value`, `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-002-5 | `settings.VaultForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |

### f-016: contacts and leads

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 7 | Merge had no step to choose the second record (f-016-8); the list of leads had no end (f-016-18) |
| 2 Interaction states | 5 | Unreadable file, refused entries and a stale stage unexplained (f-016-4, f-016-6, f-016-11, f-016-14) |
| 3 User journey | 3 | Merge could not be completed (f-016-8); the export had no place to download from (f-016-16); deleting without a question (f-016-2) |
| 4 AI slop risk | 10 | Nothing: lists, records and cards that each hold one lead |
| 5 Design system alignment | 5 | State as a button (f-016-17); dialog headlines and Cancel (f-016-9, f-016-12, f-016-13) |
| 6 Responsive and accessibility | 5 | Switch without a name (f-016-10); counts not spoken (f-016-19); search covers the list on a phone (f-016-15) |
| 7 Unresolved decisions | 7 | What “Export” takes with nothing chosen (f-016-1); columns to match (f-016-5) |

Overall: 3 of 10, the lowest of passes 1 to 6.

#### crm.ContactListForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `btn_add` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `btn_import`, `btn_export` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `btn_download` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on); corrected: f-016-16 |
| `srch_search` | `SearchBar` | None better (`TextBox` has no suggestions); corrected: f-016-15 |
| `dd_status` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `dg_contacts` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | None better (the theme has no table; `ListItem` cannot line up columns to compare) |
| `cb_select` | `Checkbox` | None better (`Switch` is for a setting, `Chip` (filter) for narrowing a list; this is a choice inside a form) |
| `lnk_name` | `Link` | None better (`Button` in every row is too loud; a clickable `ListItem` may hold no other control, and this row does or is a cell of text) |
| `ibtn_prev`, `ibtn_next` | `IconButton` | None better (`Button` with words takes too much room; `ToggleIconButton` is for a state that stays) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibtn_prev`, `ibtn_next`, each with its `label`; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_add`; width: List, 1200px; `dg_contacts` wraps on a phone (`wrap_on` mobile); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** a role on the screen may not use its function: the button or panel is hidden from that role. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff none; Customer none; SignedOut none, as the access matrix.

#### crm.ContactForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title`, `hdg_details`, `hdg_timeline` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `card_details`, `card_timeline` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `txt_first`, `txt_last`, `txt_email`, `txt_phone`, `txt_company`, `txt_tags` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `dd_status`, `dd_language` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `btn_save`, `btn_do` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `sw_dnc` | `Switch` | None better (`Checkbox` is for a choice saved with a form or one of several; `ToggleIconButton` has no word) |
| `text_opt_out` | `Text` with icon | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word) |
| `assist_sentiment` | `components.AssistButton` | None better (reviewed under f-022) |
| `txt_note` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `btn_note`, `btn_merge`, `btn_do_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `rp_timeline` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `btn_earlier`, `btn_delete` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; switches with their `label`: `sw_dnc`; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_save`, `btn_do`, one at a time; width: Editor, 900px, sectioned panels; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** a role on the screen may not use its function: the button or panel is hidden from that role; more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff own; Customer none; SignedOut none, as the access matrix.

#### crm.LeadsForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `tabs_stage` | `Tabs` (secondary) | None better (`ButtonGroup` is for a choice, `NavigationBar` and `NavigationLink` for the pages of the application, `PaneLayout` for a list with its detail) |
| `dd_assignee`, `dd_stage`, `dd_owner` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `rp_leads` | `RepeatingPanel` (standard) of `Card` | None better (`ListItem` holds two lines and one control; `Carousel` is for pictures) |
| `lnk_contact` | `Link` | None better (`Button` in every row is too loud; a clickable `ListItem` may hold no other control, and this row does or is a cell of text) |
| `text_urgent` | `Text` with icon | Better than the `Chip` it replaces, and taken (f-016-17) |
| `text_summary` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `txt_next` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `dp_next` | `DatePicker` | None better (`TextBox` has no calendar and no check of the date) |
| `btn_save`, `btn_contacts` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `btn_archive` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `btn_more` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action); corrected: f-016-18 |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** no filled button; width: List, 1200px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** the screen and its function differ on whose records: the function returns only the records the role may see. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff own; Customer none; SignedOut none, as the access matrix.

#### crm.ImportForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `text_help` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `fu_file` | `FileLoader` | None better (the only component that takes a file) |
| `text_file_error` | `Text` with icon `mi:error` | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word) |
| `rp_mapping` | `RepeatingPanel` (standard) of `DropdownMenu` | None better (the theme repeats nothing by itself; each row holds the fields of its own kind) |
| `cb_consent` | `Checkbox` | None better (`Switch` is for a setting, `Chip` (filter) for narrowing a list; this is a choice inside a form) |
| `btn_import` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `lpi_run` | `LinearProgressIndicator` | None better (`CircularProgressIndicator` and `LoadingIndicator` show no part done and have no place in the line of the page) |
| `text_result` | `Text` | Better than the `Heading` it replaces, and taken (f-016-19) |
| `dg_refused` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | None better (the theme has no table; `ListItem` cannot line up columns to compare) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: `text_file_error`, `text_result`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_import`; width: Editor, 900px; `dg_refused` wraps on a phone (`wrap_on` mobile); empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager all; Admin all; Staff none; Customer none; SignedOut none, as the access matrix.

#### crm.MergeForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title`, `hdg_keep` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `text_help`, `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `srch_other` | `SearchBar` | None better (`TextBox` has no suggestions) |
| `li_other` | `ListItem` | None better (`Text` has no second line and `Card` is for a subject with actions) |
| `btn_merge`, `btn_do` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `btn_cancel`, `btn_do_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_merge`, `btn_do`, one at a time; width: Editor, 900px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-016-1 | `crm.ContactListForm` | `btn_export` | “Export” with nothing chosen exports the whole list shown | Medium | Yes |
| f-016-2 | `crm.ContactForm` | `dlg_confirm` | Deleting asks first | High | Yes |
| f-016-3 | `crm.ContactForm` | `txt_email` | A second person with the same email is refused, with a hint to merge | High | Yes: what the screen shows or does |
| f-016-4 | `crm.LeadsForm` | `tabs_stage` | A lead that changed meanwhile shows its true stage | High | Yes |
| f-016-5 | `crm.ImportForm` | `rp_mapping` | Matching columns are chosen beforehand | Low | Yes |
| f-016-6 | `crm.ImportForm` | `text_file_error` | An unreadable file says so | High | Yes: what the screen shows or does |
| f-016-7 | `crm.MergeForm` | `btn_do` | The button says “Merge”, not “Confirm” | High | Yes: what the screen shows or does |
| f-016-8 | `crm.MergeForm` | `srch_other` | The second record had no way to be chosen; now it has | High | Yes |
| f-016-9 | `crm.ContactForm` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-016-10 | `crm.ContactForm` | `sw_dnc` | The switch has its name for screen readers | High | Yes |
| f-016-11 | `crm.ContactForm` | `contact.note.empty.error`, `common.field.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-016-12 | `crm.MergeForm` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-016-13 | `crm.MergeForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-016-14 | `crm.MergeForm` | `merge.same.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-016-15 | `crm.ContactListForm` | `srch_search` | The names found show while the search field is open; on a phone that field covers the list | Medium | Yes |
| f-016-16 | `crm.ContactListForm` | `btn_download` | The export has a button to download it; before, the link had no place | High | Yes |
| f-016-17 | `crm.LeadsForm` | `text_urgent` | The urgent mark is a text with an icon; a `Chip` is a button, and this one did nothing | High | Yes |
| f-016-18 | `crm.LeadsForm` | `btn_more` | The list loads 50 leads at a time, with “Show more” | Medium | Yes |
| f-016-19 | `crm.ImportForm` | `text_result` | The counts are spoken by screen readers; a `Heading` cannot do that | High | Yes |

### f-031: services, working hours and bookings

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 6 | No way to Working hours (f-031-2); a phone showed the whole week (f-031-8) |
| 2 Interaction states | 5 | Messages without a place (f-031-35, f-031-37 to f-031-39); days without free times (f-031-11) |
| 3 User journey | 3 | Changing a time could not be finished (f-031-9); saved questions and days could not be changed or removed (f-031-1, f-031-3, f-031-5); stopping a series without a question (f-031-15) |
| 4 AI slop risk | 9 | Calm and plain; the service cards are cards because each is a choice. The two nearly equal hour screens differ only in whose hours they hold |
| 5 Design system alignment | 5 | Dialog headlines and Cancel (f-031-16, f-031-17, f-031-25, f-031-26, f-031-31 to f-031-33) |
| 6 Responsive and accessibility | 5 | Switches without names (f-031-18, f-031-19, f-031-22, f-031-29); empty hours and the choice of a service out of keyboard reach (f-031-7, f-031-41); number keyboard (f-031-34); groups without a name (f-031-36, f-031-40) |
| 7 Unresolved decisions | 6 | Who cancelled (f-031-10); breaks in a day (f-031-4, f-031-6); roles of each call (f-031-21, f-031-24) |

Overall: 3 of 10, the lowest of passes 1 to 6.

#### services.ServicesForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title`, `hdg_intake` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `btn_add`, `btn_save` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `dg_services` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | None better (the theme has no table; `ListItem` cannot line up columns to compare) |
| `lnk_name` | `Link` | None better (`Button` in every row is too loud; a clickable `ListItem` may hold no other control, and this row does or is a cell of text) |
| `dlg_service` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `txt_name`, `txt_category`, `txt_form_name` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `txt_description` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `assist_description` | `components.AssistButton` | None better (reviewed under f-022) |
| `txt_duration`, `txt_price`, `txt_buffer`, `txt_travel`, `txt_notice`, `txt_window`, `txt_cancel` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value); corrected: f-031-34 |
| `cb_meeting`, `cb_practitioners` | `Checkbox` | None better (`Switch` is for a setting, `Chip` (filter) for narrowing a list; this is a choice inside a form) |
| `text_meeting_error` | `Text` with icon `mi:error` | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word); corrected: f-031-35 |
| `hdg_people` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout); corrected: f-031-36 |
| `dd_intake`, `dd_form` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `sw_active` | `Switch` | None better (`Checkbox` is for a choice saved with a form or one of several; `ToggleIconButton` has no word) |
| `card_intake` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `rp_fields` | `RepeatingPanel` (standard) of rows with a `TextBox` | None better (the theme repeats nothing by itself; each row holds the fields of its own kind) |
| `txt_choices` | `TextBox` (outlined) in the row | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `ibtn_remove_field` | `IconButton` | None better (`Button` with words takes too much room; `ToggleIconButton` is for a state that stays) |
| `btn_add_field` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `btn_save_intake`, `btn_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibtn_remove_field`, each with its `label`; switches with their `label`: `sw_active`; spoken when they appear: `text_meeting_error`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_add`, `btn_save`, one at a time; width: List, 1200px; `dg_services` wraps on a phone (`wrap_on` mobile); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** a choice has no action of its own: saved with the button of its form; more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### bookings.AvailabilityForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title`, `hdg_exceptions` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `dd_person` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `rp_week` | `RepeatingPanel` (standard) of weekday rows | None better (the theme repeats nothing by itself; each row holds the fields of its own kind) |
| `sw_day`, `sw_available` | `Switch` | None better (`Checkbox` is for a choice saved with a form or one of several; `ToggleIconButton` has no word) |
| `tp_start`, `tp_end`, `tp_ex_start`, `tp_ex_end` | `TimePicker` | None better (`TextBox` has no check of the time; `DropdownMenu` would need a line for every time) |
| `ibtn_add_hours`, `ibtn_remove_hours`, `ibtn_remove` | `IconButton` | None better (`Button` with words takes too much room; `ToggleIconButton` is for a state that stays) |
| `btn_save_hours` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `card_exceptions` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `dp_date` | `DatePicker` | None better (`TextBox` has no calendar and no check of the date) |
| `txt_reason` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `btn_add_exception` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `rp_exceptions` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibtn_add_hours`, `ibtn_remove_hours`, `ibtn_remove`, each with its `label`; switches with their `label`: `sw_day`, `sw_available`; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_save_hours`; width: Editor, 900px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** a choice has no action of its own: saved with the button of its form; the screen and its function differ on whose records: the function returns only the records the role may see. No fault.
- **Access:** Owner all; Manager all; Admin own; Staff own; Customer none; SignedOut none, as the access matrix.

#### settings.BookingTab

| Element | Component chosen | Better one found |
|---|---|---|
| `rp_week` | `RepeatingPanel` (standard) of weekday rows | None better (the theme repeats nothing by itself; each row holds the fields of its own kind) |
| `sw_day`, `sw_available` | `Switch` | None better (`Checkbox` is for a choice saved with a form or one of several; `ToggleIconButton` has no word) |
| `tp_start`, `tp_end`, `tp_ex_start`, `tp_ex_end` | `TimePicker` | None better (`TextBox` has no check of the time; `DropdownMenu` would need a line for every time) |
| `ibtn_add_hours`, `ibtn_remove_hours`, `ibtn_remove` | `IconButton` | None better (`Button` with words takes too much room; `ToggleIconButton` is for a state that stays) |
| `btn_save_hours` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `card_exceptions` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `hdg_exceptions` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `dp_date` | `DatePicker` | None better (`TextBox` has no calendar and no check of the date) |
| `txt_reason` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `btn_add_exception` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `rp_exceptions` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibtn_add_hours`, `ibtn_remove_hours`, `ibtn_remove`, each with its `label`; switches with their `label`: `sw_day`, `sw_available`; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_save_hours`; width: Settings, 1000px (a tab of `settings.SettingsForm`); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** a choice has no action of its own: saved with the button of its form. No fault.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### bookings.CalendarForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `btn_new` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `btn_hours` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `bgrp_view` | `ButtonGroup` (single choice) | None better (`Tabs` change the content, `RadioGroupPanel` takes a line for each choice) |
| `ibtn_prev`, `ibtn_next`, `ibtn_add` | `IconButton` | None better (`Button` with words takes too much room; `ToggleIconButton` is for a state that stays) |
| `btn_today` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `dd_person` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `cb_cancelled` | `Checkbox` | None better (`Switch` is for a setting, `Chip` (filter) for narrowing a list; this is a choice inside a form) |
| `grid_days` | `GridPanel` (standard) with a `RepeatingPanel` per day | None better (the theme has no grid and no calendar; `PaneLayout` holds two panes) |
| `chip_item` | `Chip` (assist) with icon | None better (`Button` is too large for the cell of a day; `ListItem` too wide) |
| `text_item_status` | `Text` with icon | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word) |
| `tmr_refresh` | `Timer` (standard) | None better (the theme has none) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibtn_prev`, `ibtn_next`, `ibtn_add`, each with its `label`; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_new`; width: List, 1200px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** the screen and its function differ on whose records: the function returns only the records the role may see. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff own; Customer none; SignedOut none, as the access matrix.

#### bookings.BookingForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `side_new` | The layout's sidesheet with `SidesheetContent` | None better (`Dialog` and `BottomSheet` cover the page during guided steps; `PaneLayout` is for a list with its detail) |
| `dd_service`, `dd_person`, `dd_meeting` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `dp_day` | `DatePicker` | None better (`TextBox` has no calendar and no check of the date) |
| `rp_slots` | `RepeatingPanel` (standard) of `Chip` (filter) | None better (as `chip_slot`) |
| `text_slots_error` | `Text` with icon `mi:error` | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word); corrected: f-031-37 |
| `chip_slot` | `Chip` (filter) | None better (`ButtonGroup` holds a few fixed choices and `DropdownMenu` hides them; free times vary in number and wrap) |
| `txt_address`, `txt_notes` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `txt_first`, `txt_email`, `txt_phone` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `rp_intake` | `RepeatingPanel` (standard) of `TextBox` | None better (the theme repeats nothing by itself; each row holds the fields of its own kind) |
| `btn_create`, `btn_move_save`, `btn_confirm`, `btn_complete`, `btn_do` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `li_facts` | `ListItem` rows | None better (`Text` has no second line and `Card` is for a subject with actions) |
| `text_status` | `Text` with icon | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word) |
| `btn_no_show`, `btn_move`, `btn_repeat`, `btn_cancel_booking`, `btn_do_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `rg_by` | `RadioGroupPanel` with `RadioButton` | None better (`DropdownMenu` hides the choices, which must be read side by side; `ButtonGroup` has no room for the words) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: `text_slots_error`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_create`, `btn_move_save`, `btn_confirm`, `btn_complete`, `btn_do`, one at a time; width: Editor, 900px; a new booking runs in the layout's sidesheet; empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** a choice has no action of its own: saved with the button of its form; more than one filled button: one shows at a time, or the others stand in a dialog; something that can be used has no tooltip: the fields or cards inside it have their tooltips; the screen and its function differ on whose records: the function returns only the records the role may see. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff own; Customer none; SignedOut none, as the access matrix.

#### bookings.PublicBookingForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title`, `hdg_done` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `rp_services` | `RepeatingPanel` (standard) of `InteractiveCard` | None better (`ListItem` has no room for the description and price) |
| `icard_service` | `InteractiveCard` | None better (`Card` cannot be clicked; `ListItem` has no room for the description and price); corrected: f-031-41 |
| `side_steps` | The layout's sidesheet with `SidesheetContent` | None better (`Dialog` and `BottomSheet` cover the page during guided steps; `PaneLayout` is for a list with its detail) |
| `dd_person`, `dd_meeting` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `dp_day` | `DatePicker` | None better (`TextBox` has no calendar and no check of the date) |
| `rp_slots` | `RepeatingPanel` (standard) of `Chip` (filter) | None better (as `chip_slot`) |
| `text_slots_error`, `text_accept_error` | `Text` with icon `mi:error` | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word); corrected: f-031-38 |
| `chip_slot` | `Chip` (filter) | None better (`ButtonGroup` holds a few fixed choices and `DropdownMenu` hides them; free times vary in number and wrap) |
| `text_zone` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `sw_zone` | `Switch` | None better (`Checkbox` is for a choice saved with a form or one of several; `ToggleIconButton` has no word) |
| `txt_address`, `txt_notes` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `txt_name`, `txt_email`, `txt_phone` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `rp_intake` | `RepeatingPanel` (standard) of `TextBox` | None better (the theme repeats nothing by itself; each row holds the fields of its own kind) |
| `cb_accept` | `Checkbox` | None better (`Switch` is for a setting, `Chip` (filter) for narrowing a list; this is a choice inside a form) |
| `lnk_policies` | `Link` | None better (`Button` in every row is too loud; a clickable `ListItem` may hold no other control, and this row does or is a cell of text) |
| `btn_book` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |

- **Controls:** It sits on the customer layout, which holds the help videos. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table, the service cards since f-031-41; names of icon-only buttons: none on this form; switches with their `label`: `sw_zone`; spoken when they appear: `text_slots_error`, `text_accept_error`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_book`; width: Public page, 900px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** something that can be used has no tooltip: the fields or cards inside it have their tooltips. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff all; Customer all; SignedOut all, as the access matrix.

#### bookings.ManageBookingForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `li_facts` | `ListItem` rows | None better (`Text` has no second line and `Card` is for a subject with actions) |
| `btn_reschedule`, `btn_do` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `dp_day` | `DatePicker` | None better (`TextBox` has no calendar and no check of the date) |
| `rp_slots` | `RepeatingPanel` (standard) of `Chip` (filter) | None better (as `chip_slot`) |
| `text_slots_error` | `Text` with icon `mi:error` | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word); corrected: f-031-39 |
| `chip_slot` | `Chip` (filter) | None better (`ButtonGroup` holds a few fixed choices and `DropdownMenu` hides them; free times vary in number and wrap) |
| `btn_cancel_booking`, `btn_do_cancel`, `btn_book_again` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `text_contact` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself); corrected: f-031-39 |

- **Controls:** It sits on the customer layout, which holds the help videos. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: `text_slots_error`, `text_contact`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_reschedule`, `btn_do`, one at a time; width: Public page, 900px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff all; Customer all; SignedOut all, as the access matrix.

#### bookings.RecurringForm

| Element | Component chosen | Better one found |
|---|---|---|
| `dlg_repeat`, `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `dd_pattern` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `dp_end` | `DatePicker` | None better (`TextBox` has no calendar and no check of the date) |
| `text_clashes` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself); corrected: f-031-40 |
| `btn_create`, `btn_do` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `rp_clashes` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `btn_stop` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `btn_cancel`, `btn_do_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |

- **Controls:** It opens over a page, whose layout holds the controls. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: `text_clashes`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_create`, `btn_do`, one at a time; width: Modal form, 480px; empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff own; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-031-1 | `services.ServicesForm` | `dd_form`, `ibtn_remove_field` | A saved set of questions can be changed, and a question removed | High | Yes |
| f-031-2 | `bookings.AvailabilityForm` | `btn_hours` on bookings.CalendarForm | No button led to this screen; the Calendar now has one | High | Yes |
| f-031-3 | `bookings.AvailabilityForm` | `ibtn_remove` | A day entered by mistake can be removed | High | Yes |
| f-031-4 | `bookings.AvailabilityForm` | `ibtn_add_hours` | A day can have a break | Medium | Yes |
| f-031-5 | `settings.BookingTab` | `ibtn_remove` | A day entered by mistake can be removed | High | Yes |
| f-031-6 | `settings.BookingTab` | `ibtn_add_hours` | A day can have a break | Medium | Yes |
| f-031-7 | `bookings.CalendarForm` | `ibtn_add` | Each empty hour has a button to book there | High | Yes |
| f-031-8 | `bookings.CalendarForm` | `grid_days` | Opens as one day on a phone | Medium | Yes |
| f-031-9 | `bookings.BookingForm` | `btn_move_save` | Changing the time had no button to finish; now it has | High | Yes |
| f-031-10 | `bookings.BookingForm` | `rg_by` | Cancelling asks who wanted it | High | Yes |
| f-031-11 | `bookings.PublicBookingForm` | `rp_slots` | A day without free times says so | High | Yes |
| f-031-12 | `bookings.PublicBookingForm` | `rp_slots` | After a clash everything typed stays | High | Yes: what the screen shows or does |
| f-031-13 | `bookings.ManageBookingForm` | `text_contact` | Once it is too late to change, the contact details show | High | Yes: what the screen shows or does |
| f-031-14 | `bookings.ManageBookingForm` | `btn_do`, `btn_do_cancel` | The buttons say “Cancel booking” and “Keep booking” | High | Yes: what the screen shows or does |
| f-031-15 | `bookings.RecurringForm` | `dlg_confirm` | Stopping a series asks first | High | Yes |
| f-031-16 | `services.ServicesForm` | `dlg_service` | The dialog has a headline and a button named for what it does | High | Yes |
| f-031-17 | `services.ServicesForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-031-18 | `services.ServicesForm` | `sw_active` | The switch has its name for screen readers | High | Yes |
| f-031-19 | `bookings.AvailabilityForm` | `sw_day`, `sw_available` | The switch has its name for screen readers | High | Yes |
| f-031-20 | `bookings.AvailabilityForm` | `availability.time.error`, `availability.date.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-031-21 | `bookings.AvailabilityForm` | Actions, List the team | The functions asked for at this point are named with the roles that may call them | High | Yes |
| f-031-22 | `settings.BookingTab` | `sw_day`, `sw_available` | The switch has its name for screen readers | High | Yes |
| f-031-23 | `settings.BookingTab` | `hours.time.error`, `hours.date.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-031-24 | `bookings.CalendarForm` | Actions, List the team | The functions asked for at this point are named with the roles that may call them | High | Yes |
| f-031-25 | `bookings.BookingForm` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-031-26 | `bookings.BookingForm` | `btn_cancel_booking` | The secondary action is an outlined button, not a text button | High | Yes |
| f-031-27 | `bookings.BookingForm` | `common.field.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-031-28 | `bookings.BookingForm` | `booking.status.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
| f-031-29 | `bookings.PublicBookingForm` | `sw_zone` | The switch has its name for screen readers | High | Yes |
| f-031-30 | `bookings.PublicBookingForm` | `common.field.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-031-31 | `bookings.ManageBookingForm` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-031-32 | `bookings.RecurringForm` | `dlg_repeat` | The dialog has a headline and a button named for what it does | High | Yes |
| f-031-33 | `bookings.RecurringForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-031-34 | `services.ServicesForm` | the seven number fields | The phone shows the number keyboard | Low | Yes |
| f-031-35 | `services.ServicesForm` | `text_meeting_error` | The message about a video call without a link has its place, and is spoken | High | Yes |
| f-031-36 | `services.ServicesForm` | `hdg_people` | The group of team members has its name above it | High | Yes |
| f-031-37 | `bookings.BookingForm` | `text_slots_error` | “Time just taken” and “no free times” have their place, and are spoken | High | Yes |
| f-031-38 | `bookings.PublicBookingForm` | `text_slots_error`, `text_accept_error` | The messages on the times and on the box to tick have their place, and are spoken | High | Yes |
| f-031-39 | `bookings.ManageBookingForm` | `text_slots_error`, `text_contact` | The reasons a booking was not moved have their place, and are spoken | High | Yes |
| f-031-40 | `bookings.RecurringForm` | `text_clashes` | The list of taken times has its name above it, and is spoken | High | Yes |
| f-031-41 | `bookings.PublicBookingForm` | `icard_service` | A service can be reached with Tab and chosen with Enter or Space; the theme's `InteractiveCard` heard only the mouse, as f-010-22 says. Corrected in `m3-custom-theme` | High | Yes |

### f-026: policies and legal pages

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 8 | The same list stands on a page and in Settings, by f-026; both open one editor |
| 2 Interaction states | 7 | A policy that is not published (f-026-3); refused entries (f-026-7, f-026-10, f-026-13) |
| 3 User journey | 5 | Deleting and taking down without a question (f-026-1, f-026-2, f-026-4) |
| 4 AI slop risk | 10 | Nothing: text and clauses, nothing decorative |
| 5 Design system alignment | 5 | State as a button (f-026-14, f-026-15); dialog headlines and Cancel (f-026-5, f-026-6, f-026-8, f-026-11, f-026-12) |
| 6 Responsive and accessibility | 7 | Switch without a name (f-026-9); a state that the keyboard stops on (f-026-14, f-026-15) |
| 7 Unresolved decisions | 9 | The warning about the web form and chat (f-026-2) |

Overall: 5 of 10, the lowest of passes 1 to 6.

#### policies.PolicyListForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `btn_add`, `btn_create`, `btn_do` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `rp_policies` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `lnk_edit` | `Link` | None better (`Button` in every row is too loud; a clickable `ListItem` may hold no other control, and this row does or is a cell of text) |
| `text_state` | `Text` with icon | Better than the `Chip` it replaces, and taken (f-026-14) |
| `dlg_new`, `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `dd_kind` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `txt_name` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `btn_cancel`, `btn_do_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `btn_delete` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_add`, `btn_create`, `btn_do`, one at a time; width: List, 1200px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### policies.PolicyEditorForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title`, `hdg_suggested` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `btn_publish`, `btn_do` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `btn_unpublish`, `btn_delete_clause`, `btn_add_own` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `text_state`, `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `rp_clauses` | `RepeatingPanel` (standard) of `Card` | None better (`ListItem` holds two lines and one control; `Carousel` is for pictures) |
| `txt_clause_title` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `txt_clause_text` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `sw_active` | `Switch` | None better (`Checkbox` is for a choice saved with a form or one of several; `ToggleIconButton` has no word) |
| `ibtn_up`, `ibtn_down` | `IconButton` | None better (`Button` with words takes too much room; `ToggleIconButton` is for a state that stays) |
| `btn_save_clause`, `btn_add_suggested`, `btn_do_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `assist_explain` | `components.AssistButton` | None better (reviewed under f-022) |
| `card_suggested` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `rp_suggested` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibtn_up`, `ibtn_down`, each with its `label`; switches with their `label`: `sw_active`; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_publish`, `btn_do`, one at a time; width: Editor, 900px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### public_pages.PolicyForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `text_version` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `rt_policy` | `RichText` (standard) | None better (`Text` has no formatting from the content) |
| `btn_home` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |

- **Controls:** It sits on the customer layout, which holds the help videos. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** no filled button; width: Public page, 900px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager all; Admin all; Staff all; Customer all; SignedOut all, as the access matrix.

#### settings.LegalPagesTab

| Element | Component chosen | Better one found |
|---|---|---|
| `btn_add`, `btn_create`, `btn_do` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `rp_policies` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `lnk_edit` | `Link` | None better (`Button` in every row is too loud; a clickable `ListItem` may hold no other control, and this row does or is a cell of text) |
| `text_state` | `Text` with icon | Better than the `Chip` it replaces, and taken (f-026-15) |
| `dlg_new`, `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `dd_kind` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `txt_name` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `btn_cancel`, `btn_do_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `btn_delete` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_add`, `btn_create`, `btn_do`, one at a time; width: Settings, 1000px (a tab of `settings.SettingsForm`); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### settings.LegalAckTab

| Element | Component chosen | Better one found |
|---|---|---|
| `li_legal`, `li_data` | `ListItem` | None better (`Text` has no second line and `Card` is for a subject with actions) |
| `text_statement` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `btn_setup` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** no filled button; width: Settings, 1000px (a tab of `settings.SettingsForm`); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager none; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-026-1 | `policies.PolicyListForm` | `dlg_confirm` | Deleting a draft asks first | High | Yes |
| f-026-2 | `policies.PolicyEditorForm` | `dlg_confirm` | Taking a page down warns that the web form and chat stop | High | Yes |
| f-026-3 | `public_pages.PolicyForm` | `hdg_title` | A policy that is not published shows a clear message | High | Yes: what the screen shows or does |
| f-026-4 | `settings.LegalPagesTab` | `dlg_confirm` | Deleting a draft asks first | High | Yes |
| — | `settings.LegalAckTab` | — | No finding of its own | — | — |
| f-026-5 | `policies.PolicyListForm` | `dlg_new` | The dialog has a headline and a button named for what it does | High | Yes |
| f-026-6 | `policies.PolicyListForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-026-7 | `policies.PolicyListForm` | `policies.name.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-026-8 | `policies.PolicyEditorForm` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-026-9 | `policies.PolicyEditorForm` | `sw_active` | The switch has its name for screen readers | High | Yes |
| f-026-10 | `policies.PolicyEditorForm` | `clause.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-026-11 | `settings.LegalPagesTab` | `dlg_new` | The dialog has a headline and a button named for what it does | High | Yes |
| f-026-12 | `settings.LegalPagesTab` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-026-13 | `settings.LegalPagesTab` | `policies.name.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-026-14 | `policies.PolicyListForm` | `text_state` | Draft or published is a text with an icon; a `Chip` is a button, and this one did nothing | High | Yes |
| f-026-15 | `settings.LegalPagesTab` | `text_state` | Draft or published is a text with an icon; a `Chip` is a button, and this one did nothing | High | Yes |

### f-018: email

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 9 | Three panels; the forwarding address comes first, as most clients need only that |
| 2 Interaction states | 7 | A failed check of the records (f-018-2) |
| 3 User journey | 7 | The standard wording replaced yours without a question (f-018-1) |
| 4 AI slop risk | 10 | Nothing: plain settings |
| 5 Design system alignment | 9 | The question before the change used no dialog (f-018-1) |
| 6 Responsive and accessibility | 9 | The failure was not told (f-018-2) |
| 7 Unresolved decisions | 9 | What “Use standard” does to your wording (f-018-1) |

Overall: 7 of 10, the lowest of passes 1 to 6.

#### settings.EmailTab

| Element | Component chosen | Better one found |
|---|---|---|
| `card_receive`, `card_send`, `card_templates` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `hdg_receive`, `hdg_inbound`, `hdg_send`, `hdg_templates` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `ibtn_copy` | `IconButton` | None better (`Button` with words takes too much room; `ToggleIconButton` is for a state that stays) |
| `text_forward`, `text_edited`, `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `li_from` | `ListItem` | None better (`Text` has no second line and `Card` is for a subject with actions) |
| `rp_records` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `btn_request`, `btn_do_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `btn_check`, `btn_reset` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `dd_type`, `dd_language` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `txt_subject` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `txt_message` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `btn_save`, `btn_do` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibtn_copy`, each with its `label`; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_save`, `btn_do`, one at a time; width: Settings, 1000px (a tab of `settings.SettingsForm`); empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** a role on the screen may not use its function: the button or panel is hidden from that role; more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-018-1 | `settings.EmailTab` | `dlg_confirm` | Going back to the standard wording asks first | High | Yes |
| f-018-2 | `settings.EmailTab` | `email.records.error` | An action that fails has its own message, which this phrase key holds | High | Yes |

### f-022: AI

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 8 | The key, its level and its use in order; the reason for a pause had no place (f-022-5) |
| 2 Interaction states | 4 | Pause, waiting and no draft without a place or a message (f-022-2, f-022-5, f-022-7) |
| 3 User journey | 5 | Saving a key sent the Owner to another page for the Vault code (f-022-1) |
| 4 AI slop risk | 10 | Nothing: one small button beside the field |
| 5 Design system alignment | 7 | Dialog headline and Cancel (f-022-3, f-022-4) |
| 6 Responsive and accessibility | 6 | Results not spoken (f-022-5, f-022-7); number keyboard (f-022-6) |
| 7 Unresolved decisions | 7 | How the Vault is opened from here (f-022-1) |

Overall: 4 of 10, the lowest of passes 1 to 6.

#### settings.AiTab

| Element | Component chosen | Better one found |
|---|---|---|
| `card_key`, `card_usage` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `hdg_key`, `hdg_usage` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `text_privacy`, `text_vault` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `text_paused` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself); corrected: f-022-5 |
| `txt_key`, `txt_vault_code` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `btn_test`, `btn_vault_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `dd_preset`, `dd_month` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `txt_ceiling` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value); corrected: f-022-6 |
| `btn_save`, `btn_vault_open` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `dlg_vault` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `li_spend` | `ListItem` | None better (`Text` has no second line and `Card` is for a subject with actions) |
| `lpi_spend` | `LinearProgressIndicator` | None better (`CircularProgressIndicator` and `LoadingIndicator` show no part done and have no place in the line of the page) |
| `dg_usage` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | None better (the theme has no table; `ListItem` cannot line up columns to compare) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: `text_paused`, `text_vault`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_save`, `btn_vault_open`, one at a time; width: Settings, 1000px (a tab of `settings.SettingsForm`); `dg_usage` wraps on a phone (`wrap_on` mobile); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager none; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### components.AssistButton

| Element | Component chosen | Better one found |
|---|---|---|
| `ibtn_assist`, `ibtn_copy` | `IconButton` | None better (`Button` with words takes too much room; `ToggleIconButton` is for a state that stays) |
| `dlg_assist` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `dd_assist` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `txt_hint`, `txt_result` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `btn_run` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `lpi_wait` | `LinearProgressIndicator` | None better (`CircularProgressIndicator` and `LoadingIndicator` show no part done and have no place in the line of the page) |
| `text_state` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself); corrected: f-022-7 |
| `btn_insert`, `btn_replace`, `btn_append`, `btn_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |

- **Controls:** It opens over a page, whose layout holds the controls. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibtn_assist`, `ibtn_copy`, each with its `label`; spoken when they appear: `text_state`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_run`; width: Modal detail, 640px; empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager all; Admin all; Staff all; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-022-1 | `settings.AiTab` | `dlg_vault` | The Vault code is asked for here, on the same screen | High | Yes |
| f-022-2 | `components.AssistButton` | `txt_result` | Each reason for no draft has its own message | High | Yes: what the screen shows or does |
| f-022-3 | `components.AssistButton` | `dlg_assist` | The dialog has a headline and a button named for what it does | High | Yes |
| f-022-4 | `components.AssistButton` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-022-5 | `settings.AiTab` | `text_paused` | The reason why AI is paused has its place, and is spoken | High | Yes |
| f-022-6 | `settings.AiTab` | `txt_ceiling` | The phone shows the number keyboard | Low | Yes |
| f-022-7 | `components.AssistButton` | `text_state` | The waiting message and the reasons for no draft have their place, and are spoken | High | Yes |

### f-043: knowledge

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 8 | Questions, replies and preview in three tabs |
| 2 Interaction states | 8 | The dialog did not say whether it adds or edits (f-043-2) |
| 3 User journey | 7 | An item went out of use without a question (f-043-1) |
| 4 AI slop risk | 10 | Nothing: a list and a short editor |
| 5 Design system alignment | 7 | Dialog headline and Cancel (f-043-2, f-043-3) |
| 6 Responsive and accessibility | 6 | Search covers the list on a phone (f-043-4) |
| 7 Unresolved decisions | 9 | What an archived item means (f-043-1) |

Overall: 6 of 10, the lowest of passes 1 to 6.

#### knowledge.KnowledgeForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `tabs_kind` | `Tabs` | None better (`ButtonGroup` is for a choice, `NavigationBar` and `NavigationLink` for the pages of the application, `PaneLayout` for a list with its detail) |
| `btn_add`, `btn_save`, `btn_do` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `srch_items` | `SearchBar` | None better (`TextBox` has no suggestions); corrected: f-043-4 |
| `dd_status` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `dg_items` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | None better (the theme has no table; `ListItem` cannot line up columns to compare) |
| `lnk_item` | `Link` | None better (`Button` in every row is too loud; a clickable `ListItem` may hold no other control, and this row does or is a cell of text) |
| `dlg_item`, `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `txt_title`, `txt_category` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `txt_answer`, `txt_sample` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `cb_channels` | `Checkbox` | None better (`Switch` is for a setting, `Chip` (filter) for narrowing a list; this is a choice inside a form) |
| `assist_faq` | `components.AssistButton` | None better (reviewed under f-022) |
| `btn_approve`, `btn_cancel`, `btn_do_cancel`, `btn_preview` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `btn_archive` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `rp_pack` | `RepeatingPanel` (standard) of `Card` | None better (`ListItem` holds two lines and one control; `Carousel` is for pictures) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_add`, `btn_save`, `btn_do`, one at a time; width: List, 1200px; `dg_items` wraps on a phone (`wrap_on` mobile); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** a role on the screen may not use its function: the button or panel is hidden from that role; more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff all; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-043-1 | `knowledge.KnowledgeForm` | `dlg_confirm` | Taking an item out of use asks first | High | Yes |
| f-043-2 | `knowledge.KnowledgeForm` | `dlg_item` | The dialog has a headline and a button named for what it does | High | Yes |
| f-043-3 | `knowledge.KnowledgeForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-043-4 | `knowledge.KnowledgeForm` | `srch_items` | The titles found show while the search field is open; on a phone that field covers the list | Medium | Yes |

### f-048: inbox

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 7 | Order not stated (f-048-1); no end to the list (f-048-9) |
| 2 Interaction states | 5 | No draft, AI paused and refused replies without a place or a message (f-048-3, f-048-6, f-048-7, f-048-11) |
| 3 User journey | 6 | “Send my version” could send an unchanged text (f-048-2) |
| 4 AI slop risk | 10 | Nothing: conversation first, utility language |
| 5 Design system alignment | 5 | State as a button (f-048-8); dialogs and Cancel (f-048-4, f-048-5) |
| 6 Responsive and accessibility | 7 | A state that the keyboard stops on (f-048-8); messages not spoken (f-048-11) |
| 7 Unresolved decisions | 7 | Words to be marked that no data holds (f-048-10) |

Overall: 5 of 10, the lowest of passes 1 to 6.

#### inbox.InboxForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `tabs_view` | `Tabs` | None better (`ButtonGroup` is for a choice, `NavigationBar` and `NavigationLink` for the pages of the application, `PaneLayout` for a list with its detail) |
| `dd_channel`, `dd_status`, `dd_class` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `rp_threads` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `lnk_thread` | `Link` | None better (`Button` in every row is too loud; a clickable `ListItem` may hold no other control, and this row does or is a cell of text) |
| `text_flags` | `Text` with icon | Better than the `Chip` it replaces, and taken (f-048-8) |
| `btn_release` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `btn_more` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action); corrected: f-048-9 |
| `btn_setup` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_setup`; width: List, 1200px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** the screen and its function differ on whose records: the function returns only the records the role may see. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff own; Customer none; SignedOut none, as the access matrix.

#### inbox.ThreadForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title`, `hdg_summary` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `li_contact` | `ListItem` | None better (`Text` has no second line and `Card` is for a subject with actions) |
| `lnk_contact` | `Link` | None better (`Button` in every row is too loud; a clickable `ListItem` may hold no other control, and this row does or is a cell of text) |
| `rp_messages` | `RepeatingPanel` (standard) of `Card` | None better (`ListItem` holds two lines and one control; `Carousel` is for pictures) |
| `li_reasons` | `ListItem` | None better (`Text` has no second line and `Card` is for a subject with actions); corrected: f-048-10 |
| `text_draft_state` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself); corrected: f-048-11 |
| `txt_draft` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `btn_approve`, `btn_confirm_reject`, `btn_save_faq` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `btn_send_edit`, `btn_redraft`, `btn_faq_cancel`, `btn_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `btn_reject` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `dd_saved` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `assist_reply` | `components.AssistButton` | None better (reviewed under f-022) |
| `dlg_reason`, `dlg_faq` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `txt_reason` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `text_faq` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: `text_draft_state`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_approve`, `btn_confirm_reject`, `btn_save_faq`, one at a time; width: Editor, 900px; empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** more than one filled button: one shows at a time, or the others stand in a dialog; the screen and its function differ on whose records: the function returns only the records the role may see. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff own; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-048-1 | `inbox.InboxForm` | `rp_threads` | The newest shows first | Low | Yes |
| f-048-2 | `inbox.ThreadForm` | `btn_send_edit` | “Send my version” works only once the text is changed | Medium | Yes |
| f-048-3 | `inbox.ThreadForm` | `txt_draft` | When AI is paused, it says so | High | Yes: what the screen shows or does |
| f-048-4 | `inbox.ThreadForm` | `dlg_reason`, `dlg_faq` | The dialog has a headline and a button named for what it does | High | Yes |
| f-048-5 | `inbox.ThreadForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-048-6 | `inbox.ThreadForm` | `thread.too_long.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-048-7 | `inbox.ThreadForm` | `thread.faq.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
| f-048-8 | `inbox.InboxForm` | `text_flags` | Channel, urgency and waiting are a text with icons; a `Chip` is a button, and this one did nothing | High | Yes |
| f-048-9 | `inbox.InboxForm` | `btn_more` | The list loads 50 conversations at a time, with “Show more” | Medium | Yes |
| f-048-10 | `inbox.ThreadForm` | `li_reasons` | One line for each reason; the screen asked for marked words, which neither the data nor the component holds | High | Yes |
| f-048-11 | `inbox.ThreadForm` | `text_draft_state` | “There is no draft” has its place, and is spoken | High | Yes |

### f-049: action queue and approval

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 8 | Two controls for “Later” (f-049-1) |
| 2 Interaction states | 7 | A wrong time to return (f-049-6); a rejection without a reason (f-049-2) |
| 3 User journey | 7 | A reply could be rejected and nobody would know why (f-049-2) |
| 4 AI slop risk | 9 | Cards with a title, a line and actions; each holds one item to act on. The cards look alike, and their kind shows in the title |
| 5 Design system alignment | 6 | State as a button (f-049-7); dialog and Cancel (f-049-4, f-049-5) |
| 6 Responsive and accessibility | 7 | A state that the keyboard stops on (f-049-7); number keyboard (f-049-8) |
| 7 Unresolved decisions | 7 | Sending on its own before the pledge (f-049-3) |

Overall: 6 of 10, the lowest of passes 1 to 6.

#### queue.ActionQueueForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `dd_kind` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `rp_items` | `RepeatingPanel` (standard) of `Card` | None better (`ListItem` holds two lines and one control; `Carousel` is for pictures) |
| `text_priority` | `Text` with icon | Better than the `Chip` it replaces, and taken (f-049-7) |
| `btn_approve`, `btn_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `btn_edit`, `btn_reject`, `btn_dismiss`, `btn_refresh` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `ibm_snooze` | `IconButtonMenu` | None better (`ButtonMenu` needs words on every row; `FabMenu` is for a whole screen) |
| `mnu_snooze_hour`, `mnu_snooze_tomorrow`, `mnu_snooze_choose` | `MenuItem` | None better (the only row of a menu) |
| `dlg_note` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `txt_note` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `dp_until` | `DatePicker` | None better (`TextBox` has no calendar and no check of the date) |
| `tp_until` | `TimePicker` | None better (`TextBox` has no check of the time; `DropdownMenu` would need a line for every time) |
| `btn_save_note` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibm_snooze`, each with its `label`; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_save_note`; width: Dashboard, 1200px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager all; Admin all; Staff all; Customer none; SignedOut none, as the access matrix.

#### settings.ApprovalTab

| Element | Component chosen | Better one found |
|---|---|---|
| `card_mode`, `card_front`, `card_follow` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `hdg_mode`, `hdg_front`, `hdg_follow` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `rg_mode` | `RadioGroupPanel` with `RadioButton` | None better (`DropdownMenu` hides the choices, which must be read side by side; `ButtonGroup` has no room for the words) |
| `text_pledge` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `dd_assignee` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `txt_high`, `txt_delay`, `txt_attempts` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value); corrected: f-049-8 |
| `btn_save` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_save`; width: Settings, 1000px (a tab of `settings.SettingsForm`); empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** a choice has no action of its own: saved with the button of its form. No fault.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-049-1 | `queue.ActionQueueForm` | `ibm_snooze` | Two buttons did the same (“Later”); one is left | Medium | Yes |
| f-049-2 | `queue.ActionQueueForm` | `txt_note` | A rejection needs a reason | High | Yes: what the screen shows or does |
| f-049-3 | `settings.ApprovalTab` | `rg_mode` | Sending without approval cannot be chosen before the pledge is given | High | Yes |
| f-049-4 | `queue.ActionQueueForm` | `dlg_note` | The dialog has a headline and a button named for what it does | High | Yes |
| f-049-5 | `queue.ActionQueueForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-049-6 | `queue.ActionQueueForm` | `queue.until.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-049-7 | `queue.ActionQueueForm` | `text_priority` | Urgent or normal is a text with an icon; a `Chip` is a button, and this one did nothing | High | Yes |
| f-049-8 | `settings.ApprovalTab` | `txt_high`, `txt_delay`, `txt_attempts` | The phone shows the number keyboard | Low | Yes |

### f-020: channels and the enquiry form

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 10 | Nothing: the form asks five things in one order; Channels starts with the line to paste |
| 2 Interaction states | 5 | Errors without a place beside the field (f-020-1); wrong website address (f-020-2); too many tries (f-020-3) |
| 3 User journey | 7 | What was typed was lost on an error (f-020-1) |
| 4 AI slop risk | 10 | Nothing: a short form |
| 5 Design system alignment | 9 | Messages for the whole form had no element (f-020-4) |
| 6 Responsive and accessibility | 7 | Messages not spoken (f-020-1, f-020-4) |
| 7 Unresolved decisions | 9 | Where each message stands (f-020-4) |

Overall: 5 of 10, the lowest of passes 1 to 6.

#### capture.EnquiryForm

| Element | Component chosen | Better one found |
|---|---|---|
| `txt_title` | `<h1>` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `txt_name`, `txt_trap` | `<input type="text">` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `txt_email` | `<input type="email">` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `txt_phone` | `<input type="tel">` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `txt_message` | `<textarea>` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `lnk_privacy`, `lnk_help` | `<a>` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `btn_send` | `<button type="submit">` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `txt_error` | `<p role="alert">` | None better (a page served by the server cannot hold theme components; the browser's own element is used); corrected: f-020-4 |
| `txt_done` | `<p role="status">` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |

- **Controls:** The page holds its own link to the help video, `lnk_help`; a visitor has no tooltips switch and no dashboard. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: `txt_error`, `txt_done`. Focus, motion, touch area and contrast come from the page's own styles, measured by test DC-12. No state shows by colour alone.
- **Other checks:** no filled button; width: Modal form, 480px; empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager all; Admin all; Staff all; Customer all; SignedOut all, as the access matrix.

#### settings.ChannelsTab

| Element | Component chosen | Better one found |
|---|---|---|
| `card_web`, `card_states` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `hdg_web`, `hdg_states` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `text_code` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `ibtn_copy` | `IconButton` | None better (`Button` with words takes too much room; `ToggleIconButton` is for a state that stays) |
| `txt_domains` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `btn_save` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `rp_channels` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `slot_whatsapp` | `settings.WhatsAppTab` | None better (the tab of its own feature, reviewed there) |
| `slot_sms` | `settings.SmsTab` | None better (the tab of its own feature, reviewed there) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibtn_copy`, each with its `label`; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_save`; width: Settings, 1000px (a tab of `settings.SettingsForm`); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager none; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-020-1 | `capture.EnquiryForm` | `txt_email`, `txt_phone` | Errors show beside the field; what was typed stays | High | Yes: what the screen shows or does |
| f-020-2 | `settings.ChannelsTab` | `txt_domains` | A wrong website address is refused with an example | High | Yes: what the screen shows or does |
| f-020-3 | `capture.EnquiryForm` | `enquiry.rate.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
| f-020-4 | `capture.EnquiryForm` | `txt_error` | The messages for the whole form have their place, and are spoken | High | Yes |

### f-044: website chat

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 9 | The chat opens with what it is: an AI assistant |
| 2 Interaction states | 5 | A failed message, a limit and a closed chat without a place (f-044-2, f-044-4, f-044-6) |
| 3 User journey | 6 | The voice notice could not be refused (f-044-1); a failed message was lost (f-044-2) |
| 4 AI slop risk | 10 | Nothing: a plain chat window |
| 5 Design system alignment | 8 | Two choices without a name (f-044-8) |
| 6 Responsive and accessibility | 6 | Switch without a name (f-044-5); messages not spoken (f-044-6, f-044-7); number keyboard (f-044-9) |
| 7 Unresolved decisions | 8 | Where the website line is copied (f-044-3) |

Overall: 5 of 10, the lowest of passes 1 to 6.

#### webchat.ChatWidgetForm

| Element | Component chosen | Better one found |
|---|---|---|
| `txt_ai` | `<p>` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `lnk_privacy`, `lnk_help` | `<a>` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `rp_messages` | `<ol role="log">` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `txt_waiting` | `<p role="status">` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `txt_error` | `<p role="alert">` | None better (a page served by the server cannot hold theme components; the browser's own element is used); corrected: f-044-6 |
| `txt_message` | `<textarea>` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `btn_send` | `<button type="submit">` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `card_details` | `<fieldset>` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `txt_name`, `txt_contact` | `<input type="text">` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `btn_details`, `btn_skip`, `btn_voice_continue`, `btn_voice_cancel`, `btn_play` | `<button>` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `btn_mic` | `<button>` with an icon and a text label | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `dlg_voice` | `<dialog>` with a heading | None better (a page served by the server cannot hold theme components; the browser's own element is used) |
| `sw_speak` | `<input type="checkbox" role="switch">` with a `<label>` | None better (a page served by the server cannot hold theme components; the browser's own element is used) |

- **Controls:** The page holds its own link to the help video, `lnk_help`; a visitor has no tooltips switch and no dashboard. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: `rp_messages`, `txt_waiting`, `txt_error`. Focus, motion, touch area and contrast come from the page's own styles, measured by test DC-12. No state shows by colour alone.
- **Other checks:** no filled button; width: Modal form, 480px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager all; Admin all; Staff all; Customer all; SignedOut all, as the access matrix.

#### settings.WebchatTab

| Element | Component chosen | Better one found |
|---|---|---|
| `sw_enabled` | `Switch` | None better (`Checkbox` is for a choice saved with a form or one of several; `ToggleIconButton` has no word) |
| `text_enabled_error` | `Text` with icon `mi:error` | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word); corrected: f-044-7 |
| `hdg_position` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout); corrected: f-044-8 |
| `rg_position` | `RadioGroupPanel` with `RadioButton` | None better (`DropdownMenu` hides the choices, which must be read side by side; `ButtonGroup` has no room for the words) |
| `txt_greeting` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `txt_days` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value); corrected: f-044-9 |
| `text_code` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `ibtn_copy` | `IconButton` | None better (`Button` with words takes too much room; `ToggleIconButton` is for a state that stays) |
| `btn_save` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibtn_copy`, each with its `label`; switches with their `label`: `sw_enabled`; spoken when they appear: `text_enabled_error`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_save`; width: Settings, 1000px (a tab of `settings.SettingsForm`); empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** a choice has no action of its own: saved with the button of its form. No fault.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-044-1 | `webchat.ChatWidgetForm` | `btn_voice_cancel` | The notice before speaking can be refused | High | Yes |
| f-044-2 | `webchat.ChatWidgetForm` | `txt_message` | A message that fails to send stays in the box | High | Yes: what the screen shows or does |
| f-044-3 | `settings.WebchatTab` | `ibtn_copy` | The line for the website can be copied here | Medium | Yes |
| f-044-4 | `webchat.ChatWidgetForm` | `chat.contact.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-044-5 | `settings.WebchatTab` | `sw_enabled` | The switch has its name for screen readers | High | Yes |
| f-044-6 | `webchat.ChatWidgetForm` | `txt_error` | A message that was not sent, a limit and a closed chat have their place, and are spoken | High | Yes |
| f-044-7 | `settings.WebchatTab` | `text_enabled_error` | The reason why the chat cannot be switched on has its place, and is spoken | High | Yes |
| f-044-8 | `settings.WebchatTab` | `hdg_position` | The two choices of position have their name above them | High | Yes |
| f-044-9 | `settings.WebchatTab` | `txt_days` | The phone shows the number keyboard | Low | Yes |

### f-045: voice

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 10 | Nothing: one switch, one voice, one sample |
| 2 Interaction states | 7 | A refused voice without a message (f-045-2) |
| 3 User journey | 9 | The sample can be paused by the monthly limit, and says so |
| 4 AI slop risk | 10 | Nothing: three controls |
| 5 Design system alignment | 9 | The switch stood without its label (f-045-1) |
| 6 Responsive and accessibility | 7 | Switch without a name (f-045-1) |
| 7 Unresolved decisions | 10 | Nothing: nothing left open |

Overall: 7 of 10, the lowest of passes 1 to 6.

#### settings.VoiceTab

| Element | Component chosen | Better one found |
|---|---|---|
| `sw_voice` | `Switch` | None better (`Checkbox` is for a choice saved with a form or one of several; `ToggleIconButton` has no word) |
| `dd_voice` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `ibtn_sample` | `IconButton` | None better (`Button` with words takes too much room; `ToggleIconButton` is for a state that stays) |
| `btn_save` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: `ibtn_sample`, each with its `label`; switches with their `label`: `sw_voice`; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_save`; width: Settings, 1000px (a tab of `settings.SettingsForm`); empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** a choice has no action of its own: saved with the button of its form. No fault.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-045-1 | `settings.VoiceTab` | `sw_voice` | The switch has its name for screen readers | High | Yes |
| f-045-2 | `settings.VoiceTab` | `common.field.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |

### f-046: WhatsApp

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 9 | State, cost, action, templates, in that order |
| 2 Interaction states | 6 | Two refusals without a message (f-046-3) |
| 3 User journey | 6 | Disconnecting without a question (f-046-1) |
| 4 AI slop risk | 10 | Nothing: plain settings |
| 5 Design system alignment | 7 | Dialog headline (f-046-2) |
| 6 Responsive and accessibility | 9 | The failures were not told (f-046-3) |
| 7 Unresolved decisions | 9 | What disconnecting stops (f-046-1) |

Overall: 6 of 10, the lowest of passes 1 to 6.

#### settings.WhatsAppTab

| Element | Component chosen | Better one found |
|---|---|---|
| `card_wa` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `hdg_wa` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `li_number` | `ListItem` | None better (`Text` has no second line and `Card` is for a subject with actions) |
| `text_cost`, `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `btn_connect`, `btn_test`, `btn_do_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `btn_disconnect`, `btn_resubmit` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `dg_templates` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | None better (the theme has no table; `ListItem` cannot line up columns to compare) |
| `dlg_confirm` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `btn_do` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_do`; width: Settings, 1000px (a tab of `settings.SettingsForm`); `dg_templates` wraps on a phone (`wrap_on` mobile); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager none; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-046-1 | `settings.WhatsAppTab` | `dlg_confirm` | Disconnecting asks first | High | Yes |
| f-046-2 | `settings.WhatsAppTab` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-046-3 | `settings.WhatsAppTab` | `whatsapp.not_available.error`, `whatsapp.not_connected.error` | An action that fails has its own message, which this phrase key holds | High | Yes |

### f-047: text messages

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 9 | Steps first, then the details, then the phone's state |
| 2 Interaction states | 6 | A phone that is not connected (f-047-4) |
| 3 User journey | 4 | Saving sent the Owner to another page for the Vault code (f-047-2); disconnecting without a question (f-047-1) |
| 4 AI slop risk | 10 | Nothing: plain settings |
| 5 Design system alignment | 7 | Dialog headline (f-047-3) |
| 6 Responsive and accessibility | 9 | The failure was not told (f-047-4) |
| 7 Unresolved decisions | 8 | How the Vault is opened from here (f-047-2) |

Overall: 4 of 10, the lowest of passes 1 to 6.

#### settings.SmsTab

| Element | Component chosen | Better one found |
|---|---|---|
| `card_sms` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `hdg_sms` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `text_steps`, `text_notice`, `text_confirm`, `text_vault` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `cb_understand` | `Checkbox` | None better (`Switch` is for a setting, `Chip` (filter) for narrowing a list; this is a choice inside a form) |
| `txt_user`, `txt_password`, `txt_signing`, `txt_passphrase`, `txt_vault_code` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `btn_connect`, `btn_test`, `btn_do_cancel`, `btn_vault_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `li_phone` | `ListItem` | None better (`Text` has no second line and `Card` is for a subject with actions) |
| `btn_disconnect` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `dlg_confirm`, `dlg_vault` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `btn_do`, `btn_vault_open` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: `text_vault`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_do`, `btn_vault_open`, one at a time; width: Settings, 1000px (a tab of `settings.SettingsForm`); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager none; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-047-1 | `settings.SmsTab` | `dlg_confirm` | Disconnecting asks first | High | Yes |
| f-047-2 | `settings.SmsTab` | `dlg_vault` | The Vault code is asked for here, on the same screen | High | Yes |
| f-047-3 | `settings.SmsTab` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-047-4 | `settings.SmsTab` | `sms.not_connected.error` | An action that fails has its own message, which this phrase key holds | High | Yes |

### f-005: dashboard and analytics

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 8 | Dates shown for every period (f-005-1) |
| 2 Interaction states | 7 | A wrong period unexplained (f-005-2) |
| 3 User journey | 9 | The dashboard has its Return; the figures lead on to Analytics |
| 4 AI slop risk | 8 | A row of like cards is the pattern to doubt; each holds one figure the role needs, and the trend sets it apart only now (f-005-5) |
| 5 Design system alignment | 7 | Cancel as a text button (f-005-4); no component for the trend (f-005-5) |
| 6 Responsive and accessibility | 7 | The change could be read by colour alone (f-005-5) |
| 7 Unresolved decisions | 6 | What a card shows (f-005-5); which role loads the alerts (f-005-3) |

Overall: 7 of 10, the lowest of passes 1 to 6.

#### dashboard.DashboardForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title`, `hdg_activity` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `btn_return`, `btn_dismiss`, `btn_more` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `bgrp_period` | `ButtonGroup` (single choice) | None better (`Tabs` change the content, `RadioGroupPanel` takes a line for each choice) |
| `dp_start`, `dp_end` | `DatePicker` | None better (`TextBox` has no calendar and no check of the date) |
| `rp_alerts` | `RepeatingPanel` (standard) of `Card` | None better (`ListItem` holds two lines and one control; `Carousel` is for pictures) |
| `btn_act` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `rp_cards` | `RepeatingPanel` (standard) of `Card` in a `FlowPanel` (standard) | None better (`ListItem` holds two lines and one control; `Carousel` is for pictures) |
| `text_change` | `Text` with icon | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word); corrected: f-005-5 |
| `plot_trend` | `Plot` (standard) | None better (the theme has no chart; `LinearProgressIndicator` shows one value); corrected: f-005-5 |
| `lnk_customer` | `Link` | None better (`Button` in every row is too loud; a clickable `ListItem` may hold no other control, and this row does or is a cell of text) |
| `card_activity` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `rp_activity` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `btn_analytics` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_analytics`; width: Dashboard, 1200px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** a container has no row of its own: the panel belongs to the page's template; a role on the screen may not use its function: the button or panel is hidden from that role. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff all; Customer none; SignedOut none, as the access matrix.

#### analytics.AnalyticsForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `tabs_view` | `Tabs` | None better (`ButtonGroup` is for a choice, `NavigationBar` and `NavigationLink` for the pages of the application, `PaneLayout` for a list with its detail) |
| `dp_start`, `dp_end` | `DatePicker` | None better (`TextBox` has no calendar and no check of the date) |
| `dg_view` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | None better (the theme has no table; `ListItem` cannot line up columns to compare) |
| `btn_csv`, `btn_pdf`, `btn_cancel_report` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `dd_frequency` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `btn_schedule` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `rp_schedules` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_schedule`; width: List, 1200px; `dg_view` wraps on a phone (`wrap_on` mobile); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager all; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-005-1 | `dashboard.DashboardForm` | `dp_start`, `dp_end` | The two dates show only for “Custom” | Low | Yes |
| f-005-2 | `analytics.AnalyticsForm` | `dp_end` | A wrong period is refused with a reason | High | Yes: what the screen shows or does |
| f-005-3 | `dashboard.DashboardForm` | Actions, Page load, period | The functions asked for at this point are named with the roles that may call them | High | Yes |
| f-005-4 | `analytics.AnalyticsForm` | `btn_cancel_report` | The secondary action is an outlined button, not a text button | High | Yes |
| f-005-5 | `dashboard.DashboardForm` | `text_change`, `plot_trend` | Each card shows the change in words and with an arrow, and the trend as a small line; no component was named for either | High | Yes |

### f-007: help

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 8 | The list of messages had no end (f-007-4) |
| 2 Interaction states | 5 | Refused screenshot, daily limit and unreadable messages without a place (f-007-1, f-007-2) |
| 3 User journey | 8 | Small link to open a message (f-007-3) |
| 4 AI slop risk | 10 | Nothing: a form and a list |
| 5 Design system alignment | 6 | A link where the row itself can be clicked (f-007-3) |
| 6 Responsive and accessibility | 7 | Messages not spoken (f-007-2) |
| 7 Unresolved decisions | 9 | Older messages (f-007-4) |

Overall: 5 of 10, the lowest of passes 1 to 6.

#### help.HelpForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title`, `hdg_tickets` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `text_targets`, `text_privacy` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `rg_type` | `RadioGroupPanel` with `RadioButton` | None better (`DropdownMenu` hides the choices, which must be read side by side; `ButtonGroup` has no room for the words) |
| `cb_stops` | `Checkbox` | None better (`Switch` is for a setting, `Chip` (filter) for narrowing a list; this is a choice inside a form) |
| `txt_subject` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `txt_message`, `txt_reply` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `fu_screenshot` | `FileLoader` | None better (the only component that takes a file) |
| `text_file_error` | `Text` with icon `mi:error` | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word); corrected: f-007-2 |
| `btn_send` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `card_tickets` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `rp_tickets` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `li_ticket` | `ListItem` | Better than the `Link` it replaces, and taken (f-007-3) |
| `btn_more` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action); corrected: f-007-4 |
| `text_unavailable` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself); corrected: f-007-2 |
| `rp_thread` | `RepeatingPanel` (standard) of `Card` | None better (`ListItem` holds two lines and one control; `Carousel` is for pictures) |
| `btn_reply` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: `text_file_error`, `text_unavailable`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_send`; width: Editor, 900px; empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** a choice has no action of its own: saved with the button of its form. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff all; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-007-1 | `help.HelpForm` | `fu_screenshot`, `btn_send` | A wrong screenshot or too many messages in a day is explained | High | Yes: what the screen shows or does |
| f-007-2 | `help.HelpForm` | `text_file_error`, `text_unavailable` | The messages on a refused screenshot and on unreadable messages have their place, and are spoken | High | Yes |
| f-007-3 | `help.HelpForm` | `li_ticket` | The whole row opens the message, in place of a small link inside it | High | Yes |
| f-007-4 | `help.HelpForm` | `btn_more` | Older messages can be loaded | Medium | Yes |

### f-008: your data, and closing the account

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 6 | Nothing led to Data requests (f-008-1) |
| 2 Interaction states | 5 | An export that runs, is not ready or has ended (f-008-2, f-008-3, f-008-5); storage out of reach (f-008-6) |
| 3 User journey | 6 | On the closing page nothing showed that the export runs (f-008-3) |
| 4 AI slop risk | 10 | Nothing: plain panels |
| 5 Design system alignment | 9 | A text that nothing shows (f-008-7) |
| 6 Responsive and accessibility | 7 | Messages not spoken (f-008-6) |
| 7 Unresolved decisions | 9 | The sign-in message, which stood twice (f-008-7) |

Overall: 5 of 10, the lowest of passes 1 to 6.

#### settings.DataTab

| Element | Component chosen | Better one found |
|---|---|---|
| `card_export`, `card_history` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `hdg_export`, `hdg_history` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `text_export` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `btn_export` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `lpi_export` | `LinearProgressIndicator` | None better (`CircularProgressIndicator` and `LoadingIndicator` show no part done and have no place in the line of the page) |
| `tmr_export` | `Timer` (standard) | None better (the theme has none) |
| `btn_download`, `btn_requests` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `dd_kind` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `dp_start`, `dp_end` | `DatePicker` | None better (`TextBox` has no calendar and no check of the date) |
| `dg_history` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | None better (the theme has no table; `ListItem` cannot line up columns to compare) |
| `text_history_error` | `Text` with icon `mi:error` | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word); corrected: f-008-6 |
| `btn_more` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: `text_history_error`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_export`; width: Settings, 1000px (a tab of `settings.SettingsForm`); `dg_history` wraps on a phone (`wrap_on` mobile); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager none; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### storage.ExitForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `text_where`, `text_keys`, `text_images` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `btn_export` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `lpi_export` | `LinearProgressIndicator` | None better (`CircularProgressIndicator` and `LoadingIndicator` show no part done and have no place in the line of the page) |
| `tmr_export` | `Timer` (standard) | None better (the theme has none) |
| `btn_download` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `btn_help` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |

- **Controls:** It sits on the blank layout, which holds the help videos. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_export`; width: Editor, 900px; empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager none; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-008-1 | `settings.DataTab` | `btn_requests` | A button to “Data requests”, which nothing led to | High | Yes |
| f-008-2 | `settings.DataTab` | `btn_download` | An export that is not ready, or has ended, says so | High | Yes: what the screen shows or does |
| f-008-3 | `storage.ExitForm` | `lpi_export` | Shows that the export is running | High | Yes |
| f-008-4 | `settings.DataTab` | `data.range.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-008-5 | `storage.ExitForm` | `data.expired.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
| f-008-6 | `settings.DataTab` | `text_history_error` | The message that the storage cannot be reached has its place, and is spoken | High | Yes |
| f-008-7 | `settings.DataTab` | `data.fresh.message` | A text that nothing shows is gone; UI Standards section 8 item 10 gives that message | High | No |

### f-009: data requests

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 8 | List, then one request in a dialog |
| 2 Interaction states | 6 | Refused entries without a message (f-009-6) |
| 3 User journey | 2 | The deadline could not be extended (f-009-1); the copy could not be downloaded (f-009-7); closing did not say done or refused (f-009-2) |
| 4 AI slop risk | 10 | Nothing: a list and a detail |
| 5 Design system alignment | 6 | Dialog headlines and Cancel (f-009-3, f-009-4) |
| 6 Responsive and accessibility | 7 | Switch without a name (f-009-5) |
| 7 Unresolved decisions | 7 | Months and reason of an extension (f-009-1); the result (f-009-2) |

Overall: 2 of 10, the lowest of passes 1 to 6.

#### privacy.DataRequestsForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `btn_add`, `btn_save`, `btn_do`, `btn_extend_save` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `dd_status`, `dd_kind`, `dd_via`, `dd_result`, `dd_months` | `DropdownMenu` (outlined) | None better (`RadioGroupPanel`, `ButtonGroup` and `Chip` show every choice at once and take more room) |
| `dg_requests` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | None better (the theme has no table; `ListItem` cannot line up columns to compare) |
| `lnk_request` | `Link` | None better (`Button` in every row is too loud; a clickable `ListItem` may hold no other control, and this row does or is a cell of text) |
| `dlg_request`, `dlg_confirm`, `dlg_extend` | `Dialog` | None better (`BottomSheet` is for a phone, the sidesheet for guided steps, `Snackbar` cannot ask) |
| `txt_email`, `txt_name`, `txt_extend_reason` | `TextBox` (outlined) | None better (`SearchBar` is for finding, `TextArea` for several lines, `Slider` for a rough value) |
| `dp_received` | `DatePicker` | None better (`TextBox` has no calendar and no check of the date) |
| `btn_cancel`, `btn_find`, `btn_export`, `btn_close`, `btn_do_cancel`, `btn_extend_cancel` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `rp_rows` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `btn_download` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on); corrected: f-009-7 |
| `btn_erase`, `btn_extend` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |
| `sw_restrict` | `Switch` | None better (`Checkbox` is for a choice saved with a form or one of several; `ToggleIconButton` has no word) |
| `txt_outcome` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| `text_confirm` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |

- **Controls:** It sits on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; switches with their `label`: `sw_restrict`; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_add`, `btn_save`, `btn_do`, `btn_extend_save`, one at a time; width: List, 1200px; `dg_requests` wraps on a phone (`wrap_on` mobile); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager none; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-009-1 | `privacy.DataRequestsForm` | `dlg_extend` | “Extend deadline” had no place for the months and the reason; now it has | High | Yes |
| f-009-2 | `privacy.DataRequestsForm` | `dd_result` | Closing a request says done or refused | High | Yes |
| f-009-3 | `privacy.DataRequestsForm` | `dlg_request`, `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-009-4 | `privacy.DataRequestsForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-009-5 | `privacy.DataRequestsForm` | `sw_restrict` | The switch has its name for screen readers | High | Yes |
| f-009-6 | `privacy.DataRequestsForm` | `common.field.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-009-7 | `privacy.DataRequestsForm` | `btn_download` | The copy of a person's data has a button to download it; before, the link had no place | High | Yes |
| f-009-8 | `privacy.DataRequestsForm` | `privacy.fresh.message` | A text that nothing shows is gone; UI Standards section 8 item 10 gives that message | High | No |

### f-013: plan and billing

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 9 | The plan, the next invoice, one button |
| 2 Interaction states | 6 | No subscription (f-013-1, f-013-2); billing out of reach (f-013-3) |
| 3 User journey | 7 | A payment button that led nowhere (f-013-1, f-013-2) |
| 4 AI slop risk | 10 | Nothing: one panel, one page |
| 5 Design system alignment | 10 | Nothing: theme components and text styles throughout |
| 6 Responsive and accessibility | 9 | The failure was not told (f-013-3) |
| 7 Unresolved decisions | 9 | What an account without a subscription sees (f-013-1) |

Overall: 6 of 10, the lowest of passes 1 to 6.

#### billing.PlanForm

| Element | Component chosen | Better one found |
|---|---|---|
| `card_plan` | `Card` with `CardContentContainer` | None better (`Divider` does not hold a subject together; `ListItem` is one row; `InteractiveCard` is for a card that is itself a button) |
| `hdg_plan` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `li_plan` | `ListItem` | None better (`Text` has no second line and `Card` is for a subject with actions) |
| `rp_lines` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `btn_portal` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `text_none` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |

- **Controls:** The tab sits in the Settings page, on the admin layout, which holds the help videos, the tooltips switch and the Dashboard button. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_portal`; width: Settings, 1000px (a tab of `settings.SettingsForm`); empty state: its four parts are named; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager none; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### billing.SuspendedForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `text_body` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `btn_payment` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `btn_settings`, `btn_help`, `btn_export` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |

- **Controls:** It sits on the blank layout, which holds the help videos. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_payment`; width: Sign-in width, 400px; empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** a role on the screen may not use its function: the button or panel is hidden from that role. No fault.
- **Access:** Owner all; Manager all; Admin all; Staff all; Customer all; SignedOut all, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-013-1 | `billing.PlanForm` | `btn_portal` | An account without a subscription shows no payment button | Medium | Yes |
| f-013-2 | `billing.SuspendedForm` | `btn_payment` | The payment button hides where there is no subscription | Medium | Yes |
| f-013-3 | `billing.SuspendedForm` | `plan.unavailable.error` | An action that fails has its own message, which this phrase key holds | High | Yes |

### f-003: setup

#### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 8 | Every step with its state; the last screen had no way on (f-003-1) |
| 2 Interaction states | 5 | An unfinished step did not say why (f-003-2); test and fixed step without a message (f-003-3) |
| 3 User journey | 4 | The setup ended with no button to start work (f-003-1); “live” was not said (f-003-4) |
| 4 AI slop risk | 10 | Nothing: a list of steps and one step |
| 5 Design system alignment | 10 | Nothing: theme components and text styles throughout |
| 6 Responsive and accessibility | 7 | Messages not spoken (f-003-2, f-003-4) |
| 7 Unresolved decisions | 9 | Where the setup ends (f-003-1) |

Overall: 4 of 10, the lowest of passes 1 to 6.

#### onboarding.WizardForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `lpi_progress` | `LinearProgressIndicator` | None better (`CircularProgressIndicator` and `LoadingIndicator` show no part done and have no place in the line of the page) |
| `rp_steps`, `rp_finish` | `RepeatingPanel` (standard) of `ListItem` | None better (`DataGrid` needs columns to compare, `Card` takes more room, `Carousel` is for pictures) |
| `li_step` | `ListItem` | None better (`Text` has no second line and `Card` is for a subject with actions) |
| `col_step` | `ColumnPanel` (standard) holding the step's own fields | None better (`Card` would draw a frame around the whole tab) |
| `text_step_error` | `Text` with icon `mi:error` | None better (`Badge` is a dot or a number, `Chip` is a button; the state needs its word) |
| `text_live` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself); corrected: f-003-4 |
| `btn_open_tab`, `btn_test` | `Button` (outlined) | None better (`SplitButton`, `ButtonMenu` and `Toolbar` would hide or move it away from what it acts on) |
| `btn_next`, `btn_home` | `Button` (filled) | None better (`FloatingActionButton` and `FabMenu` hide the words of the action; `SplitButton` needs related actions) |
| `btn_back`, `btn_skip` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |

- **Controls:** It sits on the blank layout, which holds the help videos. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: `text_step_error`, `text_live`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** filled buttons: `btn_next`, `btn_home`, one at a time; width: Onboarding, 600px; empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** more than one filled button: one shows at a time, or the others stand in a dialog. No fault.
- **Access:** Owner all; Manager none; Admin none; Staff none; Customer none; SignedOut none, as the access matrix.

#### public_pages.HoldingForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title`, `hdg_name` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `text_body` | `Text` | None better (`Heading` is for titles, `RichTooltip` hides what must be read, `Snackbar` leaves by itself) |
| `btn_sign_in` | `Button` (text) | None better (`IconButton` loses the words; an outlined button is louder than the action) |

- **Controls:** It sits on the customer layout, which holds the help videos. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; spoken when they appear: the Snackbar and the fields' own errors. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
- **Other checks:** no filled button; width: Public page, 900px; empty state: none, with the reason stated; every text has its phrase key; the nine parts are present.
- **Screen check:** no point raised.
- **Access:** Owner all; Manager all; Admin all; Staff all; Customer all; SignedOut all, as the access matrix.

#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-003-1 | `onboarding.WizardForm` | `btn_home` | The last screen has a button “Start work” | High | Yes |
| f-003-2 | `onboarding.WizardForm` | `text_step_error` | A step that is not complete says what it needs | High | Yes: what the screen shows or does |
| — | `public_pages.HoldingForm` | — | No finding of its own | — | — |
| f-003-3 | `onboarding.WizardForm` | `wizard.fixed.error`, `wizard.test.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
| f-003-4 | `onboarding.WizardForm` | `text_live` | “Your business is live” has its place on the last screen, and is spoken | High | Yes |
