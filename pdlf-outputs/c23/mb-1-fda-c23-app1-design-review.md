---
title: "mb-1-fda-c23-app1-design-review"
updated: "2026-12-31"
doc-id: "mb-f81df9ab"
type: record
aliases: ["mb-f81df9ab"]
---
# Mybizz-FDA App 1: design review

The review of every new screen requirement of the requirement index and of `DESIGN.md`. No screen requirement and no document is changed by it; each fault is a finding, and Step 26 makes the corrections.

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

## Features

| Feature | Forms | Server-served page | State |
|---|---|---|---|
| f-010 | layouts.AdminLayout, layouts.CustomerLayout, layouts.BlankLayout, layouts.ErrorLayout, settings.ThemeTab | — | Finished |
| f-006 | components.TooltipSwitch, components.HelpMenu, components.VideoPlayer | — | Finished |
| f-001 | auth.LoginForm, auth.SetPasswordForm, settings.UsersForm, settings.AccountForm, settings.AuditForm | — | Open |
| f-004 | settings.SettingsForm, settings.BusinessProfileTab | — | Open |
| f-002 | settings.VaultForm | — | Open |
| f-016 | crm.ContactListForm, crm.ContactForm, crm.LeadsForm, crm.ImportForm, crm.MergeForm | — | Open |
| f-031 | services.ServicesForm, bookings.AvailabilityForm, settings.BookingTab, bookings.CalendarForm, bookings.BookingForm, bookings.PublicBookingForm, bookings.ManageBookingForm, bookings.RecurringForm | — | Open |
| f-026 | policies.PolicyListForm, policies.PolicyEditorForm, public_pages.PolicyForm, settings.LegalPagesTab, settings.LegalAckTab | — | Open |
| f-018 | settings.EmailTab | — | Open |
| f-022 | settings.AiTab, components.AssistButton | — | Open |
| f-043 | knowledge.KnowledgeForm | — | Open |
| f-048 | inbox.InboxForm, inbox.ThreadForm | — | Open |
| f-049 | queue.ActionQueueForm, settings.ApprovalTab | — | Open |
| f-020 | settings.ChannelsTab | Enquiry form page `/_/embed/form` | Open |
| f-044 | settings.WebchatTab | Chat page `/_/embed/chat` | Open |
| f-045 | settings.VoiceTab | — | Open |
| f-046 | settings.WhatsAppTab | — | Open |
| f-047 | settings.SmsTab | — | Open |
| f-005 | dashboard.DashboardForm, analytics.AnalyticsForm | — | Open |
| f-007 | help.HelpForm | — | Open |
| f-008 | settings.DataTab, storage.ExitForm | — | Open |
| f-009 | privacy.DataRequestsForm | — | Open |
| f-013 | billing.PlanForm, billing.SuspendedForm | — | Open |
| f-003 | onboarding.WizardForm, public_pages.HoldingForm | — | Open |

## Findings on DESIGN.md

`DESIGN.md` was held against UI Standards, the f-010 scope and the theme's usage guide. Its palette choices (starting palette, starting mode, who chooses, no user mode), its typeface and its tone agree with f-010 scope rules 1 to 5, f-010 specification section 7 and usage guide sections 2 and 3. Three gaps were found.

| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
| D-1 | Choices, "Menu style" | `standard` menu style | No screen requirement, ticket or specification step applies it. The theme's default is `baseline`, so the built menus would not be as `DESIGN.md` states | usage-guide section 3 | The page load of all four layouts calls `m3x_theming.set_menu_style("standard")`, in the start-up order of f-010-17 | Medium | No |
| D-2 | "Status colours" | Success and pending status | It asks for the status word beside the colour, and no icon. UI Standards asks for an icon and a text | spec-ui-standards section 13 item 6 | "The status word and an icon are always written beside the colour" | High | No |
| D-3 | "Choices" | Motion | The theme's application-wide motion scheme is not recorded. The default is `expressive` (lively); the recorded tone is clear and calm | usage-guide section 4 | Record under Choices "Motion scheme: `standard`"; the page load of all four layouts calls `m3x_motion.set_scheme("standard")`, in the start-up order of f-010-17 | Low | No |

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
| `layout_shell` | `NavigationDrawerLayout` | `NavigationRailLayout` (f-010-1) |
| `text_business_name` | `Text` | None better (`Heading` would compete with the page title) |
| `img_logo` | `Image` | None better (`Avatar` crops a picture to a circle and is for people) |
| `nav_queue`, `nav_dashboard`, `nav_inbox`, `nav_contacts`, `nav_leads`, `nav_calendar`, `nav_services`, `nav_knowledge`, `nav_policies`, `nav_analytics`, `nav_settings`, `nav_help` | `NavigationLink` | None better (`NavigationBar` holds three to five places; their icons: f-010-36) |
| `tooltip_switch` | `components.TooltipSwitch` | None better (reviewed under f-006) |
| `help_menu` | `components.HelpMenu` | None better (reviewed under f-006) |
| `ibtn_dashboard` | `IconButton` | None better (a `Button` with words takes the room of the app bar) |
| `avm_account` | `AvatarMenu` | None better |
| `mnu_account`, `mnu_signout`, `mnu_setup` | `MenuItem` | None better |

