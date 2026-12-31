---
title: "mb-1-fda-c23-app1-task-01-design-extract"
doc-id: "mb-4d8e4d85"
updated: "2026-12-31"
type: record
aliases: ["mb-4d8e4d85"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 01: DESIGN.md, the theme usage guide, navigation, access and flows

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\DESIGN.md` > Mybizz-FDA — DESIGN

Lines 12 to 48. The design system under review

~~~~
## The law of this document

1. **Nothing departs from `m3-custom-theme`.** The theme rules appearance: colours, fonts, spacing, shapes, elevation, state layers, motion and its own components.
2. **This document records choices, never values.** Every value lives in the theme, exposed as design tokens and colour and type roles.
3. Every form meets [[[default:specifications-global/spec-ui-standards|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md).
4. Every element uses the theme component that serves it best, chosen from the whole inventory (UI Standards section 3).
5. Not used: `Label`, `HtmlTemplate`, `HtmlPanel`, Anvil Extras, and any component outside the theme and the application's `approved_components`.
6. Where a technical fact here differs from `mb-1-fda-architecture-reference.md`, the architecture reference is correct.

## What a person remembers

Nothing waits unnoticed: what needs the team is on the first screen, one click from done.

## Choices

| Choice | Mybizz-FDA |
|---|---|
| Design system | Material Design 3 through `m3-custom-theme` |
| Typography | Roboto throughout |
| Starting palette | `professional_blue`, until the business chooses another of the theme's eight |
| Starting mode | `system`: light or dark as the device is set |
| User choice | The Owner or a Manager chooses the palette for the whole business; no user chooses a mode |
| Menu style | `standard` |
| Logo and imagery | The business's own logo, uploaded to its business profile (f-004). The application holds no imagery file of its own |
| Tone of text | As below |

Palette and mode follow [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) rules 3, 4 and 5.

## Tone of text

Clear, calm and practical. Short, plain sentences say what happened and what to do next. Friendly, never chatty. No technical jargon, no exaggeration, no pushing.

This is the tone of the English phrase texts, on the screens shared by every Mybizz product and on the screens of Mybizz-FDA.

## Status colours

The success and pending colours are an added signal only. The status word is always written beside them, and the word and every control take the theme's text and control colour roles.
~~~~

### 2. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\usage-guide.md` > m3-custom-theme: usage guide

Lines 19 to 80. Palette, menu style, motion, window sizes, navigation layouts (D-1, D-3)

~~~~
## 2. Colours: palette and light or dark mode

The theme has eight palettes, each with a light and a dark scheme: `default`, `professional_blue`, `warm_coral`, `calm_teal`, `sophisticated_purple`, `sky_blue`, `forest_green` and `desert_rose`. The colour preset chosen in Anvil's Theme editor sets the app's starting palette and mode; there is one preset per palette and mode. A new app starts on `professional_blue` light.

An app can change them at start-up, for example from a per-client setting, and can offer them to the user:

```python
from m3._utils import m3x_theming

m3x_theming.apply_saved()                 # Once at start-up: the browser's last choice, or the preset.
m3x_theming.set_palette("calm_teal")      # One of m3x_theming.PALETTES.
m3x_theming.set_mode("dark")              # "light", "dark" or "system" (follow the device).
```

A choice made with `set_palette` or `set_mode` is remembered in the browser and wins over the preset. `get_palette()`, `get_mode()` and `is_dark()` read the current state.

## 3. Menu style

One setting chooses the look of every menu in the app (button, icon button, avatar and dropdown menus):

```python
m3x_theming.set_menu_style("standard")    # "baseline" (default), "standard" or "vibrant".
```

`baseline` is the classic M3 menu. `standard` and `vibrant` are the M3 Expressive menus. A `MenuItem` with `selected=True` shows as the current choice; a DropdownMenu marks its current value by itself. See `docs/components/Menu.md`.

## 4. Motion

Components move with the M3 Expressive springs. One setting chooses the motion scheme for the whole app:

```python
from m3._utils import m3x_motion

m3x_motion.set_scheme("standard")         # "expressive" (default, lively) or "standard" (calm).
```

When the device asks for reduced motion, the theme removes its motion. `m3x_motion.animate(node, keyframes, "spatial-fast")` runs an app's own animation with the same springs. See `docs/components/Motion.md`.

## 5. Window sizes and adaptive layouts

M3 adapts to the window's width in five size classes: compact (under 600 px), medium (600 to 839), expanded (840 to 1199), large (1200 to 1599) and extra-large (1600 and wider).

```python
from m3._utils import m3x_adaptive

m3x_adaptive.width_class()                 # "compact", "medium", "expanded", "large" or "extra_large".
m3x_adaptive.on_change(lambda name: ...)   # Called when the window moves to another class.
```

`PaneLayout` gives the M3 list-detail and supporting-pane layouts, which show one pane at a time on narrow windows and two side by side from 840 px. See `docs/components/PaneLayout.md`.

## 6. Navigation layouts

The two layouts are Anvil's own, with additions:

| Layout | Additions |
|---|---|
| `NavigationRailLayout` | `rail_style="expressive"`: the M3 Expressive rail, 96 px wide with a menu button that expands it to 220 px with full labels. `rail_expanded` sets its state; `rail_adaptive=True` expands it by itself on windows 1200 px and wider. See `docs/components/NavigationRail.md`. |
| `NavigationDrawerLayout` | Unchanged. |

Both layouts hold a side sheet, checked against the M3 specification (`docs/components/SideSheet.md`).

~~~~

### 3. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\usage-guide.md` > 7. Components

Lines 81 to 127. What the theme adds to its components

~~~~
## 7. Components

Every component sits in the Anvil toolbox and can be created in code from `m3.components`:

```python
import m3.components as m3

button = m3.Button(text="Save", size="medium", shape="square")
```

Components from Anvil's theme, with M3 Expressive additions where M3 adds them:

| Component | Additions | Specification |
|---|---|---|
| Button | `size` (xsmall to xlarge), `shape` (round or square), `toggle`, `selected` | `Button.md` |
| IconButton, ToggleIconButton | `size`, `button_width` (narrow, default, wide), `shape` | `IconButton.md` |
| Slider | `size` (small to xlarge) | `Slider.md` |
| LinearProgressIndicator, CircularProgressIndicator | `wavy` | `WavyProgress.md` |
| MenuItem | `selected` | `Menu.md` |
| Card, InteractiveCard | Checked against M3; enabled by default | `Card.md` |
| Avatar, AvatarMenu, ButtonMenu, IconButtonMenu, Checkbox, RadioButton, RadioGroupPanel, Switch, TextBox, TextArea, DropdownMenu, FileLoader, Heading, Text, Link, Divider, NavigationLink, SidesheetContent, CardContentContainer | Unchanged | Anvil's documentation |

Components added by this theme:

| Component | What it is | Specification |
|---|---|---|
| Badge | A small dot, or a count, marking new or unread items | `Badge.md` |
| BottomSheet | A panel that slides up from the bottom, modal or standard | `BottomSheet.md` |
| ButtonGroup | Connected or standard groups of buttons, single or multiple choice | `ButtonGroup.md` |
| Carousel | A row of pictures in five M3 layouts; `images` takes asset paths | `Carousel.md` |
| Chip | Assist, filter, input and suggestion chips | `Chip.md` |
| DatePicker | A date field: typed, or chosen in a calendar dialog | `DatePicker.md` |
| Dialog | Basic and full-screen dialogs | `Dialog.md` |
| FabMenu | A floating action button that opens a stack of actions | `FabMenu.md` |
| FloatingActionButton | The main action on a screen; an extended FAB also shows a label | `FloatingActionButton.md` |
| ListItem | One row of a list: headline, supporting text, and leading and trailing elements | `ListItem.md` |
| LoadingIndicator | The M3 Expressive shape-changing loading indicator, plain or contained | `LoadingIndicator.md` |
| NavigationBar | The bottom navigation bar | `NavigationBar.md` |
| PaneLayout | List-detail and supporting-pane layouts | `PaneLayout.md` |
| RichTooltip | A tooltip with a heading, text and an action (Python object) | `RichTooltip.md` |
| SearchBar | A search bar with a suggestion view | `SearchBar.md` |
| Snackbar | A brief message at the bottom of the screen (Python object) | `Snackbar.md` |
| SplitButton | A main action joined to a menu of related actions | `SplitButton.md` |
| Tabs | Primary and secondary tabs | `Tabs.md` |
| TimePicker | A time field: typed, or chosen on a clock dial in a dialog | `TimePicker.md` |
| Toolbar | Floating and docked toolbars | `Toolbar.md` |
| TopAppBar | Small (title can be centred), medium flexible and large flexible top app bars | `TopAppBar.md` |
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-architecture-reference.md` > Mybizz-FDA — Architecture Reference

Lines 226 to 241. Navigation of the team app and sign-in routing

~~~~
## 9. Navigation

- Team members use the `m3` `NavigationRailLayout` on wide screens and `NavigationDrawerLayout` on narrow screens, with `NavigationLink` items: Action queue (home), Inbox, Contacts, Bookings, Follow-ups, Knowledge, Dashboard, Settings.
- Every page carries the Mybizz always-available controls (f-006).
- Customers never see the team app. They see the web form and chat bubble on the client's website (section 11) and the instance's public pages: Privacy Policy, Terms, booking (`/book`, `/book/{team member}`), manage-booking and holding pages.

---

## 10. Startup and Authentication Routing

- The startup form, `auth.LoginForm`, applies the saved palette and mode, then routes: no signed-in user → sign-in; signed-in user with setup incomplete → setup wizard (Owner only; other roles see a "setup in progress" page); otherwise → action queue.
- Anvil Users service: email and password, two-factor authentication required for every team member, the Owner on FIDO2 ([[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md)).
- New sign-ups are off; users are created by Mgmt (the Owner) or by the Owner or a Manager (other team members, f-001 rule 16).

---

~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\custom-component-register.md` > Custom component register: app1

Lines 11 to 18. The custom components allowed

~~~~
The custom components the application may hold (UI Standards section 3, items 5, 7 and 8). Each is an Anvil form under `client_code/components`, and its screen requirement is in the named feature.

| Component | Used by | Built from | Feature |
|---|---|---|---|
| `components.TooltipSwitch` | The app bar of `layouts.AdminLayout` | Theme components | f-006 |
| `components.HelpMenu` | Every layout's app bar | Theme components | f-006 |
| `components.VideoPlayer` | `components.HelpMenu` and the help page | Theme `Dialog` and `Button`, and one hidden widget around the browser's `video` element with a `track`, which the theme does not provide | f-006 |
| `components.AssistButton` | Every form that offers an AI assist | Theme components | f-022 |
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1510 to 1519. Roles for the layouts, f-006 components and ThemeTab

~~~~
  layouts.AdminLayout: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
  layouts.CustomerLayout: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  layouts.BlankLayout: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  layouts.ErrorLayout: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  components.TooltipSwitch: {Owner: own, Manager: own, Admin: own, Staff: own, Customer: none, SignedOut: none}
  components.HelpMenu: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  components.VideoPlayer: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  components.AssistButton: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: none, SignedOut: none}
  settings.BusinessProfileTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  settings.ThemeTab: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Enquiry to booking

Lines 28 to 28. UF-10, cited for BlankLayout

~~~~
| UF-10 Send an enquiry (CF-1) | Visitor | Web form, email, webchat, voice, WhatsApp or SMS (27, 29 to 33) | A stored message, a contact and a lead |
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Enquiry to booking

Lines 33 to 33. UF-15, cited by f-010-2

~~~~
| UF-15 Follow up | System | A lead with no booking is followed up by the set timetable (28) | A follow-up sent or waiting for approval |
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Day to day

Lines 44 to 44. UF-24

~~~~
| UF-24 Get help | Team | Tooltips, help videos, Help button (03, 04, 35) | A ticket raised or the answer found |
~~~~

### 10. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 2. Server functions

Lines 85 to 85. get_public_header, cited by f-010-17

~~~~
| `get_public_header` | Anyone | — | `business_name`, `logo`, `business_logo`, `contact_email`, `phone`, `address` | — |
~~~~

### 11. `C:\dev\project-library-global\shared-features\shared-f-026\specification.md` > 2. Server functions

Lines 79 to 79. get_published_policies, cited by f-010-31

~~~~
| `get_published_policies`, `get_policy_page` | Anyone | Slug | Policy HTML | `not_found` |
~~~~
