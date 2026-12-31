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
- **Where the skill differs from a document, the document is followed.** The skill would edit the plan, ask about each gap, make pictures and diagrams and write `TODOS.md`; under the step's fixed answers each gap is a finding and nothing is edited. The skill's own task list, copied beside this review, holds the findings one for one. The skill counts Roboto as a typeface to avoid; f-010 scope rule 1 and `DESIGN.md` require it. The skill leaves pass 7 unrated; it is rated here, as the step asks, and the overall figure is the lowest of passes 1 to 6.
- **Not applicable: Anvil application.** Distribution, worktrees, test-framework detection and pull-request assumptions.

## Features

| Feature | Forms | Server-served page | State |
|---|---|---|---|
| f-010 | layouts.AdminLayout, layouts.CustomerLayout, layouts.BlankLayout, layouts.ErrorLayout, settings.ThemeTab | — | Finished |
| f-006 | components.TooltipSwitch, components.HelpMenu, components.VideoPlayer | — | Finished |
| f-001 | auth.LoginForm, auth.SetPasswordForm, settings.UsersForm, settings.AccountForm, settings.AuditForm | The email-change Confirm page, which has no requirement (f-001-23) | Finished |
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
| 5 Design system alignment | 6 | Drawer where the rail serves better (f-010-1); menu style and motion not applied or recorded (D-1, D-3); filled and tonal samples (f-010-25); text button for Cancel (f-010-29) |
| 6 Responsive and accessibility | 3 | Menu button and palette cards out of keyboard reach, unnamed icon buttons, targets under 44 px, empty side column, missing widths, an English control name (f-010-9 to f-010-13, f-010-20 to f-010-23, f-010-26, f-010-30) |
| 7 Unresolved decisions | 6 | The screens leave these open, and each finding settles one: the team layout (f-010-1), the list of links (f-010-2), and how each theme gap closes (f-010-9 to f-010-12, f-010-24) |

Overall: 3 of 10, the lowest of passes 1 to 6.

Already in place and to be reused: the theme's two layouts, `NavigationLink`, `AvatarMenu`, `Snackbar`, the width roles and the palettes. Outside this review: the theme's colour values and the contrast of each palette, which test DC-12 measures on the running application.

### layouts.AdminLayout

| Element | Component chosen | Better one found |
|---|---|---|
| `layout_shell` | `NavigationDrawerLayout` | `NavigationRailLayout` (f-010-1) |
| `text_business_name` | `Text` | None better (`Heading` would compete with the page title) |
| `img_logo` | `Image` | None better (`Avatar` crops a picture to a circle and is for people) |
| `nav_queue`, `nav_dashboard`, `nav_inbox`, `nav_contacts`, `nav_leads`, `nav_calendar`, `nav_services`, `nav_knowledge`, `nav_policies`, `nav_analytics`, `nav_settings`, `nav_help` | `NavigationLink` | None better (`NavigationBar` holds three to five places) |
| `tooltip_switch` | `components.TooltipSwitch` | None better (reviewed under f-006) |
| `help_menu` | `components.HelpMenu` | None better (reviewed under f-006) |
| `ibtn_dashboard` | `IconButton` | None better (a `Button` with words takes the room of the app bar) |
| `avm_account` | `AvatarMenu` | None better |
| `mnu_account`, `mnu_signout`, `mnu_setup` | `MenuItem` | None better |

- **Controls:** all three are present; the tooltips switch and help videos sit in the app bar with the dashboard button. Every link, button and menu row has a tooltip key.
- **Accessibility:** keyboard: links, buttons and menus are reachable, the narrow-screen menu button is not (f-010-9). The rail's own button carries an English name (f-010-30). Focus: the theme shows it. Names of icon-only buttons: missing (f-010-10). Target size: f-010-9, f-010-11. State by colour alone: the open page has a filled indicator and the count is a number: passed. Motion: the theme follows the reduced-motion setting. Contrast: theme roles only. Error texts: none on this form.
- **Other checks:** no filled button; text styles are theme roles; the layout sets no width, its pages do; empty state: not applicable, the layout lists no record; phrase keys: every visible text has one; longer languages: the drawer holds them, a rail cuts long labels (f-010-1); the nine parts are present, with the gaps of f-010-4, f-010-5 and f-010-7. Applying the saved palette at page load: f-010-17.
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

- **Controls:** help videos present. No tooltips switch and no dashboard button, as UI Standards 12 sets for an application without customer sign-in.
- **Accessibility:** keyboard: the footer links are reachable. Focus: the theme's. Icon-only buttons: the help control (f-010-10). Target size: f-010-13. State by colour alone: none. Motion and contrast: the theme's. Error texts: none.
- **Other checks:** no button; text styles are theme roles; no width of its own; `FlowPanel` wraps by itself; empty state: with no published policy the footer shows no link, which is the normal state of a footer, not an empty list; phrase keys present; nine parts present, gaps f-010-15 and f-010-31. Longer languages: the footer row wraps. Applying the palette and mode: f-010-17.
- **Screen check:** no point raised.
- **Access:** all roles, as the access matrix.

### layouts.BlankLayout

| Element | Component chosen | Better one found |
|---|---|---|
| `layout_shell` | `NavigationDrawerLayout` | None better among the two theme layouts (f-010-12) |
| `help_menu` | `components.HelpMenu` | None better |

- **Controls:** help videos present, as UI Standards 12 item 2 sets for this layout.
- **Accessibility:** the help control's name (f-010-10); the menu button of an empty drawer (f-010-9, f-010-12); keyboard and focus: the theme's; no text, error, state or motion of its own.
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

- **Controls:** help videos present.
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

- **Controls:** the tab sits inside `settings.SettingsForm` on the admin layout, which holds the three controls. Tooltips on the card, Save and Cancel; none on the three samples (f-010-23).
- **Accessibility:** keyboard: the choice cannot be made (f-010-22). Selected state: not shown (f-010-22). Focus: the theme's. Target size: f-010-11. Contrast: test DC-12 covers every palette. Motion: the theme's. Error texts: none stated (f-010-28).
- **Other checks:** one filled button; `title-medium`, `body-small`, `headline-small`; the settings width comes from the Settings page; card width and grid not stated (f-010-26); empty state: eight fixed palettes, one selected; phrase keys present, longer languages wrap inside a card; nine parts present.
- **Screen check:** the three samples have no tooltip: a fault, f-010-23.
- **Access:** Owner and Manager, as f-010 scope rule 3, `set_palette` and the access matrix.
- **f-010 scope:** eight palettes: met; who chooses: met; applies on every layout: not on the error page (f-010-17); preview before save: met; cancel: met; what each card shows: not met (f-010-22, f-010-24, f-010-25); selector content names the business each palette suits: partly met (f-010-32); starting mode `system` and no mode setting: met on the admin, blank and theme screens, not stated on the customer and error layouts (f-010-17); status colour always with a word: met (`UsersForm`; see D-2); no styling of the application's own: met.

### Findings

| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
| f-010-1 | AdminLayout, Form and Elements | `layout_shell` | The team menu is a drawer on wide and narrow screens. Two sides: the screen's reason is that a drawer holds more than the 3 to 7 places of a rail; the architecture reference asks for a rail on wide screens and a drawer on narrow ones, and the specification table names a rail for the admin interface. UI Standards allows either layout. The theme's expressive rail answers the screen's reason: it expands to full labels on wide windows and leaves more room for content on medium ones | architecture reference section 9; spec-anvil-spec-table 1.4; NavigationRail.md sections 1 and 4; spec-ui-standards section 7 item 5 | `NavigationRailLayout` with `rail_style` `expressive`, `rail_adaptive` True and `navigation_rail_collapse_to` `modal_navigation_drawer` and `show_sidesheet` False, so that no empty side sheet stands beside the pages; the app bar controls in slot `slot_2`, the business name in `slot_4`. An expanded rail cuts a long label, so the labels of all five languages are checked to fit, and a label that does not fit is worded shorter in that language (spec-translation section 5) | High | No |
| f-010-2 | AdminLayout, note on links; Elements | The navigation links | Two sides: the architecture reference lists Action queue, Inbox, Contacts, Bookings, Follow-ups, Knowledge, Dashboard, Settings; the screen has twelve links, puts Dashboard second, says Calendar for Bookings, adds Leads, Services, Policies, Analytics and Help, and has no Follow-ups link. Every added link leads to a form of the requirement index. No ticket builds a follow-ups page: ticket 28 builds only its settings, and a follow-up that waits for approval shows in the action queue (UF-15) | architecture reference section 9; requirement-index; user-flows UF-15 | Keep the screen's links and correct architecture reference section 9 to them, with no Follow-ups link. State under Elements the roles of each link, as the access matrix's forms give them: Action queue, Dashboard, Inbox, Leads, Calendar, Knowledge and Help for every team role; Contacts for Owner, Manager and Admin; Services, Policies, Analytics and Settings for Owner and Manager | Medium | No |
| f-010-3 | AdminLayout, Actions | `nav_dashboard` | Only the icon button remembers the page it was opened from. A dashboard opened by the menu link has nowhere for its Return button to go | spec-ui-standards section 12 item 5 | The link and the button open the dashboard the same way, both remembering the page | High | Yes: Return works after the menu link |
| f-010-4 | AdminLayout, Elements, Data and Actions | `nav_queue` badge | The count of waiting items has no data row and no server function; the page load calls none that returns it | spec-ui-standards section 14.1 items 3 and 4 | Under Data, `nav_queue` badge: table `action_queue`, the count of its open rows. The page load also calls `list_items`, and `badge_count` is the number of items it returns | High | No |
| f-010-5 | AdminLayout, Elements and Actions | `mnu_setup` | "Only while setup is in progress" has no source: no function of the page load says whether setup is in progress (`get_wizard` does) | spec-ui-standards section 14.1 items 3 and 4 | For an Owner the page load also calls `get_wizard`; the row shows while `get_wizard` returns a step whose state is `open`. Data: `onboarding_steps` | High | No |
| f-010-6 | AdminLayout, Actions | The navigation links | Nothing says what the menu shows until the role is known, so a link the role may not use can appear and then vanish | Loading state (plan-design-review pass 2) | The links are hidden until the role has arrived | Medium | Yes: links appear after the role is known |
| f-010-7 | AdminLayout, Elements | `img_logo` | No place is stated for the logo | spec-ui-standards section 14.1 item 2 | State slot `slot_4`, before the business name, with `height` 40 | High | No |
| f-010-8 | AdminLayout, Elements | The navigation links | Twelve places in one unbroken list: daily work, set-up pages and Help look alike | Design hierarchy (plan-design-review pass 1) | Keep the order and add a `Divider` after `nav_calendar` and after `nav_policies`: daily work, then set-up of services and texts, then analytics, settings and help | Low | No |
| f-010-9 | All four layouts, Elements | The theme's menu button and narrow-screen drawer | The button that opens the menu on a narrow screen is a `div` with an icon: it takes no keyboard focus, has no name and is smaller than 44 px; the open drawer does not hold focus and Escape does not close it. Seen in the theme's source | spec-ui-standards section 13 items 2, 3, 4 and 8 | Change `m3-custom-theme`: a real button with a name and a 48 px target; the modal drawer holds focus and closes on Escape | High | No |
| f-010-10 | AdminLayout, Elements; applies to every icon-only control of the application | `ibtn_dashboard`, `avm_account`, `ibm_help`, `ibm_row` | No name that says what the button does. The theme's tooltip is a separate box that is not linked to its button, so it gives no name, on or off. The key `nav.dashboard.button` is used by no element. Seen in the theme's source | spec-ui-standards section 13 item 4 | Change `m3-custom-theme`: icon buttons and icon menus take a `label` property, their name for screen readers, which stays when tooltips are off. The screens then set it: `ibtn_dashboard` `nav.dashboard.button`, `avm_account` the new key `nav.account.menu` "Account", `ibm_help` `help.menu.button`, `ibm_row` `users.row.menu` | High | No |
| f-010-11 | Every form with a standard `Button` or `IconButton` | Buttons | The theme draws them 40 px high, with no larger touch area. Seen in the theme's source | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a 48 px touch area on standard buttons and icon buttons | High | No |
| f-010-12 | CustomerLayout, BlankLayout, ErrorLayout, Form | `layout_shell` with an empty `navigation` slot | The theme keeps a 360 px drawer column from 980 px width even when it holds nothing, and shows a menu button that opens an empty drawer below that. Sign-in and public pages sit off centre. Seen in the theme's source | spec-ui-standards section 7 item 8 (centred card) | Change `m3-custom-theme`: a layout with an empty navigation slot shows no drawer and no menu button | High | No |
| f-010-13 | CustomerLayout, Elements | `lnk_policy` | A footer text link is about 20 px high and no spacing is stated | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a role `footer-links` on a `FlowPanel` gives each `Link` in it a 44 px touch area and 8 px between links; `flow_footer` then takes the role, and no form holds a spacing value | High | No |
| f-010-14 | CustomerLayout, Elements | `text_contact` | A visitor on a phone cannot tap the telephone number or the email address | Journey (plan-design-review pass 3) | Add `lnk_phone` (`tel:`, tooltip "Call this number.", key `public.footer.phone.link.tooltip`) and `lnk_email` (`mailto:`, tooltip "Write an email.", key `public.footer.email.link.tooltip`), both in `flow_footer`, whose `footer-links` role (f-010-13) spaces them; `text_contact` keeps the address | Low | Yes: they open the phone or mail application |
| f-010-15 | CustomerLayout, Elements | `help_menu`, `flow_footer` | No slot is stated; the other layouts put the help control in `app_bar_links` | spec-ui-standards section 14.1 item 2 | State slot `app_bar_links` for `help_menu`, and `flow_footer` below the layout's content area | High | No |
| f-010-16 | BlankLayout, Form and User Flows | Purpose and the UF-10 row | Two sides: the screen says this layout frames the web form and the chat placed on the client's site; UI Standards says a server-served page sits on no layout, and the requirement index lists both as server-served pages | spec-ui-standards section 12 item 2; requirement-index | Take the web form and chat out of the purpose and remove the UF-10 row | High | No |
| f-010-17 | All four layouts, Actions | Page load | No layout states the order that shows the saved palette with no flash: `apply_saved` first. ErrorLayout has no page load, so the saved palette and the device's mode are not applied when the error page is the first page; CustomerLayout's page load names the palette and not the mode | f-010 scope rules 4 and 5; f-010 specification 1.2 | The page load of each of the four layouts runs these start-up calls in this order: 1 `m3x_theming.apply_saved()`; 2 `m3x_theming.set_menu_style("standard")` (D-1); 3 `m3x_motion.set_scheme("standard")` (D-3); 4 `m3x_theming.set_palette` with the value of `get_palette`; 5 `m3x_theming.set_mode("system")`; 6 the page's `lang` attribute is set, by the cases of f-006 specification 1.1: signed in (`get_my_account` answers), the `language` it returns; signed out on BlankLayout, which frames the sign-in and set-password screens, the browser's language (`anvil.js.window.navigator.language`, its first two letters) when `get_offered_languages` lists it, otherwise the business language; signed out on CustomerLayout and ErrorLayout, the public pages, the business language; a language no longer offered falls back to the business language, then to `en`. The business language is `app_language`, which `get_public_header` also returns; BlankLayout and ErrorLayout call it at page load too. Corrected with it: the `get_public_header` entry of the f-004 specification section 2 and its access matrix entry. ErrorLayout gets a page load | Medium | Yes: the business's colours show |
| f-010-18 | ErrorLayout, Elements and Text | `text_body` | One text for three causes. After a failed load it says the page moved or is not allowed, and there is no way to try again | Interaction states (plan-design-review pass 2) | After a failed load, `text_body` shows `error.page.load.body` "The page did not load. Try again." and `btn_retry` (outlined), `common.retry.button` "Try again", tooltip "Load the page again.", loads the page again | Medium | Yes: a retry |
| f-010-19 | ErrorLayout, Actions and Text | `btn_home`, `error.page.body` | A visitor on a public page is sent to the team's sign-in page and told about "your account" | architecture reference section 9 (customers never see the team application) | For a visitor, `btn_home` opens the public booking page (`/book`, architecture reference section 9) and `text_body` shows `error.page.visitor.body` "It may have moved. Go to the start page." | Medium | Yes: where a visitor lands |
| f-010-20 | ErrorLayout, Elements | `hdg_heading` | The error state has no icon | spec-ui-standards section 13 item 6 | Give the heading the icon `mi:error` | High | No |
| f-010-21 | ErrorLayout, Elements | The content column | 900 px is stated, but no element carries the width role | spec-ui-standards section 7 item 8 | Add the outer `ColumnPanel` with role `width-public` | High | No |
| f-010-22 | ThemeTab, Elements | `icard_palette` | The theme's `InteractiveCard` takes no keyboard focus and has no selected state, so the palette cannot be chosen by keyboard and nothing marks the one in use. Seen in the theme's source | spec-ui-standards section 13 items 2 and 6; section 3 item 1 | A `Card` for each palette with a `RadioButton` `rb_palette` carrying its name (its `value` the palette's code) and the card's tooltip, all inside one `RadioGroupPanel` `rg_palettes` around `rp_palettes`; the handler `rg_palettes_change` calls no server function and previews the chosen palette with `m3x_theming.set_palette`. `rg_palettes` shows the saved palette as selected at page load and after Cancel. `icard_palette`, `hdg_palette_name` and `icard_palette_click` go | High | No |
| f-010-23 | ThemeTab, Elements | `btn_sample_filled`, `btn_sample_outlined`, `lnk_sample` | Samples are live controls with no tooltip and no action, inside a card that is itself clickable: three extra Tab stops on each of eight cards | spec-ui-standards section 12 item 3; section 13 item 2 | Change `m3-custom-theme`: `Button` and `Link` take a `sample` property that draws them as enabled, out of the Tab order, with no click and no tooltip; the three samples then set it | High | No |
| f-010-24 | ThemeTab, Elements | The palette cards | No swatch, and the theme applies a palette to the whole page only, so all eight cards show the colours of the palette in use. Seen in the theme's source | f-010 scope rule 8 | Change `m3-custom-theme`: `Card` takes a `palette` property that colours that card only, and a role `palette-swatch` shows the palette's main colours. Each palette `Card` then sets `palette` and holds a `ColumnPanel` with role `palette-swatch` | Medium | Yes: each card shows its own colours |
| f-010-25 | ThemeTab, Elements | `btn_sample_filled` | Two sides: the scope asks for a filled and an outlined sample button; the screen shows a tonal one because a screen may have one filled button. A tonal button does not show the palette's main button colour | f-010 scope rule 8; spec-ui-standards section 8 item 1 | Draw `btn_sample_filled` filled, as a sample (f-010-23); it is no button of the screen, so "Save" stays the one filled button | Medium | No |
| f-010-26 | ThemeTab, Elements | The palette `Card` (f-010-22), `rp_palettes` | No card width and no `wrap_on`; how eight cards lie on wide and narrow screens is not said | spec-ui-standards section 7 items 6 and 8 | Role `width-grid-card` on each palette `Card`. Change `m3-custom-theme`: a role `items-wrap` lays a `RepeatingPanel`'s items side by side and wraps them; `rp_palettes` then takes it | High | No |
| f-010-27 | ThemeTab, Actions | The preview | Nothing says what happens to an unsaved preview when the user leaves the tab; it stays on screen and looks saved | f-010 specification 1.3 | Leaving the tab without Save restores the saved palette | Medium | Yes: an unsaved preview ends |
| f-010-28 | ThemeTab, Actions and Text | `btn_save` | Only success is stated. A refused save (`demo_read_only`, `not_allowed`) has no message | Interaction states (plan-design-review pass 2); f-010 specification section 2 | A `Snackbar` for each error of `set_palette`: `demo_read_only` `common.demo_read_only.error` "The demo cannot be changed. Make changes in your own account."; `not_allowed` `common.action.refused.error` "You cannot do this. Reload the page and try again."; `unknown_palette` `settings.palette.unknown.error` "These colours are not available. Choose another." | Medium | Yes: a message |
| f-010-29 | ThemeTab, Elements | `btn_cancel` | Two sides: the specification table lists Cancel as a secondary, outlined button; the screen draws it as a text button, which UI Standards keeps for low-emphasis actions | spec-anvil-spec-table 2.3; spec-ui-standards section 8 item 1 | Outlined | High | No |
| f-010-30 | AdminLayout, Elements (with f-010-1) | The expressive rail's menu button | The theme names it "Expand navigation" and "Collapse navigation" in English for screen readers, in every language. Seen in the theme's source | spec-translation sections 2 and 5 | Change `m3-custom-theme`: `NavigationRailLayout` takes the properties `expand_label` and `collapse_label`; the layout then sets `nav.rail.expand.button` "Expand navigation" and `nav.rail.collapse.button` "Collapse navigation" | High | No |
| f-010-31 | CustomerLayout, Data | `lnk_policy`, `text_contact` | "Title and address" and "address columns" name no columns, and `get_published_policies` returns no slug for the link's route `/legal/{slug}` | spec-ui-standards section 14.1 item 3 | Name `policies.name` and `policies.slug`, and `business_profile.address_line_1`, `address_line_2`, `city`, `country`, `postal_code`; `get_published_policies` also returns `slug`, and the f-026 specification entry and the access matrix entry of that function are corrected with it | High | No |
| f-010-32 | ThemeTab, Text | `palette.fit.*` | Several texts leave out kinds of business that the feature says a palette suits, so a client of those kinds is not guided | f-010 specification 1.1; f-010 scope rule 8 | `palette.fit.warm_coral` "Salons, spas, lifestyle, beauty"; `.calm_teal` "Fitness, wellness, physiotherapy, health services"; `.sophisticated_purple` "Executive coaching, premium consulting, high-end services"; `.sky_blue` "IT support, online tutors, digital and remote services"; `.forest_green` "Gardeners, trades, outdoor and sustainability services, financial advisers"; `.desert_rose` "Aestheticians, make-up artists, photographers, event planners"; `.default` stays | Low | No |

## f-006: tooltips, help videos and application language

### Ratings

| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 7 | Every video of the application in one flat list (f-006-3) |
| 2 Interaction states | 5 | Failed save of the switch (f-006-14); a video that does not load (f-006-19); the menu after "Show all" (f-006-2); the player's controls (f-006-16) |
| 3 User journey | 6 | The "Watch" offer, which teaches where the question arises, is not designed (f-006-6); tooltips for a visitor not stated (f-006-9) |
| 4 AI slop risk | 10 | Three utility controls from theme components; no decoration. No hard rejection |
| 5 Design system alignment | 6 | The theme's rich tooltip is not chosen for "Watch" (f-006-6); the dialog cannot take the stated width (f-006-18) |
| 6 Responsive and accessibility | 3 | Unnamed switch, menus a screen reader cannot follow, captions, tooltips that cannot be dismissed, small targets, cut labels, a crowded phone app bar (f-006-1, f-006-4, f-006-5, f-006-8, f-006-10 to f-006-13, f-006-15) |
| 7 Unresolved decisions | 7 | The screens leave these open, and each finding settles one: how the "Watch" offer is reached by keyboard and on a touch screen (f-006-6), and which theme changes carry the accessibility gaps (f-006-4, f-006-5, f-006-8, f-006-10, f-006-11) |

Overall: 3 of 10, the lowest of passes 1 to 6.

Already in place and to be reused: `IconButtonMenu`, `MenuItem`, `Dialog`, `m3.RichTooltip`, the custom component register. Outside this review: producing the videos.

### Always-available controls on every layout

| Layout | Who sees it | Help videos | Tooltips switch | Dashboard |
|---|---|---|---|---|
| Admin | Owner, Manager, Admin, Staff | Yes | Yes | Yes; the dashboard has its Return button (`btn_return`, f-005) |
| Customer | Everyone | Yes | No: the application has no customer sign-in | No |
| Blank | Everyone | Yes | No, as UI Standards 12 item 2 | No |
| Error | Everyone | Yes | No, as UI Standards 12 item 2 | No |

This agrees with UI Standards section 12 and f-006 scope rules 6 and 15. The switch for all videos is present (`mnu_all`). The gaps of the controls themselves are the findings below and f-010-3, f-010-10 and f-010-15.

**Language.** The five languages and which of them each screen uses follow f-006 specification 1.1; the controls' texts are phrase keys. Room for German was checked on each form: the gaps are f-006-4, f-006-13 and, for the team menu, f-010-1.

### components.TooltipSwitch

| Element | Component chosen | Better one found |
|---|---|---|
| `sw_tooltips` (the switch) | `Switch` | None better: `ToggleIconButton` was compared; a change of its shape does not tell a new user that tooltips are on, the switch with its word does |
| `text_tooltips` (the switch's word, part of the screen's `sw_tooltips` row: f-006-12) | `Text` | None better |
| `flow_tooltips` (the container of both, not listed by the screen: f-006-12) | `FlowPanel` | None better (the theme has no container component) |

- **Controls:** this is the tooltips control. It sits in the app bar of the admin layout, as the register and UI Standards 12 say. Its tooltip key is present.
- **Accessibility:** keyboard: the theme's switch is a checkbox and shows focus. Name: missing (f-006-10). Target size: f-006-11. State: the thumb's position, not colour alone. Motion and contrast: the theme's. Error text: none stated (f-006-14).
- **Other checks:** no button; no width of its own; `wrap_on` and container not stated (f-006-12); longer languages: the word is short, the app bar is tight (f-006-13); empty state: a value always shows; phrase keys present; nine parts present.
- **Screen check:** no point raised.
- **Access:** own, for team roles, as the access matrix and `update_my_account`.

### components.HelpMenu

| Element | Component chosen | Better one found |
|---|---|---|
| `ibm_help` | `IconButtonMenu` | None better |
| `mnu_video` | `MenuItem` | None better (`ListItem` in a `Dialog` or `BottomSheet` would leave the app bar pattern) |
| `mnu_all` | `MenuItem` with `selected` | None better |
| `mnu_none` | `MenuItem`, disabled | None better |

- **Controls:** this is the help control, on every layout. Tooltip keys on the button, each video and "Show all"; the disabled row takes no action.
- **Accessibility:** keyboard, followed as UF-24: the button opens the menu with Enter, the arrow keys move, Enter plays, Escape closes: the flow completes. A screen reader cannot follow the rows (f-006-5). Name of the icon button: f-010-10. Target size: rows are 44 px in the `standard` menu style; the button, f-010-11. State by colour alone: f-006-1. Longer languages: f-006-4. Motion and contrast: the theme's.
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
| f-006-3 | HelpMenu, Actions | `mnu_video` rows under "Show all" | Every video of the application in one unbroken list | Design hierarchy (plan-design-review pass 1) | Under "Show all", group the rows by page: a `Divider` and a disabled `MenuItem` with the page's name (the page's own title or menu-link phrase key, held in the help catalogue) head each group | Medium | No |
| f-006-4 | HelpMenu, Elements | `mnu_video` | A theme menu is at most 280 px wide and cuts a long row with an ellipsis, so long process names, German most of all, are not readable. Seen in the theme's source | spec-translation section 5; f-006 scope rule 13 | Change `m3-custom-theme` so that a menu row wraps; the screen states that rows wrap | High | No |
| f-006-5 | HelpMenu, Elements; applies to every theme menu and drop-down of the application | The menu rows | The rows have no menu role and take no focus; the arrow keys move a colour only, so a screen reader announces nothing. Seen in the theme's source | spec-ui-standards section 13 items 1 and 2 | Change `m3-custom-theme`: menu and menu-item roles, and focus on the highlighted row | High | No |
| f-006-6 | Each of the 13 forms that lists a help video; VideoPlayer, note | The "Watch" offer | No element of any screen says how a tooltip offers "Watch". The theme's plain tooltip is text only and goes when the pointer leaves, so it cannot hold it; a touch screen has no pointer to rest | f-006 scope rule 14; specification 1.3 item 3; spec-ui-standards section 3 item 1 | One rule: on a form that lists a help video, every element of that form that has a tooltip, those this review adds included, takes the theme's `m3.RichTooltip` in place of the plain tooltip, its text the element's tooltip key, `action_text` `tooltip.watch.action` and `on_action` opening `components.VideoPlayer` with the video. TooltipSwitch plays `tooltips_switch`, LoginForm `account_sign_in`, SetPasswordForm `account_first_sign_in`, AuditForm `team_audit_trail`, ThemeTab `settings_palette`. UsersForm plays `team_invite` on `btn_invite`, `txt_name`, `txt_email`, `dd_role`, `btn_send_invite`, `btn_cancel` and `mnu_resend`, and `team_roles` on every other one. AccountForm plays `calendar_connect` on `btn_connect`, `btn_disconnect` and the two buttons of its `dlg_confirm`, and `account_details` on every other one. The controls of the layouts, HelpMenu and VideoPlayer list no video. Change `m3-custom-theme`: from the component, Tab reaches the action, Escape closes the tooltip, and a long press shows it on a touch screen | High | Yes: a Watch action on tooltips |
| f-006-7 | TooltipSwitch, Actions | `sw_tooltips` | Nothing says how the switch reaches tooltips attached in code (`m3.RichTooltip`, used on date fields and others) | spec-ui-standards section 12 items 1 and 3 | State that one shared function sets plain and rich tooltips by the switch | High | No |
| f-006-8 | Every form with a tooltip | The theme's tooltip | It cannot be dismissed with Escape and vanishes when the pointer moves onto it. Seen in the theme's source | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.4.13) | Change `m3-custom-theme`: Escape hides the tooltip and it stays while the pointer is on it | High | No |
| f-006-9 | TooltipSwitch, Form | Tooltips for a visitor | Nothing says whether a signed-out person, who has no saved choice, sees tooltips | spec-ui-standards section 12 items 1 and 3 | State that a visitor sees tooltips | Low | Yes: what a visitor sees |
| f-006-10 | TooltipSwitch, Elements | `sw_tooltips` | The switch has no name: the word beside it is a separate component, not linked to it | spec-ui-standards section 13 items 1 and 4 | Change `m3-custom-theme`: `Switch` takes a `label` property, its name for screen readers; the screen then sets it to `tooltip.switch.label` | High | No |
| f-006-11 | TooltipSwitch, Elements | `sw_tooltips` | The theme's switch is 32 px high. Seen in the theme's source | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a 48 px touch area | High | No |
| f-006-12 | TooltipSwitch, Elements | `sw_tooltips` | One row stands for two components; the word and the container that holds both are not listed, and no `wrap_on` is stated | spec-ui-standards section 14.1 item 2; section 7 item 6 | List three elements: the container `flow_tooltips` (`FlowPanel`, `wrap_on` `never`), the switch `sw_tooltips` (`Switch`) and the word `text_tooltips` (`Text`) | High | No |
| f-006-13 | TooltipSwitch, Form | The app bar of the admin layout | On a phone the app bar holds the menu button, logo, business name, the word and switch, two icon buttons and the avatar; nothing says how they fit | spec-translation section 5 | On a compact window (the theme's window class, `m3x_adaptive`) the word `text_tooltips` is hidden and stays as the switch's name | Medium | No |
| f-006-14 | TooltipSwitch, Actions | `sw_tooltips_change` | Only success is stated | Interaction states (plan-design-review pass 2) | On a failed save the switch returns to its old position and a `Snackbar` shows `tooltip.switch.failed.error` "Not saved. Try again." | Medium | Yes: a message |
| f-006-15 | VideoPlayer, Actions | `player_host` | A subtitle track is given only with the English fallback; a video in the user's own language has no captions | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.2.2); f-006 scope rule 9 | Every help video has a caption track in its own language, which the user can turn on | High | Yes: captions |
| f-006-16 | VideoPlayer, Elements and Actions | `player_host` | Nothing says that the video has its controls (play, pause, volume, captions), whether it starts by itself, or that it stops when the dialog closes | spec-ui-standards section 13 item 2 | State that the `video` element shows the browser's controls (`controls`), starts when the dialog opens and stops when it closes | High | Yes: playing can be controlled |
| f-006-17 | VideoPlayer, Elements | `dlg_video` | No headline, so the dialog has no name and the user is not told which video plays | spec-ui-standards section 13 item 1 | The process name as the dialog's headline | High | No |
| f-006-18 | VideoPlayer, Form | `dlg_video` | 640 px is stated, no element carries the width role, and the theme's dialog is at most 560 px | spec-ui-standards section 7 item 8 | An outer `ColumnPanel` with role `width-modal-detail`. Change `m3-custom-theme`: a `Dialog` that holds a `width-modal-detail` panel grows to 640 px | High | No |
| f-006-19 | VideoPlayer, Actions | `form_show` | Nothing is shown when neither file loads | Interaction states (plan-design-review pass 2) | The dialog shows a `Text` with icon `mi:error`, `video.player.failed.error` "The video cannot be played now. Try again.", and the VideoPlayer row of the custom component register (`docs-local/design/app1/custom-component-register.md`) names the theme's `Text` too | Medium | Yes: a message |
| f-006-20 | VideoPlayer, Elements | `player_host` | The reason text is broken: a sentence ends and the next begins without a capital | docstd-screens-model, Elements | "… a plain HTML5 player; it is listed in the custom component register" | Low | No |

## f-001: accounts, roles and sign-in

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

- **Controls:** help videos on the blank layout (`account_sign_in`). No tooltips switch: signed out. Tooltip keys on all inputs and buttons.
- **Accessibility:** keyboard: every control is reachable in order; Enter does not submit (f-001-17). Names: the inputs carry labels; the loading indicator's name is f-001-15. Target size: f-010-11. Error and result with icon and text: yes. Contrast and motion: the theme's. Error texts: f-001-6, f-001-10, f-001-11, f-001-53.
- **Other checks:** one filled button at a time; `headline-large`, `body-medium`; width: f-001-18; one column, no `wrap_on` needed; empty state: lists no data; phrase keys present; longer languages wrap in a 400 px card; no page load action (f-001-7). Language: before sign-in the browser's where offered, otherwise the business's (f-006 specification 1.1); nothing on the screen contradicts it. Also on this form: f-001-8, f-001-9, f-001-12, f-001-16, f-001-36, f-001-38, f-001-39, f-001-45, f-001-46.
- **Screen check:** two filled buttons `btn_signin` and `btn_verify`: the element table shows `btn_verify` in place of `btn_signin`, so one shows at a time. No fault.
- **Access:** all roles, as the access matrix and `sign_in`.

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

- **Controls:** help videos (`account_first_sign_in`); no switch. Tooltip keys on all inputs and buttons.
- **Accessibility:** keyboard: reachable; Enter does not submit (f-001-17). The code picture has no written key beside it (f-001-5). Target size: f-010-11. Error texts: f-001-6, f-001-10. Contrast and motion: the theme's.
- **Other checks:** one filled button for each step; width: f-001-18; supporting text without a key (f-001-13); empty state: lists no data; steps not shown (f-001-16); no routing after enrolment (f-001-52); nine parts present. State by colour alone: an error carries an icon and a text. `wrap_on`: one column, none needed. Longer languages wrap in the card. Language before sign-in as on the sign-in form.
- **Screen check:** two filled buttons: one for each step, never both (element reasons). `get_my_account` not allowed to SignedOut: a fault, f-001-2; not allowed to Customer: no fault, as the application creates no customer account (f-001 scope rule 6 and architecture reference section 9). `get_my_account` is "own": it returns only the caller's record; no fault.
- **Access:** all roles, as the access matrix; `set_password` as specification section 2.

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
| `btn_cancel` | `Button` (text) | None better (appearance: f-001-29) |
| `dlg_confirm` | `Dialog` | None better |

- **Controls:** a tab of Settings on the admin layout, which holds the three controls. Videos `team_invite`, `team_roles`. A tooltip is missing on the confirm button (f-001-25).
- **Accessibility:** keyboard: menus by arrows, rows not announced (f-006-5). Name of the row menu: f-010-10. Status by word, icon and colour: passed. "Takes bookings" by colour only (f-001-28). Target size: f-010-11. Contrast and motion: the theme's. Dialog focus and Escape (`dlg_invite`, `dlg_confirm`, `dlg_role`): passed, the theme's `Dialog` keeps Anvil's focus handling and closes with Escape while `dismissible` is True (Dialog.md). Error texts: email not sent says what to do; address in use and last Owner do not (f-001-48, f-001-49); the added texts are f-001-43.
- **Other checks:** one filled button on the list and one in the dialog; grid `wrap_on` mobile; widths: f-001-19; empty state: its four parts are present but it cannot show (f-001-32); phrase keys: f-001-24; data: f-001-31; result messages: f-001-41; error codes: f-001-43, f-001-47; fresh sign-in: f-001-46. Theme text styles; longer languages: buttons grow and the grid wraps, menu rows f-006-4.
- **Screen check:** `end_user_sessions` not allowed to a Manager: the screen gives `mnu_sessions` to the Owner only, as scope rule 18. Two filled buttons `btn_invite` and `btn_send_invite`: the second sits in the invite dialog, apart from the list. No fault in either.
- **Access, action by action, against scope 16 to 19, specification section 2 and the matrix:** list, invite, send again, change role, deactivate and reactivate: Owner all, Manager Admin and Staff only, as they set. Own role and status: no action. Last Owner: no action offered, and `users.last_owner.error`. Only an Owner makes or removes a Manager or an Owner. End sessions: Owner only. Fresh sign-in: role change and inviting an Owner. Takes bookings: f-001-22. Audit trail: Owner only.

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
| `img_photo` | `Image` | `Avatar` (f-001-20) |
| `fu_photo` | `FileLoader` | None better |
| `text_calendar_state` | `Text` with icon | None better |

- **Controls:** admin layout, all three. Videos `account_details`, `calendar_connect`. Tooltip keys on all inputs and buttons; the disconnect confirmation is f-001-25.
- **Accessibility:** keyboard: every control reachable. Calendar state by word and icon: passed. Target size: f-010-11. Dialog focus and Escape (`dlg_confirm`): passed, the theme's `Dialog` keeps Anvil's focus handling and closes with Escape while `dismissible` is True (Dialog.md). Error texts: f-001-35, f-001-40; address taken and wrong current password do not say what to do (f-001-50, f-001-51). Contrast and motion: the theme's.
- **Other checks:** one filled button; `headline-large`, `title-medium`, `body-medium`; width: f-001-19; empty state: always shows the own account; public fields: f-001-21; data: f-001-30; result messages: f-001-41; error codes: f-001-42, f-001-47; fresh sign-in: f-001-46; nine parts present. `wrap_on`: one column, none needed; longer languages wrap in the cards. Language: `dd_language` offers only the offered languages, each named in itself, and the page reloads, as f-006 specification 1.2 sets.
- **Screen check:** `fu_photo` has no action of its own: the photo is saved by `btn_save_booking` through `save_practitioner`, which the access matrix lists as changing `photo`. `get_offered_languages` (all), `set_password` (all) and `save_practitioner` (Owner and Manager all) differ from the screen's "own": the language list holds no one's records, a password change changes only the caller's own, and this form sends only the caller's own booking profile. No fault in any.
- **Access:** own, for team roles, as the access matrix, `update_my_account`, `request_email_change` (fresh sign-in) and `save_practitioner`.

### settings.AuditForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title` | `Heading` | None better |
| `flow_filters` | `FlowPanel` | None better |
| `dp_from`, `dp_to` | `DatePicker` | None better |
| `dd_user`, `dd_action`, `dd_object` | `DropdownMenu` | None better (filter `Chip`s suit few values) |
| `btn_clear` | `Button` (outlined) | None better |
| `dg_audit` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` | None better |

- **Controls:** admin layout, all three. Video `team_audit_trail`. Tooltips on every filter and the button, the date fields' through `m3.RichTooltip` (f-006-7).
- **Accessibility:** keyboard: every filter reachable. Target size: f-010-11. No state by colour. Contrast and motion: the theme's. Dialog focus and Escape (`dlg_entry`, f-001-34): passed, the theme's `Dialog` keeps Anvil's focus handling and closes with Escape while `dismissible` is True (Dialog.md). The date pickers' own texts are English (f-001-44); they are outlined by the theme's default.
- **Screen check:** no point raised.
- **Other checks:** no filled button; list width: f-001-19; grid `wrap_on` mobile; empty state: the four parts, its action the outlined "Clear filters"; codes and no paging (f-001-33, f-001-37); no way back (f-001-36). Theme text styles; the filter row and the grid wrap with longer languages. Error texts: none arises from the filters; a refused list is f-001-43.
- **Access:** Owner only, as scope rules 3 and 16, `list_audit` and the access matrix.

### Findings

| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
| f-001-1 | UsersForm, Elements and Actions | `mnu_role` | No element lets the user choose the new role, so a role cannot be changed | f-001 scope rule 16; UF-03 | `dlg_role` (`Dialog`, headline `users.row.role`, content in a `ColumnPanel` with role `width-modal-form`) with `dd_new_role` (outlined, label `users.invite.role.label`, the roles the caller may give, tooltip `users.invite.role.tooltip`), `btn_change_role` (filled, `users.row.role`, tooltip `users.row.role.tooltip`) and `btn_role_cancel` (outlined, `common.cancel.button`, tooltip `common.cancel.button.tooltip`). Actions: `mnu_role_click` calls no server function and opens `dlg_role` with `dd_new_role` showing the current role; `dd_new_role_change` calls none and shows the chosen role's line (f-001-26); `btn_change_role_click` calls `change_role`, then closes the dialog and the row shows the new role, or shows the error (f-001-43, f-001-46); `btn_role_cancel_click` calls none, closes the dialog and saves nothing | High | Yes: the role can be chosen |
| f-001-2 | SetPasswordForm, Actions | Page load | `get_my_account` is asked before the password is set. A session that has not passed `sign_in` or `set_password` is refused by every server function, so the role that decides the second factor is not known. No action shows the expired-link message | f-001 specification 1.4 item 1 and 1.5 | Remove `get_my_account` from the page load and call it after `set_password` succeeds and answers that a second factor is needed (f-001-3). When the link signs no one in, expired or used, the page load hides the password fields and shows `auth.setpw.link.error` | High | No |
| f-001-3 | LoginForm, Actions; SetPasswordForm, Purpose | `btn_forgot` | It sends Anvil's own reset email. Nothing leads that link to `auth.SetPasswordForm`, so the application's password rules, language and sign-in time are passed by | f-001 specification 1.1 and section 2 (`set_password`); scope rule 9; spec-translation section 7 | `btn_forgot_click` calls a new server function `request_password_reset(email)` (anyone, rate limited), which returns the message `auth.signin.email_sent.message` for every address it accepts (refused as too many tries: f-001-53) and sends the application's own single-use set-password link to an active or invited account only; a deactivated account gets no link. `set_password` also answers `second_factor_needed`. The server tells the two uses apart by the session, never by what the browser says. For a password set through the set-password link on an account that already has a second factor, it saves the password, keeps no sign-in time, signs the session out and answers false: SetPasswordForm then enrols nothing and opens `auth.LoginForm` with reason `reset`, whose page load shows `auth.setpw.reset_done.message` "Your password is changed. Sign in with it and your second factor." (f-001-7). Through the link on an account with no second factor it answers true and SetPasswordForm goes on to enrolment, so someone who set a password but enrolled none can finish. A signed-in change (AccountForm `btn_password`, with `old_password`) keeps the session and its sign-in time, and shows `account.saved.message` (f-001-41). Corrected with it: f-001 specification sections 1.4 item 1 (which session holds a sign-in time) and 2 (`set_password`, and the new `request_password_reset`), and the access matrix entries of both | High | Yes: the application's own reset link, also to invited accounts |
| f-001-4 | SetPasswordForm, Text | `text_message`, expired link | "Ask for a new one", with no control that does so and no way to the sign-in page | f-006 scope rule 12; flow cannot be completed | `btn_signin_page` (outlined), `auth.setpw.signin.button` "Go to sign-in", tooltip "Open the sign-in page."; `auth.setpw.link.error` reads "This link has expired or was used. Go to sign-in and use Forgot password?, or ask the person who invited you for a new one." | High | Yes: a way back |
| f-001-5 | SetPasswordForm, Elements | `img_qr` | Only a picture. A user whose authenticator application is on the same device cannot scan it. The key `auth.setpw.qr.label` has no element | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.1.1); flow cannot be completed | Above the picture, `text_qr` (`Text`) shows `auth.setpw.qr.label`. Below it, `text_key` shows `auth.setpw.key.label` "Or type this key into your app:" and the key; `btn_copy_key` (outlined) `auth.setpw.key.copy.button` "Copy key", tooltip "Copy the key." | High | Yes: the key can be typed |
| f-001-6 | SetPasswordForm, Text; LoginForm, Elements | `txt_code`, `btn_confirm_code` | The set-up step has no message for a wrong code; at sign-in the code error is not on the field | spec-ui-standards section 8 item 6 | `txt_code`'s error state with the message in its supporting text on both forms: `auth.signin.code.error` at sign-in, `auth.setpw.code.error` "That code was not accepted. Enter the code your app shows now." at set-up | High | Yes: a message |
| f-001-7 | LoginForm, Actions | Page load | None stated: nothing applies the start-up routing, shows the idle or fresh-sign-in message, or returns the user to the same place; a refused idle call would show only the general error | architecture reference section 10; f-001 specification 1.5 items 2 and 3; spec-ui-standards section 14.1 item 4 | Action "Page load", handler `form_show`. Opened with reason `fresh`: f-001-46. Opened with reason `reset` (by SetPasswordForm after a password set on an account with a second factor, f-001-3): the sign-in fields show with `auth.setpw.reset_done.message` in `text_message`, and no `get_my_account` call. Opened with reason `idle`: `auth.signin.idle.message` shows, and after sign-in the form it came from opens. Otherwise it calls `get_my_account`: refused with `not_allowed` (no valid session), the sign-in fields show; `owner_factor_needed` true, the form stays and shows the state of f-001-9; `setup_complete` false and role `owner`, `onboarding.WizardForm` opens; `setup_complete` false and another role, the state of f-001-8 shows; else `queue.ActionQueueForm` opens. A successful sign-in applies the same conditions to the answer of `sign_in`, the `owner_factor_needed` one first also where there is a form to return to; only with no form to return to do the others route. A shared client function opens this form with reason `idle` and the current form when a server call raises `not_allowed` and `anvil.users.get_user()` then returns no user. `get_my_account` also returns `setup_complete`; its f-001 specification section 2 entry and access matrix entry are corrected with it | High | Yes: routing and a return to the same place |
| f-001-8 | LoginForm, Actions | The landing page | Manager, Admin and Staff who sign in before setup is complete have no "setup in progress" page | architecture reference section 10 | When `sign_in` returns that setup is not finished, a state with `auth.signin.setup.message` "Setup is still in progress. Try again when the Owner has finished it." and `btn_signout` (outlined, `nav.account.menu.signout`, its tooltip). `sign_in` also returns `setup_complete`; its f-001 specification section 2 entry and access matrix entry are corrected with it | High | Yes: what these roles see |
| f-001-9 | LoginForm, Elements and Actions | The Owner's second factor | An Owner who holds a factor that is not a passkey or security key is refused every Owner action, and no screen shows how to remove it | f-001 scope rule 11; specification 1.4 item 5 | `sign_in` and `get_my_account` also answer `owner_factor_needed` (true for an Owner with any factor that is not FIDO2). While it is true, LoginForm stays after sign-in (f-001-7) and shows this state with `btn_add_passkey` (outlined, `auth.setpw.passkey.button`, tooltip `auth.setpw.passkey.button.tooltip`). With setup complete the text is `auth.signin.owner_factor.message` "Owners use a passkey or security key. Add one now in place of your authenticator app." and there is `btn_continue` (text, `auth.signin.owner_factor.later.button` "Continue for now", tooltip "Go on without the Owner actions."); `btn_continue_click` calls no server function and opens `queue.ActionQueueForm`, the Owner-only functions staying refused. With setup incomplete the wizard's functions are Owner-only and so refused to this Owner: the text is `auth.signin.owner_factor.setup.message` "Owners use a passkey or security key. Add one to set up the business.", there is no `btn_continue`, and `btn_signout` (outlined, `nav.account.menu.signout`, its tooltip) is the way out. `btn_add_passkey_click` enrols the passkey (Anvil Users MFA), then calls a new server function `remove_other_factors`, then routes by f-001-7. `remove_other_factors` acts only for a signed-in Owner on the Owner's own account, and removes nothing unless the server finds a FIDO2 factor on that account (otherwise `no_fido2_factor`, shown in `text_message` as `auth.signin.owner_factor.no_passkey.error` "No passkey or security key was found. Add one first."). It is the repair that specification 1.4 item 5 asks for, so it is not one of the Owner-only functions rule 11 refuses, and its specification entry says so. Corrected with it: f-001 specification sections 1.4 item 5 and 2 (`sign_in`, `get_my_account`, the new `remove_other_factors`), and the access matrix entries of the three | High | Yes: a way to repair |
| f-001-10 | LoginForm and SetPasswordForm, Text | `btn_passkey`, `btn_use_passkey` | No message when the device cannot use a passkey, or the user cancels. An Owner then is not told why or what to do | Interaction states (plan-design-review pass 2) | `text_message` shows `auth.passkey.unsupported.error` "This device cannot use a passkey. Use a security key, or another device." or `auth.passkey.cancelled.error` "The passkey was not used. Try again." | Medium | Yes: a message |
| f-001-11 | LoginForm, Actions | `btn_forgot` with an empty email field | Nothing is said | spec-ui-standards section 8 item 6 | `txt_email`'s error state with `auth.signin.email.required.error` "Enter your email address first." | High | Yes: a message |
| f-001-12 | LoginForm, Elements | `card_signin` | No business name or logo: the user cannot see whose sign-in it is | Journey and trust (plan-design-review passes 1 and 3); `DESIGN.md`, "Logo and imagery" | Above the title, `img_logo` (`Image`, `business_profile.logo`, `height` 40) and `text_business_name` (`business_profile.business_name`), filled by `get_public_header` at page load | Medium | No |
| f-001-13 | SetPasswordForm, Elements and Text | `txt_password` | The supporting text that states the rule has no phrase key | spec-ui-standards section 6 items 1 and 3 | `auth.setpw.password.support` "At least 8 characters. Not the business name or your email." | High | No |
| f-001-14 | Every form with a result or error `Text` | `text_message` and the like | A message that appears is not announced to a screen reader. Seen in the theme's source | spec-ui-standards section 13 item 1 (WCAG 2.2, 4.1.3) | Change `m3-custom-theme`: `Text` takes a `live` property that makes it a status message. The screens then set it True on `text_message` (LoginForm, SetPasswordForm), `text_body` (ErrorLayout), the video player's failure `Text` (f-006-19), `text_photo_error` (f-001-40) and `text_calendar_state` | High | No |
| f-001-15 | LoginForm, Elements | `load_wait` | The indicator's name for screen readers is the theme's English "Loading" | spec-translation sections 2 and 5 | `label` `common.loading.label` "Please wait" | High | No |
| f-001-16 | SetPasswordForm and LoginForm, Elements | The two steps | Nothing says there is a second step. A fault of the rule, reported for decision: UI Standards 8 item 7 puts a guided multi-step task in the layout's side sheet and calls the server once, at the last step, while 7 item 8 gives sign-in a centred card, and a sign-in in two steps calls the server at each step | spec-ui-standards section 8 item 7; section 7 item 8 | Depends on that decision: if sign-in steps stay on their card, add `text_step` with `auth.step.label` "Step {number} of 2" | High | Yes: the step is shown |
| f-001-17 | LoginForm and SetPasswordForm, Actions | The inputs | The Enter key does not submit a step | Journey (plan-design-review pass 3) | `pressed_enter` of the last input runs the step's button | Low | Yes: Enter submits |
| f-001-18 | LoginForm and SetPasswordForm, Form and Elements | `card_signin`, `card_setpw` | 400 px is stated, but no element carries the width role | spec-ui-standards section 7 item 8 | An outer `ColumnPanel` with role `width-sign-in` | High | No |
| f-001-19 | AccountForm, AuditForm, UsersForm (list and dialog), Form and Elements | The outer column | No width role on any. The users list states 1200 px inside the Settings tab, which is 1000 px wide | spec-ui-standards section 7 item 8 | `width-editor` on the account page, `width-list` on the audit page, `width-modal-form` in `dlg_invite` and `dlg_role` (f-001-1), `width-modal-detail` in `dlg_entry` (f-001-34); the users tab takes the Settings width | High | No |
| f-001-20 | AccountForm, Elements | `img_photo` | The theme's `Avatar` shows a person's picture, with initials while there is none; the reason "no theme component shows a stored picture" is not right | spec-ui-standards section 3 items 1 and 2 | `av_photo`, an `Avatar` with `image` and `user_name`, in place of `img_photo` | High | No |
| f-001-21 | AccountForm, Elements | `fu_photo`, `txt_specialisations` | That the photo and the text are public is said only in a tooltip, which can be switched off | Journey and trust (plan-design-review pass 3) | `txt_specialisations` takes `supporting_text` `account.booking.specialisations.support` "Shown publicly on the booking page." (its error message stands there while it is in the error state). `FileLoader` has no supporting text, so under `fu_photo` a `Text` `text_photo_support` (body-small) shows `account.booking.photo.support` "Shown publicly on the booking page. JPEG or PNG, up to 5 MB." | Medium | No |
| f-001-22 | UsersForm, note and Elements | `mnu_practitioner` | The note limits a Manager's rows to Admin and Staff, while a Manager may choose who takes bookings for anyone, themselves included | [[[default:shared-features/shared-f-031/specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md), section 1.1 item 3 (the Owner or a Manager sets `is_practitioner` on the Users screen); access matrix, `save_practitioner` | The row menu offers "Takes bookings" to a Manager on every row, own included; the other actions stay limited | Medium | Yes: who may use it |
| f-001-23 | AccountForm, Actions | `btn_email`: the Confirm page | The link opens a page served by the server (`/_/api/account/confirm-email`) that has no screen requirement, no text, no help video link and no line in the requirement index | spec-ui-standards section 12 item 2; section 6 item 1; f-001 specification 1.9 item 2 | A requirement for this server-served page and a line in the index: in the user's language, `account.email.confirm.title` "Confirm your new email", a button `account.email.confirm.button` "Confirm" with tooltip `account.email.confirm.button.tooltip` "Use this as your sign-in email.", the help video link (`account_details`), and one message for each result: done `account.email.confirm.done` "Your sign-in email is changed."; `used` `account.email.confirm.used.error` "This link was already used. If your email did not change, ask for the change again in My account."; `expired` `account.email.confirm.expired.error` "This link has expired. Ask for the change again in My account."; `not_found` `account.email.confirm.not_found.error` "This link is not valid. Ask for the change again in My account."; `email_taken` `account.email.taken.error` | High | Yes: the page is designed |
| f-001-24 | UsersForm, Text | `dlg_confirm` | No confirmation text for reactivate, and no headline for either confirmation | spec-ui-standards section 6 item 1; section 14.1 item 7 | `users.confirm.reactivate.body` "Reactivate {name}? They can sign in again."; headlines `users.confirm.deactivate.title` "Deactivate team member", `users.confirm.reactivate.title` "Reactivate team member", `users.confirm.sessions.title` "End sessions" | High | No |
| f-001-25 | UsersForm and AccountForm, Elements | The confirm buttons of the dialogs | No tooltip on "Confirm", and the dialogs' buttons are not listed as elements | spec-ui-standards section 12 item 3; section 14.1 item 2 | List `dlg_confirm` on AccountForm too, with headline `account.calendar.disconnect.title` "Disconnect calendar", and each dialog's buttons: the action button (filled) named `users.row.deactivate`, `users.row.reactivate`, `users.row.sessions` or `account.calendar.disconnect.button`, with that action's existing tooltip key (`users.row.status.tooltip`, `users.row.sessions.tooltip`, `account.calendar.disconnect.button.tooltip`), and `btn_confirm_cancel` (outlined, `common.cancel.button`, tooltip `common.cancel.button.tooltip`). `common.confirm.button` goes | High | No |
| f-001-26 | UsersForm, Elements | `dd_role` | What Manager, Admin and Staff may do is not said where the role is given | Journey (plan-design-review pass 3) | `dd_role`'s and `dd_new_role`'s `supporting_text` shows the chosen role's line: `role.description.owner` "Everything, including users, the Vault and money settings.", `.manager` "Day-to-day management and Admin and Staff users.", `.admin` "Bookings and customers.", `.staff` "Their own calendar and assigned records." | Medium | No |
| f-001-27 | UsersForm, Elements | `dlg_invite` | A form of three fields in a small dialog on a phone | Theme's Dialog rules (Dialog.md section 6) | Set `full_screen` True on a compact window (`m3x_adaptive`) | Low | No |
| f-001-28 | UsersForm, Elements | `mnu_practitioner` | On or off is shown by colour only | spec-ui-standards section 13 item 6 | `trailing_icon` `mi:check` while on | High | No |
| f-001-29 | UsersForm, Elements | `btn_cancel` | Two sides, as f-010-29: the specification table draws Cancel outlined, the screen as a text button | spec-anvil-spec-table 2.3; spec-ui-standards section 8 item 1 | Outlined | High | No |
| f-001-30 | AccountForm, Data and Text | `text_current_email` | `get_my_account` returns no email, so the address has no source; a waiting new address has no words | spec-ui-standards section 14.1 items 3, 4 and 7; f-001 specification section 2 | `get_my_account` also returns `email` and `pending_email`; a waiting address shows `account.email.pending.message` "Not yet confirmed: {email}". The f-001 specification section 2 entry and the access matrix entry of `get_my_account` are corrected with it | High | No |
| f-001-31 | UsersForm, Data | `mnu_practitioner` | The column it shows is not in the data table | spec-ui-standards section 14.1 item 3 | Add `users.is_practitioner` | High | No |
| f-001-32 | UsersForm, Empty State | The empty list | The list always holds the signed-in user, so the empty state never shows and a new Owner gets no first step | Journey (plan-design-review pass 2) | Show the empty state's text above the list while the user is alone in it | Low | Yes: guidance shows |
| f-001-33 | AuditForm, Data and Text | `dg_audit`, `dd_action`, `dd_object` | Action and record kinds have no phrases, so the screen would show codes such as `login_failed` | spec-ui-standards section 6 item 1; spec-translation section 3 | Keys `audit.action.{action_type}`: `login` "Sign-in", `logout` "Sign-out", `login_failed` "Failed sign-in", `login_locked` "Sign-in locked", `mfa_reset` "Second factor reset", `user_invited` "Invitation", `role_changed` "Role changed", `user_deactivated` "Deactivated", `user_reactivated` "Reactivated", `sessions_ended` "Sessions ended", `owner_appointed` "Owner appointed", `vault_opened` "Vault opened", `payment_recorded` "Payment recorded", `refund_issued` "Refund issued", `price_changed` "Price changed", `data_exported` "Data exported", `gateway_changed` "Payment gateway changed", `setting_changed` "Setting changed". Keys `audit.object.{object_type}`: `user` "Person", `contact` "Contact", `booking` "Booking", `invoice` "Invoice", `setting` "Setting", `channel` "Channel". Also `audit.user.system` "System", `audit.user.ai` "AI". A feature that names a further kind adds its key and English text to the text table of its own screen requirements | High | No |
| f-001-34 | AuditForm, Data | The Record column | It shows only a row's number, which tells the Owner nothing, and not what changed | UF-03; f-001 scope rule 20 | `list_audit` also returns the record's name, read at display, and `activity_log.changes`; the Record column shows kind and name. `lnk_details` (`audit.row.details.link` "Details", tooltip `audit.row.details.link.tooltip` "See what changed.") opens `dlg_entry` (`Dialog`, headline `audit.details.title` "What changed"): a `RepeatingPanel` with one `Text` for each changed field, `audit.details.change.message` "{field}: {before} → {after}". `{field}` is the key `audit.field.{column}`: `role` "Role", `account_status` "Status", `email` "Sign-in email", `is_practitioner` "Takes bookings", `palette` "Colours", `app_language` "Business language". Coded values: `audit.value.role.owner` "Owner", `.manager` "Manager", `.admin` "Admin", `.staff` "Staff", `.customer` "Customer"; `audit.value.account_status.invited` "Invited", `.active` "Active", `.deactivated` "Deactivated"; a palette shows `palette.name.{value}` and a language its name from `get_offered_languages`. True and false show `audit.value.yes` "Yes" and `audit.value.no` "No"; an empty value `audit.value.empty` "(empty)"; a hidden value (`***`) `audit.value.hidden` "Hidden"; a date or time in the user's language format, in the business time zone; other text and numbers as stored. A feature that audits a further field or code adds its `audit.field` or `audit.value` key to its own text table. The dialog also holds `btn_entry_close` (`Button` text, `common.close.button`, tooltip `audit.details.close.button.tooltip` "Close these details."). The f-001 specification section 2 entry and the access matrix entry of `list_audit` are corrected with it | Medium | Yes: more is shown |
| f-001-35 | AccountForm, Elements | `txt_new` | A new password is typed once; a typing slip locks the user out until a reset | Journey (plan-design-review pass 3) | `txt_new_repeat` (outlined, `hide_text`), `account.password.repeat.label` "Repeat new password", tooltip "Type the new password again."; a difference shows `auth.setpw.mismatch.error` | Medium | Yes: a check |
| f-001-36 | LoginForm and AuditForm, Elements | The second step; the audit page | No control leads back | f-006 scope rule 12 | `btn_back` (outlined), `common.back.button` "Back", tooltip "Go back.". On LoginForm: on every second step, a fresh sign-in's included, it returns to the first step; on the first step of a fresh sign-in it returns to the form the user came from and runs nothing (f-001-46); no other state shows it. On the audit page it opens the Settings users tab | Medium | Yes: a way back |
| f-001-37 | AuditForm, Actions | `dg_audit` | Up to 30 days of rows are asked for at once; no page or limit is stated | spec-anvil-platform-standards section 13 (bounded queries) | `list_audit` returns 50 rows and takes the time of the last row shown; `btn_more` (outlined, `common.show_more.button` "Show more", tooltip "Show older entries.") asks for the next 50. The f-001 specification section 2 entry and the access matrix entry of `list_audit` are corrected with it | Medium | Yes: 50 rows at a time and a Show more button |
| f-001-38 | LoginForm, Text | `auth.signin.failed.error` | Nothing says that a deactivated or invited account gets this same message | sec-authentication-session, Implementation Guidance | State under Text that `auth.signin.failed.error` is also shown for a deactivated or invited account | Low | No |
| f-001-39 | LoginForm and SetPasswordForm, Elements | `txt_code` on both forms and the second step | The code field does not ask for the number keyboard, and both kinds of second factor are offered to every user | Journey (plan-design-review pass 3) | `txt_code` `type` `tel` on LoginForm and on SetPasswordForm; `sign_in`'s `mfa_required` answer names the kinds enrolled, and the second step of LoginForm shows only those. The f-001 specification section 2 entry and the access matrix entry of `sign_in` are corrected with it | Low | Yes: what the second step shows |
| f-001-40 | AccountForm, Elements, Actions and Text | `fu_photo` | A file of the wrong kind or size has no stated limit and no message | spec-ui-standards section 8 item 6; section 14.1 item 4 | `file_types` `image/jpeg, image/png`. `fu_photo_change` calls no server function and refuses a file of another type or over 5 MB; `save_practitioner` makes the same check and answers the new error `invalid_photo`. Either way `text_photo_error` (`Text` under `fu_photo`, icon `mi:error`, `icon_color` `theme:error`, hidden until a photo is refused) shows `account.booking.photo.error` "Choose a JPEG or PNG picture of up to 5 MB.", and the text and link boxes are not marked. Corrected with it: the `save_practitioner` entry of the f-031 specification section 2 and its access matrix entry | High | Yes: a check and a message |
| f-001-41 | UsersForm and AccountForm, Elements and Actions | The success messages ("Saved.", "Invitation sent.") | No component is named to show them, though the texts exist | spec-ui-standards section 3 item 1; section 14.1 item 2 | The theme's `Snackbar`, named in each action's result: `account.saved.message` (save, booking profile, password), `users.invite.sent.message` (invite, send again), `account.email.sent.message` (email change) | High | No |
| f-001-42 | AccountForm, Actions and Text | `txt_new`, `txt_name`, `txt_phone`, `txt_new_email` | `set_password` errors `password_too_short`, `password_breached`, `password_has_context_word` and the `invalid_value` of `update_my_account` and `request_email_change` have no message | spec-ui-standards section 8 item 6; f-001 specification section 6 item 6 | Each field's error state: `txt_new` shows `auth.setpw.short.error`, `.breached.error` or `.context.error`; the other fields show `common.field.invalid.error` "This value was not accepted. Check it and try again." | High | Yes: a message |
| f-001-43 | UsersForm and AuditForm, Actions and Text | The invite dialog, row actions and the two lists | `not_allowed`, `invalid_role`, `own_account` and `not_invited` have no message | f-001 specification section 6 item 6 | A `Snackbar`, also when `list_users` or `list_audit` is refused: `not_allowed` `common.action.refused.error` "You cannot do this. Reload the page and try again."; `invalid_role` `users.role.invalid.error` "You cannot give this role. Choose another role."; `own_account` `users.own_account.error` "You cannot change your own role or status. Ask another Owner or Manager to do it."; `not_invited` `users.not_invited.error` "This person has already accepted the invitation. Reload the page." | Medium | Yes: a message |
| f-001-44 | AuditForm, Elements; every date picker and full-screen dialog of the application | `dp_from`, `dp_to` | The theme's picker shows "Date", "Select date", month and day names, "OK" and "Cancel" in English, and a full-screen dialog names its close button "Close" in English. Seen in the theme's source | spec-translation sections 2 and 5 | Change `m3-custom-theme`: `DatePicker` and the full-screen `Dialog` write their own texts in the language of the page's `lang` attribute, in the five languages; each layout's page load sets `lang`, in the start-up order of f-010-17, by the cases of f-006 specification 1.1: signed in, the `language` of `get_my_account` (`users.language`); sign-in and set-password screens before sign-in, the browser's language (`navigator.language`) when `get_offered_languages` lists it, otherwise the business language; public pages, the business language; the business language is `app_language`, which `get_public_header` also returns (f-010-17) | High | No |
| f-001-45 | LoginForm, Elements and Actions | `btn_reset_factor` | The action sends an email and shows nothing, and the step the button shows on is not stated | Interaction states (plan-design-review pass 2) | `btn_reset_factor_click` then shows `auth.signin.email_sent.message` in `text_message`; state under Elements that the button shows on the second step only | Medium | Yes: a message |
| f-001-46 | UsersForm, AccountForm and LoginForm, Actions | `btn_change_role` (f-001-1), `btn_send_invite` (role Owner), `btn_email` | A change of role, inviting an Owner and changing the sign-in email need a sign-in within 5 minutes, and no screen gives that step, so these flows cannot be completed. A signed-in user who reaches the sign-in route is sent on to the home screen | f-001 scope rule 15; specification 1.5 step 3; UF-03, UF-04 | When `change_role`, `invite_user` or `request_email_change` answers `fresh_second_factor_needed`, the form closes its open dialog and opens `auth.LoginForm` with reason `fresh`, the form to return to and the waiting action with its values, held in the browser only. So opened, LoginForm does no routing, shows `auth.signin.fresh.message`, asks for password and second factor (`sign_in`), then opens the form it came from, whose `form_show` runs the waiting action once and shows its result. `btn_back` behaves as f-001-36 states: from the second step to the first, and from the first step to the form the user came from without running the action | High | Yes: the actions can be completed |
| f-001-47 | AccountForm and UsersForm, Actions and Text | `btn_save_booking`, `mnu_practitioner` | `save_practitioner` can answer `invalid` or `not_allowed`, and neither form has a message for them | spec-ui-standards section 8 item 6; [[[default:shared-features/shared-f-031/specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md), section 2, `save_practitioner` | On AccountForm, `invalid_photo` shows in `text_photo_error` (f-001-40); `invalid` sets the error state of `txt_specialisations` and `txt_meeting_link` with `account.booking.invalid.error` "The booking profile was not saved. Check the text and the link, then try again."; on UsersForm, `invalid` shows a `Snackbar` with `users.practitioner.invalid.error` "This was not changed. Reload the page and try again."; on both, `not_allowed` shows a `Snackbar` with `common.action.refused.error` "You cannot do this. Reload the page and try again." | High | Yes: a message |
| f-001-48 | UsersForm, Text | `users.invite.in_use.error` | "This email already has an account." does not say what to do | spec-ui-standards section 13 item 5 | "This email already has an account. Use another email, or find the person in the team list." | High | No |
| f-001-49 | UsersForm, Text | `users.last_owner.error` | "The business must keep one active Owner." does not say what to do | spec-ui-standards section 13 item 5 | "The business must keep one active Owner. Make another person an Owner first." | High | No |
| f-001-50 | AccountForm, Text | `account.email.taken.error` | "Another account uses this address." does not say what to do; the Confirm page of f-001-23 shows it too | spec-ui-standards section 13 item 5 | "Another account uses this address. Ask for the change again in My account with a different address." | High | No |
| f-001-51 | AccountForm, Text | `account.password.wrong.error` | "The current password is not right." does not say what to do | spec-ui-standards section 13 item 5 | "The current password is not right. Type it again." | High | No |
| f-001-52 | SetPasswordForm, Actions | `btn_use_passkey_click`, `btn_confirm_code_click` | Both end with "the home screen opens". The start-up routing by role and setup is stated only for LoginForm, so the first Owner, who comes in by the link, misses the setup wizard, and a Manager, Admin or Staff member invited during setup does not see "setup in progress" | architecture reference section 10; user-flows UF-02 | When enrolment succeeds, both handlers open `auth.LoginForm` with no reason, whose page load routes the signed-in user as f-001-7 sets: an Owner with setup incomplete to `onboarding.WizardForm`, another role with setup incomplete to the "setup in progress" state (f-001-8), everyone else to `queue.ActionQueueForm` | High | Yes: where a new user lands |
| f-001-53 | LoginForm, Actions and Text | `btn_signin`, `btn_verify`, `btn_passkey`, `btn_forgot` | `sign_in` can answer `rate_limited`, and a reset request can be refused as too many tries; neither has a message | f-001 specification section 6 item 6 and section 2 (`sign_in`) | Each shows in `text_message` with icon `mi:error`. For `sign_in`, `rate_limited` shows `auth.signin.failed.error` "Email or password not accepted. Check both, or wait 15 minutes after several tries.", the same as a wrong password (specification 1.4 item 2). `request_password_reset` (f-001-3) answers `rate_limited`, counted for each address typed whether or not it has an account, shown as `auth.signin.reset.rate_limited.error` "Too many requests. Wait 15 minutes, then try again.", so neither text shows whether an address has an account | Medium | Yes: a message |