- **Controls:** all three are placed; the tooltips switch and help videos sit in the app bar with the dashboard button and the account menu. The theme hides that bar on wide windows, so there none of them shows (f-010-35). Every link, button and menu row has a tooltip key.
- **Accessibility:** keyboard: links, and where the app bar shows (f-010-35) its buttons and menus, are reachable; the narrow-screen menu button is not (f-010-9). The rail's own button carries an English name (f-010-30). Focus: the theme shows it. Names of icon-only buttons: missing (f-010-10). Target size: f-010-9, f-010-11. State by colour alone: the open page has a filled indicator and the count is a number: passed. Motion: the theme follows the reduced-motion setting. Contrast: theme roles only. Error texts: none on this form. Text alternative of the logo: missing (f-010-33).
- **Other checks:** no filled button; text styles are theme roles; the layout sets no width, its pages do; empty state: not applicable, the layout lists no record; phrase keys: every visible text has one; longer languages: the drawer holds them, a rail cuts long labels until the theme wraps them (f-010-1); the nine parts are present, with the gaps of f-010-4, f-010-5 and f-010-7. Applying the saved palette at page load: f-010-17.
- **Screen check:** `avm_account` has no action of its own because a click opens the theme's menu, whose three rows have their actions. `get_my_account` is "own" while the layout is open to all team roles: the layout shows only the caller's own name and photo. No fault in either.
- **Access:** team roles all, Customer and SignedOut none, as the access matrix.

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

- **Controls:** help videos placed; on wide windows the theme hides the app bar, and they do not show (f-010-35). No tooltips switch and no dashboard button, as UI Standards 12 sets for an application without customer sign-in.
- **Accessibility:** keyboard: the footer links are reachable. Focus: the theme's. Icon-only buttons: the help control (f-010-10). Target size: f-010-13. State by colour alone: none. Motion and contrast: the theme's. Error texts: none. Text alternative of the logo: missing (f-010-33).
- **Other checks:** no button; text styles are theme roles; no width of its own; `FlowPanel` wraps by itself; empty state: with no published policy the footer shows no link, which is the normal state of a footer, not an empty list; phrase keys present; nine parts held, gaps f-010-15, f-010-31 and f-010-34. Longer languages: the footer row wraps. Applying the palette and mode: f-010-17.
- **Screen check:** no point raised.
- **Access:** all roles, as the access matrix.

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

- **Controls:** help videos placed; on wide windows the theme hides the app bar, and they do not show (f-010-35).
- **Accessibility:** keyboard: the button is reachable. Names: the help control (f-010-10). Target size: f-010-11. Error state without icon: f-010-20. Error text: f-010-18. Contrast and motion: the theme's.
- **Other checks:** one filled button; `headline-large` and `body-medium`; width stated in the form table but carried by no element (f-010-21); empty state: shows no data; phrase keys present; no page load action (f-010-17). One column, no `wrap_on` needed; longer texts wrap.
- **Screen check:** no point raised.
- **Access:** all roles, as the access matrix.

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
- **Other checks:** one filled button; `title-medium`, `body-small`, `headline-small`; the settings width comes from the Settings page; card width and grid not stated (f-010-26); empty state: eight fixed palettes, one selected; phrase keys present, longer languages wrap inside a card; nine parts held, gap f-010-34.
- **Screen check:** the three samples have no tooltip: a fault, f-010-23.
- **Access:** Owner and Manager, as f-010 scope rule 3, `set_palette` and the access matrix.
- **f-010 scope:** eight palettes: met; who chooses: met; applies on every layout: not on the error page (f-010-17); preview before save: met; cancel: met; what each card shows: not met (f-010-22, f-010-24, f-010-25); selector content names the business each palette suits: partly met (f-010-32); starting mode `system` and no mode setting: met on the admin, blank and theme screens, not stated on the customer and error layouts (f-010-17); status colour always with a word: met (`UsersForm`; see D-2); no styling of the application's own: met.

### Findings

| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
| f-010-1 | AdminLayout, Form and Elements | `layout_shell` | The team menu is a drawer on wide and narrow screens. Two sides: the screen's reason is that a drawer holds more than the 3 to 7 places of a rail; the architecture reference asks for a rail on wide screens and a drawer on narrow ones, and the specification table names a rail for the admin interface. UI Standards allows either layout. The theme's expressive rail answers the screen's reason: it expands to full labels on wide windows and leaves more room for content on medium ones | architecture reference section 9; spec-anvil-spec-table 1.4; NavigationRail.md sections 1 and 4; spec-ui-standards section 7 item 5 | `NavigationRailLayout` with `rail_style` `expressive`, `rail_adaptive` True and `navigation_rail_collapse_to` `modal_navigation_drawer` and `show_sidesheet` False, so that no empty side sheet stands beside the pages; the app bar controls in slot `slot_2`, the business name in `slot_4`, in the app bar that f-010-35 shows at every width. An expanded rail cuts a long label, and labels wrap or grow and are never cut (spec-translation section 5; f-006 scope rule 13). Change `m3-custom-theme`: a `NavigationLink` in the rail, collapsed or expanded, and in its drawer wraps its label onto further lines, so that every label of the five languages shows in full | High | No |
| f-010-2 | AdminLayout, note on links; Elements | The navigation links | Two sides: the architecture reference lists Action queue, Inbox, Contacts, Bookings, Follow-ups, Knowledge, Dashboard, Settings; the screen has twelve links, puts Dashboard second, says Calendar for Bookings, adds Leads, Services, Policies, Analytics and Help, and has no Follow-ups link. Every added link leads to a form of the requirement index. No ticket builds a follow-ups page: ticket 28 builds only its settings, and a follow-up that waits for approval shows in the action queue (UF-15) | architecture reference section 9; requirement-index; user-flows UF-15 | Keep the screen's links and correct architecture reference section 9 to them, with no Follow-ups link. State under Elements the roles of each link, as the access matrix's forms give them: Action queue, Dashboard, Inbox, Leads, Calendar, Knowledge and Help for every team role; Contacts for Owner, Manager and Admin; Services, Policies, Analytics and Settings for Owner and Manager | Medium | No |
| f-010-3 | AdminLayout, Actions | `nav_dashboard` | Only the icon button remembers the page it was opened from. A dashboard opened by the menu link has nowhere for its Return button to go | spec-ui-standards section 12 item 5 | The link and the button open the dashboard the same way, both remembering the page | High | Yes: Return works after the menu link |
| f-010-4 | AdminLayout, Elements, Data and Actions | `nav_queue` badge | The count of waiting items has no data row and no server function; the page load calls none that returns it | spec-ui-standards section 14.1 items 3 and 4; NavigationLink `badge` (default False) | Under Data, `nav_queue` badge: table `action_queue`, the count of the open rows within the user's role. The page load also calls `list_items` with no filter, as `ActionQueueForm` does on its page load, which gives the open items within the role. While there are items, `nav_queue` has `badge` True and `badge_count` their number; with none, `badge` False | High | No |
| f-010-5 | AdminLayout, Elements and Actions | `mnu_setup` | "Only while setup is in progress" has no source: setup is in progress while `business_profile.onboarding_status` is `in_progress`, and no function of the page load returns that column. An open step does not say it: a skippable step can stay open when setup is completed | spec-ui-standards section 14.1 items 3 and 4; f-003 specification 1.2 items 2 and 6 | Data: `mnu_setup`, table `business_profile`, column `onboarding_status`. For an Owner the page load also calls `get_wizard`, which also returns `onboarding_status`; the row is hidden until it arrives and shows only while it is `in_progress`. `get_wizard` is wired with the f-003 ticket that builds it; until then the row stays hidden. Corrected with it: the `get_wizard` entry of the f-003 specification section 2 and its access matrix entry | High | No |
| f-010-6 | AdminLayout, Actions | The navigation links | Nothing says what the menu shows until the role is known, so a link the role may not use can appear and then vanish | Loading state (plan-design-review pass 2) | The links are hidden until the role has arrived | Medium | Yes: links appear after the role is known |
| f-010-7 | AdminLayout, Elements | `img_logo` | No place is stated for the logo | spec-ui-standards section 14.1 item 2 | State slot `slot_4`, before the business name, with `height` 40; the app bar that holds the slot shows at every width (f-010-35) | High | No |
| f-010-8 | AdminLayout, Elements | The navigation links | Twelve places in one unbroken list: daily work, set-up pages and Help look alike | Design hierarchy (plan-design-review pass 1) | Keep the order and add the `Divider` `div_setup` after `nav_calendar` and the `Divider` `div_other` after `nav_policies`: daily work, then set-up of services and texts, then analytics, settings and help | Low | No |
| f-010-9 | All four layouts, Elements | The theme's menu button and narrow-screen drawer | The button that opens the menu on a narrow screen is a `div` with an icon: it takes no keyboard focus, has no name and is smaller than 44 px; the open drawer does not hold focus and Escape does not close it. Seen in the theme's source | spec-ui-standards section 13 items 2, 3, 4 and 8 | Change `m3-custom-theme`: a real button with a name and a 48 px target; the modal drawer holds focus and closes on Escape | High | No |
| f-010-10 | AdminLayout, Elements; applies to every icon-only control of the application | `ibtn_dashboard`, `avm_account`, `ibm_help`, `ibm_row` | No name that says what the button does. The theme's tooltip is a separate box that is not linked to its button, so it gives no name, on or off. The key `nav.dashboard.button` is used by no element. Seen in the theme's source | spec-ui-standards section 13 item 4 | Change `m3-custom-theme`: icon buttons and icon menus take a `label` property, their name for screen readers, which stays when tooltips are off. The screens then set it: `ibtn_dashboard` `nav.dashboard.button`, `avm_account` the new key `nav.account.menu` "Account", `ibm_help` `help.menu.button`, `ibm_row` `users.row.menu` | High | No |
| f-010-11 | Every form with a standard `Button` or `IconButton` | Buttons | The theme draws them 40 px high, with no larger touch area. Seen in the theme's source | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a 48 px touch area on standard buttons and icon buttons | High | No |
| f-010-12 | CustomerLayout, BlankLayout, ErrorLayout, Form | `layout_shell` with an empty `navigation` slot | The theme keeps a 360 px drawer column from 980 px width even when it holds nothing, and shows a menu button that opens an empty drawer below that. Sign-in and public pages sit off centre. Seen in the theme's source | spec-ui-standards section 7 item 8 (centred card) | Change `m3-custom-theme`: a layout with an empty navigation slot shows no drawer and no menu button | High | No |
| f-010-13 | CustomerLayout, Elements | `lnk_policy` | A footer text link is about 20 px high and no spacing is stated | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a role `footer-links` on a `FlowPanel` gives each `Link` in it a 44 px touch area and 8 px between links; `flow_footer` then takes the role, and no form holds a spacing value | High | No |
| f-010-14 | CustomerLayout, Elements | `text_contact` | A visitor on a phone cannot tap the telephone number or the email address | Journey (plan-design-review pass 3) | Add `lnk_phone` (`tel:`, tooltip "Call this number.", key `public.footer.phone.link.tooltip`) and `lnk_email` (`mailto:`, tooltip "Write an email.", key `public.footer.email.link.tooltip`), both in `flow_footer`, whose `footer-links` role (f-010-13) spaces them; `text_contact` keeps the address | Low | Yes: they open the phone or mail application |
| f-010-15 | CustomerLayout, Elements | `help_menu`, `flow_footer`, `img_business_logo` | No slot is stated; the other layouts put the help control in `app_bar_links` | spec-ui-standards section 14.1 item 2 | State slot `app_bar_links` for `help_menu`, slot `app_bar_title` for `img_business_logo`, before `text_business_name`, and `flow_footer` below the layout's content area; the app bar that holds the two slots shows at every width (f-010-35) | High | No |
| f-010-16 | BlankLayout, Form and User Flows | Purpose and the UF-10 row | Two sides: the screen says this layout frames the web form and the chat placed on the client's site; UI Standards says a server-served page sits on no layout, and the requirement index lists both as server-served pages | spec-ui-standards section 12 item 2; requirement-index | Take the web form and chat out of the purpose and remove the UF-10 row | High | No |
| f-010-17 | All four layouts, Actions | Page load | No layout states the order that shows the saved palette with no flash: `apply_saved` first. ErrorLayout has no page load, so the saved palette and the device's mode are not applied when the error page is the first page; CustomerLayout's page load names the palette and not the mode. No layout sets the page's `lang` attribute, so a screen reader can read the page as the wrong language | f-010 scope rules 4 and 5; f-010 specification 1.2; spec-ui-standards section 13 item 1 (WCAG 2.2, 3.1.1); f-006 specification 1.1 | The page load of each of the four layouts runs these start-up calls in this order: 1 `m3x_theming.apply_saved()`; 2 `m3x_theming.set_menu_style("standard")` (D-1); 3 `m3x_motion.set_scheme("standard")` (D-3); 4 `m3x_theming.set_palette` with the value of `get_palette`; 5 `m3x_theming.set_mode("system")`; 6 the page's `lang` attribute is set, by the cases of f-006 specification 1.1: on CustomerLayout, the public pages, the business language; on AdminLayout, BlankLayout and ErrorLayout, for a signed-in user (`get_my_account` answers), the `language` it returns; signed out on BlankLayout, which frames the sign-in and set-password screens, the browser's language (`anvil.js.window.navigator.language`, its first two letters) when `get_offered_languages` lists it, otherwise the business language; signed out on ErrorLayout, the business language; a language no longer offered falls back to the business language, then to `en`. The business language is `app_language`, which `get_public_header` also returns. So the page load of each of the four layouts also calls `get_offered_languages`, and those of BlankLayout and ErrorLayout also call `get_public_header` and, only when a user is signed in, `get_my_account`. Corrected with it: the `get_public_header` entry of the f-004 specification section 2 and its access matrix entry. ErrorLayout gets a page load | High | Yes: the business's colours show |
| f-010-18 | ErrorLayout, Elements and Text | `text_body` | One text for three causes. After a failed load it says the page moved or is not allowed, and there is no way to try again | Interaction states (plan-design-review pass 2) | After a failed load, for a signed-in and a signed-out person alike, `text_body` shows `error.page.load.body` "The page did not load. Try again." and `btn_retry` (`Button`, outlined), `common.retry.button` "Try again", tooltip "Load the page again.", loads the page again; the buttons of f-010-19 stay beside it | Medium | Yes: a retry |
| f-010-19 | ErrorLayout, Actions and Text | `btn_home`, `error.page.body` | A visitor on a public page is sent to the team's sign-in page and told about "your account" | architecture reference section 9 (customers never see the team application) | A signed-out person may be a visitor or a team member whose session has ended, and the page cannot tell them apart. When no user is signed in, `btn_home` opens the public booking page (`/book`, architecture reference section 9), and `btn_sign_in` (`Button`, outlined), `error.page.signin.button` "Team sign in", tooltip "Sign in as a member of the team.", opens the sign-in page. When the page was not found or not allowed, `text_body` shows a signed-out person `error.page.visitor.body` "It may have moved. Go to the start page." and a signed-in user `error.page.body`; after a failed load it shows the text of f-010-18 | Medium | Yes: where a visitor lands |
| f-010-20 | ErrorLayout, Elements | `hdg_heading` | The error state has no icon | spec-ui-standards section 13 item 6 | Give the heading the icon `mi:error` | High | No |
| f-010-21 | ErrorLayout, Elements | The content column | 900 px is stated, but no element carries the width role | spec-ui-standards section 7 item 8 | Add the outer `ColumnPanel` with role `width-public`, named `col_content` | High | No |
| f-010-22 | ThemeTab, Elements | `icard_palette` | The theme's `InteractiveCard` takes no keyboard focus and has no selected state, so the palette cannot be chosen by keyboard and nothing marks the one in use. Seen in the theme's source | spec-ui-standards section 13 items 2 and 6; section 3 item 1 | A `Card` `card_palette` for each palette with a `RadioButton` `rb_palette` carrying its name (its `value` the palette's code) and the card's tooltip, all inside one `RadioGroupPanel` `rg_palettes` around `rp_palettes`; the handler `rg_palettes_change` calls no server function and previews the chosen palette with `m3x_theming.set_palette`. `rg_palettes` shows the saved palette as selected at page load and after Cancel. `icard_palette`, `hdg_palette_name` and `icard_palette_click` go | High | No |
| f-010-23 | ThemeTab, Elements | `btn_sample_filled`, `btn_sample_outlined`, `lnk_sample` | Samples are live controls with no tooltip and no action, inside a card that is itself clickable: three extra Tab stops on each of eight cards | spec-ui-standards section 12 item 3; section 13 item 2 | Change `m3-custom-theme`: `Button` and `Link` take a `sample` property that draws them as enabled, out of the Tab order, with no click and no tooltip; the three samples then set it | High | No |
| f-010-24 | ThemeTab, Elements | The palette cards | No swatch, and the theme applies a palette to the whole page only, so all eight cards show the colours of the palette in use. Seen in the theme's source | f-010 scope rule 8 | Change `m3-custom-theme`: `Card` takes a `palette` property that colours that card only, and a role `palette-swatch` shows the palette's main colours. Each `card_palette` (f-010-22) then sets `palette` and holds the `ColumnPanel` `col_swatch` with role `palette-swatch` | Medium | Yes: each card shows its own colours |
| f-010-25 | ThemeTab, Elements | `btn_sample_filled` | Two sides: the scope asks for a filled and an outlined sample button; the screen shows a tonal one because a screen may have one filled button. A tonal button does not show the palette's main button colour | f-010 scope rule 8; spec-ui-standards section 8 item 1 | Draw `btn_sample_filled` filled, as a sample (f-010-23); it is no button of the screen, so "Save" stays the one filled button | Medium | No |
| f-010-26 | ThemeTab, Elements | `card_palette` (f-010-22), `rp_palettes` | No card width; how eight cards lie on wide and narrow screens is not said | spec-ui-standards section 7 item 8 | Role `width-grid-card` on each `card_palette`. Change `m3-custom-theme`: a role `items-wrap` lays a `RepeatingPanel`'s items side by side and wraps them; `rp_palettes` then takes it | High | No |
| f-010-27 | ThemeTab, Actions | The preview | Nothing says what happens to an unsaved preview when the user leaves the tab; it stays on screen and looks saved | f-010 specification 1.3 | Leaving the tab without Save restores the saved palette | Medium | Yes: an unsaved preview ends |
| f-010-28 | ThemeTab, Actions and Text | `btn_save` | Only success is stated. A refused save (`demo_read_only`, `not_allowed`) has no message | Interaction states (plan-design-review pass 2); f-010 specification section 2 | A `Snackbar` for each error of `set_palette`: `demo_read_only` `common.demo_read_only.error` "The demo cannot be changed. Make changes in your own account."; `not_allowed` `common.action.refused.error` "You cannot do this. Reload the page and try again."; `unknown_palette` `settings.palette.unknown.error` "These colours are not available. Choose another." | Medium | Yes: a message |
| f-010-29 | ThemeTab, Elements | `btn_cancel` | Two sides: the specification table lists Cancel as a secondary, outlined button; the screen draws it as a text button, which UI Standards keeps for low-emphasis actions | spec-anvil-spec-table 2.3; spec-ui-standards section 8 item 1 | Outlined | High | No |
| f-010-30 | AdminLayout, Elements (with f-010-1) | The expressive rail's menu button | The theme names it "Expand navigation" and "Collapse navigation" in English for screen readers, in every language. Seen in the theme's source | spec-translation sections 2 and 5 | Change `m3-custom-theme`: `NavigationRailLayout` takes the properties `expand_label` and `collapse_label`; the layout then sets `nav.rail.expand.button` "Expand navigation" and `nav.rail.collapse.button` "Collapse navigation" | High | No |
| f-010-31 | CustomerLayout, Data | `lnk_policy`, `text_contact` | "Title and address" and "address columns" name no columns, and `get_published_policies` returns no slug for the link's route `/legal/{slug}` | spec-ui-standards section 14.1 item 3 | Name `policies.name` and `policies.slug`, and `business_profile.address_line_1`, `address_line_2`, `city`, `country`, `postal_code`; `get_published_policies` also returns `slug`, and the f-026 specification entry and the access matrix entry of that function are corrected with it | High | No |
| f-010-32 | ThemeTab, Text | `palette.fit.*` | Several texts leave out kinds of business that the feature says a palette suits, so a client of those kinds is not guided | f-010 specification 1.1; f-010 scope rule 8 | `palette.fit.warm_coral` "Salons, spas, lifestyle, beauty"; `.calm_teal` "Fitness, wellness, physiotherapy, health services"; `.sophisticated_purple` "Executive coaching, premium consulting, high-end services"; `.sky_blue` "IT support, online tutors, digital and remote services"; `.forest_green` "Gardeners, trades, outdoor and sustainability services, financial advisers"; `.desert_rose` "Aestheticians, make-up artists, photographers, event planners"; `.default` stays | Medium | No |
| f-010-33 | AdminLayout and CustomerLayout, Elements | `img_logo`, `img_business_logo` | Neither logo has a text alternative stated | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.1.1) | Set `alt_text` to empty on `img_logo` and on `img_business_logo`: the business name stands beside each as text (f-010-7, f-010-15) and says the same | High | No |
| f-010-34 | CustomerLayout and ThemeTab, Elements | The containers of `lnk_policy` and `rp_palettes` | Each container stands only inside another element's row, with no row and no name | spec-ui-standards section 14.1 item 2; spec-nomenclature section 1.6 | List on CustomerLayout the `RepeatingPanel` `rp_policies`, in `flow_footer`, whose item template holds `lnk_policy`; list on ThemeTab the `FlowPanel` `flow_palettes`, which holds `rg_palettes` (f-010-22) around `rp_palettes` | High | No |
| f-010-35 | All four layouts, Elements | The top app bar (slots `app_bar_title`, `app_bar_links`, `slot_4`, `slot_2`) | The theme hides the top app bar and shows it only on narrow windows: at 980 px and narrower under `NavigationDrawerLayout`, at 600 px and narrower under `NavigationRailLayout` with the modal drawer. So on a desktop no layout shows the help videos, and the admin layout shows no tooltips switch, Dashboard button, account menu with Sign out, business name or logo. Seen in the theme's source | spec-ui-standards section 12 items 1 and 2; f-006 scope rules 6 and 12 | Change `m3-custom-theme`: both layouts show the top app bar, with its title and links slots, at every window width. On wide windows it stands above the content, beside the drawer or rail, and the content begins below it; its menu button shows only where the drawer or rail is collapsed, and never with an empty navigation slot (f-010-12). The places are then: AdminLayout, `img_logo` and `text_business_name` in `slot_4`, and `tooltip_switch`, `help_menu`, `ibtn_dashboard` and `avm_account` in `slot_2`; CustomerLayout, `img_business_logo` and `text_business_name` in `app_bar_title`, `help_menu` in `app_bar_links`; BlankLayout and ErrorLayout, `help_menu` in `app_bar_links` | High | Yes: the controls, name and logo show on wide windows |
| f-010-36 | AdminLayout, Elements | The twelve navigation links | No link has an icon, so each shows the theme's default star, above all in the rail, where the icon marks the destination | NavigationRail.md section 1; base-inventory, NavigationLink (`icon`, default `mi:star`) | Set `icon`: `nav_queue` `mi:checklist`, `nav_dashboard` `mi:dashboard`, `nav_inbox` `mi:inbox`, `nav_contacts` `mi:contacts`, `nav_leads` `mi:person_search`, `nav_calendar` `mi:calendar_month`, `nav_services` `mi:design_services`, `nav_knowledge` `mi:menu_book`, `nav_policies` `mi:policy`, `nav_analytics` `mi:analytics`, `nav_settings` `mi:settings`, `nav_help` `mi:help` | Medium | No |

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
| `text_tooltips` (the switch's word, part of the screen's `sw_tooltips` row: f-006-12) | `Text` | None better |
| `flow_tooltips` (the container of both, not listed by the screen: f-006-12) | `FlowPanel` | None better (the theme has no container component) |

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

