---
title: "mb-1-fda-c23-app1-task-06-theme-extract"
doc-id: "mb-bbe7ec48"
updated: "2027-01-01"
type: record
aliases: ["mb-bbe7ec48"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 06: the theme layouts and components of the 8 forms of f-031

## Passages

### 1. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\usage-guide.md` > m3-custom-theme: usage guide

Lines 72 to 139. Sections 6 and 7: the layouts, their side sheet and app bar, and every component with what it is for

~~~~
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

Lines 149 to 152. Status colours and page width roles

~~~~
## Status colours and page widths

- **Status colours:** `theme:status-success` and `theme:status-pending`, the same in every palette. A failure uses the theme's error colour. A status is never shown by colour alone.
- **Page widths:** set on the screen's outermost `ColumnPanel` as its role: `width-sign-in` (400px), `width-list` (1200px), `width-dashboard` (1200px), `width-editor` (900px), `width-public` (900px), `width-settings` (1000px), `width-onboarding` (600px), `width-grid-card` (320px), `width-modal-form` (480px), `width-modal-detail` (640px).
~~~~

### 3. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\RichTooltip.md` > Tooltips

Lines 24 to 45. Rich tooltip, used where a component has no tooltip property

~~~~
## 3. How it works

- The rich tooltip is attached to any component in code with `attach(component)`. It is drawn on the page body and placed with the same positioning helper as the base theme's plain tooltip (`_utils/fui.py`), so it follows the component when the page scrolls.
- A rich tooltip that is not persistent appears 500 ms after the pointer rests on the component, or when the component gets keyboard focus, and disappears 150 ms after the pointer leaves. The pointer can move onto the tooltip, for example to reach the action, without it disappearing. The component is linked to it with `aria-describedby`.
- A persistent rich tooltip opens when the component is clicked and closes on a second click, a click elsewhere, the Escape key or the action. It is announced as a dialog.
- `detach()` removes the tooltip from the component.

## 4. API

```python
m3.RichTooltip(text, subhead=None, action_text=None, on_action=None, persistent=False)
```

| Argument | Meaning |
|---|---|
| `text` | The supporting text. |
| `subhead` | An optional title above the text. |
| `action_text` | The label of an optional action button. |
| `on_action` | A function called with no arguments when the action is clicked. The tooltip then closes. |
| `persistent` | `True`: opens on click and stays until closed. `False`: appears on hover and focus. |

Methods: `attach(component)` (returns the tooltip), `detach()`, `show()`, `hide()`.
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\custom-component-register.md` > Custom component register: app1

Lines 11 to 18. The custom components allowed, with AssistButton

~~~~
The custom components the application may hold (UI Standards section 3, items 5, 7 and 8). Each is an Anvil form under `client_code/components`, and its screen requirement is in the named feature.

| Component | Used by | Built from | Feature |
|---|---|---|---|
| `components.TooltipSwitch` | The app bar of `layouts.AdminLayout` | Theme components | f-006 |
| `components.HelpMenu` | Every layout's app bar | Theme components | f-006 |
| `components.VideoPlayer` | `components.HelpMenu` and the help page | Theme `Dialog` and `Button`, and one hidden widget around the browser's `video` element with a `track`, which the theme does not provide | f-006 |
| `components.AssistButton` | Every form that offers an AI assist | Theme components | f-022 |
~~~~

### 5. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.ButtonGroup`

Lines 176 to 182. ButtonGroup

~~~~
| `items` | text[] |  | Day, Week, Month |  | The label of each button, one per line. |
| `icons` | text[] |  |  |  | Optional: one icon per button, in the same order as the items, one per line, for example mi:list. |
| `type` | enum | connected, standard | connected |  | connected: the buttons are joined into one bar, for choosing between options. standard: the buttons stand apart, for related actions. |
| `selection` | enum | none, single, multiple | single |  | none: the buttons are actions. single: exactly one button is selected. multiple: any number of buttons can be selected. |
| `selected_index` | number |  |  | yes (change) | The position of the selected button, counting from 0 (single selection; empty selects the first button). With multiple selection, the first selected button. |
| `selected_indices` | object |  |  |  | The positions of all selected buttons, as a list (multiple selection). |
| `appearance` | enum | filled, tonal, outlined | filled |  | The colours of the buttons: filled, tonal or outlined. |
~~~~

### 6. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Chip`

Lines 302 to 316. Chip

~~~~
Events: `click`, `change`, `remove`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `text` | string |  | Chip |  | The text displayed on the Chip. |
| `type` | enum | assist, filter, input, suggestion | assist |  | The kind of Chip: assist (a smart action), filter (a toggled choice), input (a piece of entered information) or suggestion (a suggested reply or search). |
| `selected` | boolean |  | False | yes (change) | If True, a filter or input Chip is selected. |
| `leading_icon` | icon |  |  |  | An icon shown before the text. |
| `elevated` | boolean |  | False |  | If True, an assist, filter or suggestion Chip is raised with a shadow instead of an outline. |
| `removable` | boolean |  | False |  | If True, the Chip shows a remove icon, which raises the remove event. Meant for input Chips. |
| `enabled` | boolean |  | True |  | If True, the Chip can be clicked. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
~~~~

### 7. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.DatePicker`

Lines 341 to 353. DatePicker

~~~~
Events: `change`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `date` | object |  |  | yes (change) | The chosen date, as a datetime.date. None when empty. |
| `label` | string |  | Date |  | The label of the field. |
| `format` | string |  | %d/%m/%Y |  | How the date is written in the field, using %d (day), %m (month number), %b (short month name), %B (month name), %Y (year) and %y (two-digit year). |
| `min_date` | object |  |  |  | The earliest date that can be chosen, as a datetime.date. None for no limit. |
| `max_date` | object |  |  |  | The latest date that can be chosen, as a datetime.date. None for no limit. |
| `week_starts_on` | enum | monday, sunday | monday |  | The first day of the week in the calendar. |
| `appearance` | enum | filled, outlined | outlined |  | The look of the field. |
| `supporting_text` | string |  |  |  | A line of help text below the field. |
| `enabled` | boolean |  | True |  | If True, the date can be changed. |
~~~~

### 8. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Dialog`

Lines 362 to 370. Dialog

~~~~
Events: `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `headline` | string |  |  |  | The headline (title) of the Dialog. |
| `supporting_text` | string |  |  |  | The supporting text below the headline. |
| `icon` | icon |  |  |  | An icon shown above the headline. Basic dialogs only. |
| `full_screen` | boolean |  | False |  | If True, the Dialog fills the whole screen, with a close button and the actions in a top bar. |
| `dismissible` | boolean |  | True |  | If True, the user can dismiss the Dialog by clicking outside it or pressing Escape. show() then returns None. |
~~~~

### 9. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.DropdownMenu`

Lines 407 to 413. DropdownMenu: items, placeholder, appearance, label

~~~~
| `items` | text[] |  |  |  | The items to display in the menu |
| `placeholder` | string |  |  |  | The text to be displayed when the selected_value is None |
| `appearance` | enum | filled, outlined | filled |  | A predefined style for this component. |
| `selected_value` | object |  |  | yes (change) | The value of the currently selected item. Can only be set at runtime. |
| `label_underline` | boolean |  | False |  | If True, the label text will be underlined |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `label` | string |  |  |  | Label text associated with the component. Usually the prompt. |
~~~~

### 10. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.InteractiveCard`

Lines 590 to 608. InteractiveCard

~~~~
## `m3._Components.InteractiveCard`

Specification: this file.

Events: `click`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `align` | enum | left, center, right, full | left |  | The position of this component in the available space. |
| `appearance` | enum | elevated, filled, outlined | elevated |  | A predefined style for this component. |
| `spacing` | spacing |  |  |  | The margin and padding (pixels) of the component. |
| `background_color` | color |  |  |  | The colour of the background of this component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `border` | string |  |  |  | The border of this component. Can take any valid CSS border value. |
| `orientation` | enum | column, row | column |  | The orientation of the content in this Card |
~~~~

### 11. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.SidesheetContent`

Lines 846 to 853. SidesheetContent

~~~~
## `m3._Components.SidesheetContent`

Specification: this file.

Events: none.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
~~~~

### 12. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.TimePicker`

Lines 1058 to 1074. TimePicker

~~~~
## `m3._Components.TimePicker`

Specification: `TimePicker.md`.

Events: `change`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `time` | object |  |  | yes (change) | The chosen time, as a datetime.time. None when empty. |
| `label` | string |  | Time |  | The label of the field. |
| `format_24h` | boolean |  | True |  | If True, the time uses the 24-hour clock (14:30). If False, the 12-hour clock with AM and PM (2:30 PM). |
| `appearance` | enum | filled, outlined | outlined |  | The look of the field. |
| `supporting_text` | string |  |  |  | A line of help text below the field. |
| `enabled` | boolean |  | True |  | If True, the time can be changed. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
~~~~

## Considered and left out

- `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md`: The property lists of Button, Checkbox, IconButton, ListItem, Switch, TextArea and TextBox, for room; section 7 of the usage guide, quoted here, names them; ask where a correction turns on a property
