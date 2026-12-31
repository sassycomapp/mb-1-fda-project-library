---
title: "mb-1-fda-c23-app1-task-04-theme-guide-extract"
doc-id: "mb-070477bb"
updated: "2027-01-01"
type: record
aliases: ["mb-070477bb"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 04: every component of the theme by name, status colours, rich tooltip, picture alternative text, approved and custom components

## Passages

### 1. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\usage-guide.md` > m3-custom-theme: usage guide

Lines 70 to 139. Sections 6 and 7, which name every component

~~~~
## 6. Navigation layouts

The two layouts are Anvil's own, with additions:

| Layout | Additions |
|---|---|
| `NavigationRailLayout` | `rail_style="expressive"`: the M3 Expressive rail, 96 px wide with a menu button that expands it to 220 px with full labels. `rail_expanded` sets its state; `rail_adaptive=True` expands it by itself on windows 1200 px and wider. See `docs/components/NavigationRail.md`. |
| `NavigationDrawerLayout` | Unchanged. |

Both layouts hold a side sheet, checked against the M3 specification (`docs/components/SideSheet.md`).

When each layout shows its own top app bar, the bar that holds the button that opens the navigation drawer:

| Layout | Window up to | Wider windows |
|---|---|---|
| `NavigationDrawerLayout` | 980 px: the bar shows, and the drawer opens from its button | No bar; the drawer stands open at the side |
| `NavigationRailLayout`, `navigation_rail_collapse_to` is `modal_navigation_drawer` | 600 px: the bar shows, and the drawer opens from its button | No bar; the rail stands at the side |
| `NavigationRailLayout`, `navigation_rail_collapse_to` is `bottom_app_bar` | 600 px: no top app bar; the navigation stands at the bottom | No bar; the rail stands at the side |

What a page must show at every width, such as its title or the help menu, therefore never stands only in the layout's top app bar.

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

### 2. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\usage-guide.md` > Status colours and page widths

Lines 149 to 152. Status colours and page widths in the theme

~~~~
## Status colours and page widths

- **Status colours:** `theme:status-success` and `theme:status-pending`, the same in every palette. A failure uses the theme's error colour. A status is never shown by colour alone.
- **Page widths:** set on the screen's outermost `ColumnPanel` as its role: `width-sign-in` (400px), `width-list` (1200px), `width-dashboard` (1200px), `width-editor` (900px), `width-public` (900px), `width-settings` (1000px), `width-onboarding` (600px), `width-grid-card` (320px), `width-modal-form` (480px), `width-modal-detail` (640px).
~~~~

### 3. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\RichTooltip.md` > 3. How it works

Lines 24 to 29. The tooltip SettingsForm names for Tabs

~~~~
## 3. How it works

- The rich tooltip is attached to any component in code with `attach(component)`. It is drawn on the page body and placed with the same positioning helper as the base theme's plain tooltip (`_utils/fui.py`), so it follows the component when the page scrolls.
- A rich tooltip that is not persistent appears 500 ms after the pointer rests on the component, or when the component gets keyboard focus, and disappears 150 ms after the pointer leaves. The pointer can move onto the tooltip, for example to reach the action, without it disappearing. The component is linked to it with `aria-describedby`.
- A persistent rich tooltip opens when the component is clicked and closes on a second click, a click elsewhere, the Escape key or the action. It is announced as a dialog.
- `detach()` removes the tooltip from the component.
~~~~

### 4. `C:\dev\project-library-global\anvil-docs\api\anvil.md` > Image Properties

Lines 2500 to 2504. alt_text of the standard Image component

~~~~
#### Image Properties

**alt\_text** - *string*

Textual replacement for the image used by screen readers and displayed on the page if the image can’t be loaded
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-app1\tests\ts-config.yaml`

Lines 71 to 71. approved_components

~~~~
approved_components: [ColumnPanel, FlowPanel, LinearPanel, RepeatingPanel, DataGrid, DataRowPanel, GridPanel, Image, Spacer, Timer, Plot, RichText]
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\custom-component-register.md` > Custom component register: app1

Lines 9 to 18. Custom components, AssistButton among them

~~~~
# Custom component register: app1

The custom components the application may hold (UI Standards section 3, items 5, 7 and 8). Each is an Anvil form under `client_code/components`, and its screen requirement is in the named feature.

| Component | Used by | Built from | Feature |
|---|---|---|---|
| `components.TooltipSwitch` | The app bar of `layouts.AdminLayout` | Theme components | f-006 |
| `components.HelpMenu` | Every layout's app bar | Theme components | f-006 |
| `components.VideoPlayer` | `components.HelpMenu` and the help page | Theme `Dialog` and `Button`, and one hidden widget around the browser's `video` element with a `track`, which the theme does not provide | f-006 |
| `components.AssistButton` | Every form that offers an AI assist | Theme components | f-022 |
~~~~