- **Controls:** this is the help control, placed on every layout; on wide windows it shows only once f-010-35 is corrected. Tooltip keys on the button, each video and "Show all"; the disabled row takes no action.
- **Accessibility:** keyboard, followed as UF-24: the button opens the menu with Enter, the arrow keys move, Enter plays, Escape closes: on a narrow window the flow completes; on a wide window the help menu and the tooltips switch are not shown, and it completes only once f-010-35 is corrected (the Help button of UF-24 is f-007's, still open). A screen reader cannot follow the rows (f-006-5). Name of the icon button: f-010-10. Target size: rows are 44 px in the `standard` menu style; the button, f-010-11. State by colour alone: f-006-1. Longer languages: f-006-4. Motion and contrast: the theme's.
- **Other checks:** no filled button; theme text styles; no width of its own; empty state: a fixed catalogue, with a row for a page without video; phrase keys present; nine parts present. No `wrap_on` applies to a menu.
- **Screen check:** no point raised.
- **Access:** all roles, as the access matrix.

### components.VideoPlayer

| Element | Component chosen | Better one found |
|---|---|---|
| `dlg_video` | `Dialog` | None better (`BottomSheet` suits choices, not a video) |
| `player_host` | Custom component with a hidden widget around `video` | None better: the theme has no video player, and the register lists it (`Carousel` shows pictures) |
| `btn_close` | `Button` (text) | None better |

- **Controls:** opened from the help menu; tooltip key on Close. The video's own controls are not stated (f-006-16).
- **Accessibility:** the theme dialog holds focus and closes with Escape. Captions: f-006-15. Player controls by keyboard: f-006-16. Dialog name: f-006-17. Target size: f-010-11. Error text: f-006-19.
- **Other checks:** no filled button; width: f-006-18; empty state: opened only for a listed video; phrase keys present; nine parts present. Theme text styles; one column, no `wrap_on` needed; longer texts wrap in the dialog. The reason text of `player_host`: f-006-20. Video files set no cookies (f-006 specification 1.4).
- **Screen check:** no point raised.
- **Access:** all roles, as the access matrix.

### Findings

| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
| f-006-1 | HelpMenu, Elements | `mnu_all` | "Selected" is shown by colour and corner shape only, with no icon | spec-ui-standards section 13 item 6 | `trailing_icon` `mi:check` while selected | High | No |
| f-006-2 | HelpMenu, Actions | `mnu_all` | A click on a row of a theme menu closes the menu, so the changed list is not seen | f-006 scope rule 8 | Change `m3-custom-theme`: `MenuItem` takes a `keep_open` property; `mnu_all` then sets it True, so the changed list shows | Medium | Yes: the list shows at once |
| f-006-3 | HelpMenu, Actions | `mnu_video` rows under "Show all" | Every video of the application in one unbroken list | Design hierarchy (plan-design-review pass 1) | Under "Show all", group the rows by page: a `Divider` and a disabled `MenuItem` with the page's name (the page's own title or menu-link phrase key, held in the help catalogue) head each group; the `Divider` is `div_page` and the disabled `MenuItem` is `mnu_page`, one pair for each page | Medium | No |
| f-006-4 | HelpMenu, Elements | `mnu_video` | A theme menu is at most 280 px wide and cuts a long row with an ellipsis, so long process names, German most of all, are not readable. Seen in the theme's source | spec-translation section 5; f-006 scope rule 13 | Change `m3-custom-theme` so that a menu row wraps; the screen states that rows wrap | High | No |
| f-006-5 | HelpMenu, Elements; applies to every theme menu and drop-down of the application | The menu rows | The rows have no menu role and take no focus; the arrow keys move a colour only, so a screen reader announces nothing. Seen in the theme's source | spec-ui-standards section 13 items 1 and 2 | Change `m3-custom-theme`: menu and menu-item roles, and focus on the highlighted row | High | No |
| f-006-6 | Each form that lists a help video (requirement index); VideoPlayer, note | The "Watch" offer | No element of any screen says how a tooltip offers "Watch". The theme's plain tooltip is text only and goes when the pointer leaves, so it cannot hold it; a touch screen has no pointer to rest | f-006 scope rule 14; specification 1.3 item 3; spec-ui-standards section 3 item 1 | One rule: on a form that lists a help video, every element of that form that has a tooltip takes the theme's `m3.RichTooltip` in place of the plain tooltip, its text the element's tooltip key, `action_text` `tooltip.watch.action` and `on_action` opening `components.VideoPlayer` with the video that the requirement index lists for the form. Where the index lists two videos for a form, the second plays on the elements that carry out what its key names (for example `calendar_connect`: connecting and disconnecting a calendar) and the first on every other element. The four layouts, HelpMenu and VideoPlayer list no video; TooltipSwitch lists `tooltips_switch`, so the rule applies to `sw_tooltips`. Change `m3-custom-theme`: from the component, Tab reaches the action, Escape closes the tooltip, and a long press shows it on a touch screen | High | Yes: a Watch action on tooltips |
| f-006-7 | TooltipSwitch, Actions | `sw_tooltips` | Nothing says how the switch reaches tooltips attached in code (`m3.RichTooltip`, used on date fields and others) | spec-ui-standards section 12 items 1 and 3 | State that one shared function sets plain and rich tooltips by the switch | High | No |
| f-006-8 | Every form with a tooltip | The theme's tooltip | It cannot be dismissed with Escape and vanishes when the pointer moves onto it. Seen in the theme's source | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.4.13) | Change `m3-custom-theme`: Escape hides the tooltip and it stays while the pointer is on it | High | No |
| f-006-9 | TooltipSwitch, Form | Tooltips for a visitor | Nothing says whether a signed-out person, who has no saved choice, sees tooltips | spec-ui-standards section 12 items 1 and 3 | State that a visitor sees tooltips | Low | Yes: what a visitor sees |
| f-006-10 | TooltipSwitch, Elements | `sw_tooltips` | The switch has no name: the word beside it is a separate component, not linked to it | spec-ui-standards section 13 items 1 and 4 | Change `m3-custom-theme`: `Switch` takes a `label` property, its name for screen readers; the screen then sets it to `tooltip.switch.label` | High | No |
| f-006-11 | TooltipSwitch, Elements | `sw_tooltips` | The theme's switch is 32 px high. Seen in the theme's source | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a 48 px touch area | High | No |
| f-006-12 | TooltipSwitch, Elements | `sw_tooltips` | One row stands for two components; the word and the container that holds both are not listed | spec-ui-standards section 14.1 item 2 | List three elements: the container `flow_tooltips` (`FlowPanel`), the switch `sw_tooltips` (`Switch`) and the word `text_tooltips` (`Text`) | High | No |
| f-006-13 | TooltipSwitch, Form | The app bar of the admin layout | On a phone the app bar holds the menu button, logo, business name, the word and switch, two icon buttons and the avatar; nothing says how they fit | spec-translation section 5 | Change `m3-custom-theme`: a role `app-bar-label` hides a `Text` on a compact window; `text_tooltips` then takes it, and the switch keeps its name (f-006-10). The form sets no breakpoint of its own | Medium | No |
| f-006-14 | TooltipSwitch, Actions | `sw_tooltips_change` | Only success is stated | Interaction states (plan-design-review pass 2) | On a failed save the switch returns to its old position and a `Snackbar` shows `tooltip.switch.failed.error` "Not saved. Try again." | Medium | Yes: a message |
| f-006-15 | VideoPlayer, Actions | `player_host` | A subtitle track is given only with the English fallback; a video in the user's own language has no captions | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.2.2); f-006 scope rule 9 | Every help video has a caption track in its own language. `player_host` adds the `track` from `https://media.mybizz.live/help/subtitles/{language}/{video_key}.vtt`, where `{language}` is always the user's language (the language of the screen that opens the video, f-006 specification 1.1). Where the video of that language plays, the user can turn the track on; where the English file plays instead, the track of the user's language shows from the start (f-006 scope rule 9). Corrected with it: f-006 specification 1.4 item 3 | High | Yes: captions |
| f-006-16 | VideoPlayer, Elements and Actions | `player_host` | Nothing says that the video has its controls (play, pause, volume, captions), whether it starts by itself, or that it stops when the dialog closes | spec-ui-standards section 13 item 2 | State that the `video` element shows the browser's controls (`controls`), starts when the dialog opens and stops when it closes | High | Yes: playing can be controlled |
| f-006-17 | VideoPlayer, Elements | `dlg_video` | No headline, so the dialog has no name and the user is not told which video plays | spec-ui-standards section 13 item 1 | The process name as the dialog's headline | High | No |
| f-006-18 | VideoPlayer, Form | `dlg_video` | 640 px is stated, no element carries the width role, and the theme's dialog is at most 560 px | spec-ui-standards section 7 item 8 | An outer `ColumnPanel` with role `width-modal-detail`, named `col_video`. Change `m3-custom-theme`: a `Dialog` that holds a `width-modal-detail` panel grows to 640 px | High | No |
| f-006-19 | VideoPlayer, Actions | `form_show` | Nothing is shown when neither file loads | Interaction states (plan-design-review pass 2) | The dialog shows `text_video_error` (`Text`) with icon `mi:error`, `video.player.failed.error` "The video cannot be played now. Try again.", and the VideoPlayer row of the custom component register (`docs-local/design/app1/custom-component-register.md`) names the theme's `Text` too | Medium | Yes: a message |
| f-006-20 | VideoPlayer, Elements | `player_host` | The reason text is broken: a sentence ends and the next begins without a capital | docstd-screens-model, Elements | "… a plain HTML5 player; it is listed in the custom component register" | Low | No |
