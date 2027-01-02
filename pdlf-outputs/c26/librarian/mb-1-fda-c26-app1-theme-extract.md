---
title: "mb-1-fda-c26-app1-theme-extract"
doc-id: "mb-47d8351d"
updated: "2027-01-02"
type: record
aliases: ["mb-47d8351d"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: theme usage of m3-custom-theme, sections 5 to 7 of usage-guide.md and the roles (the component list DC-16 is checked against)

## Passages

### 1. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\usage-guide.md` > m3-custom-theme: usage guide

Lines 57 to 183. Window sizes, layouts, every component, status colours, widths, other roles

~~~~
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
| `NavigationDrawerLayout` | `menu_label`; see below. |

Both layouts hold a side sheet, checked against the M3 specification (`docs/components/SideSheet.md`).

Both layouts show their top app bar, with its title and links slots, at every window width. On wide windows the bar stands beside the drawer or rail, and the content begins below it. Its menu button shows only where the drawer or rail is collapsed:

| Layout | Menu button shows |
|---|---|
| `NavigationDrawerLayout` | On windows narrower than 980 px |
| `NavigationRailLayout`, `navigation_rail_collapse_to` is `modal_navigation_drawer` | On windows narrower than 600 px |
| `NavigationRailLayout`, `navigation_rail_collapse_to` is `bottom_app_bar` | Never; on a phone the navigation stands at the bottom |

- A bar with no menu button and nothing in its two slots takes no room.
- A layout with an empty navigation slot shows no drawer, no rail and no menu button, and its content has the whole width.
- While the drawer lies over the page, Tab stays inside it. Escape, or a click on one of its links, closes it.
- `menu_label` names the menu button for screen readers, and on `NavigationRailLayout` `expand_label` and `collapse_label` name the rail's own button. An application in several languages sets all of them.
- Navigation labels and menu rows wrap and are never cut. Long words are divided by the rules of the language in the page's `lang` attribute, so the application sets `lang`.

**Names of icon-only buttons:** `IconButton`, `ToggleIconButton`, `IconButtonMenu` and `AvatarMenu` take a `label`, the name that screen readers speak. It is set on every one of them, and it stays when tooltips are off.

**Name of a switch:** `Switch` takes a `label`, the name that screen readers speak. It is set on every switch, also where a word stands beside it.

**Language of the theme's own texts:** `DatePicker` and the close button of a full-screen `Dialog` write their texts in the language of the page's `lang` attribute: `en`, `fr`, `de`, `es` or `it`. Any other language gives English. The application sets `lang` before it opens a form that holds one of them. `TimePicker` takes the texts of its field example, Cancel and OK from the same place; its other texts are English.

**Menus and the keyboard:** the arrow keys, Home and End move the focus through the rows that are shown and enabled; Enter or Space chooses a row; Escape and Tab close the menu and give the focus back to its button. A row added in code names the menu's slot: `menu.add_component(row, slot="anvil-m3-buttonMenu-slot")`, and for the other two menus `anvil-m3-iconButtonMenu-slot` and `anvil-m3-avatarMenu-slot`. Without the slot the row does not stand in the menu.

**Tooltips:** a tooltip stays while the pointer is on it, and Escape hides it. `RichTooltip` also opens by a long press on a touch screen, and Tab moves from the component to its action.

**Touch area:** `Switch` has a touch area of 48 px in height. `Button` and the icon buttons have a touch area of at least 48 px, also where they are drawn smaller. Their outer margins leave room for it and are not set to 0.

**Icons:** an `icon` property takes `mi:` and the name of the icon in Google's Material Symbols, in lower case with underscores, for example `mi:person`, `mi:add` or `mi:list`. The theme loads the outlined Material Symbols. Their names are listed at fonts.google.com/icons.

## 7. Components

Every component sits in the Anvil toolbox and can be created in code from `m3.components`:

```python
import m3.components as m3

button = m3.Button(text="Save", size="medium", shape="square")
```

Components from Anvil's theme, with M3 Expressive additions where M3 adds them:

| Component | Additions | Specification |
|---|---|---|
| Button | `size` (xsmall to xlarge), `shape` (round or square), `toggle`, `selected`, `sample` (only shown: no click, no focus, no tooltip) | `Button.md` |
| IconButton, ToggleIconButton | `label`, `size`, `button_width` (narrow, default, wide), `shape` | `IconButton.md` |
| Slider | `size` (small to xlarge) | `Slider.md` |
| LinearProgressIndicator, CircularProgressIndicator | `wavy` | `WavyProgress.md` |
| MenuItem | `selected`, `keep_open` (a click on the row leaves the menu open) | `Menu.md` |
| Card | `palette` (the colours of one palette, on this card only) | `Card.md` |
| InteractiveCard | Enabled by default; Tab reaches it, and Enter or Space clicks it | `Card.md` |
| Switch | `label` | Section 6 |
| Text | `live` (screen readers speak the text when it appears or changes: for messages and results) | This table |
| Link | `sample`, as on Button | This table |
| AvatarMenu, IconButtonMenu | `label` | Section 6 |
| Avatar, ButtonMenu, Checkbox, RadioButton, RadioGroupPanel, TextBox, TextArea, DropdownMenu, FileLoader, Heading, Divider, NavigationLink, SidesheetContent, CardContentContainer | Unchanged | Anvil's documentation |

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

## 8. Design tokens

All colours, type sizes, shapes, elevations, state layers, motion and spacing come from CSS variables named `--m3x-*`, defined in `theme/assets/m3x/tokens.css` and taken from Google's Jetpack Compose Material 3 token files. A Role or custom CSS in an app uses the same variables, so it follows the palette and the light or dark mode. The demo form (`Form1` in the theme app) shows every token.

## 9. Versions

The theme has one version, on its `master` branch. Every change to the theme is released there, so an app that depends on `master` always has the current theme.

## Status colours and page widths

- **Status colours:** `theme:status-success` and `theme:status-pending`, the same in every palette. A failure uses the theme's error colour. A status is never shown by colour alone.
- **Page widths:** set on the screen's outermost `ColumnPanel` as its role: `width-sign-in` (400px), `width-list` (1200px), `width-dashboard` (1200px), `width-editor` (900px), `width-public` (900px), `width-settings` (1000px), `width-onboarding` (600px), `width-grid-card` (320px), `width-modal-form` (480px), `width-modal-detail` (640px).
- **A wider dialog:** a `Dialog` that holds a `ColumnPanel` with the role `width-modal-detail` is up to 640px wide; every other basic `Dialog` is up to 560px wide.

## Other roles

| Role | On | What it does |
|---|---|---|
| `app-bar-label` | `Text` | Hides the word on windows narrower than 600 px |
| `footer-links` | `FlowPanel` | Gives each `Link` in it a touch area of at least 44 px, 8 px apart |
| `items-wrap` | `RepeatingPanel` | Lays its items side by side, 16 px apart, on as many lines as they need |
| `palette-swatch` | `ColumnPanel` | A 48 px band with the Primary, Primary Container, Secondary and Tertiary colours of the palette around it |
~~~~
