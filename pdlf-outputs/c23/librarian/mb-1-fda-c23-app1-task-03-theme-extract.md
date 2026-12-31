---
title: "mb-1-fda-c23-app1-task-03-theme-extract"
doc-id: "mb-22905d99"
updated: "2027-01-01"
type: record
aliases: ["mb-22905d99"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 03: the theme components VaultForm uses, and the list of all components

## Passages

### 1. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Button`

Lines 134 to 166. Button

~~~~
## `m3._Components.Button`

Specification: `Button.md`.

Events: `click`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `align` | enum | left, center, right, full | left |  | The position of this component in the available space. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `appearance` | enum | filled, elevated, tonal, outlined, text | filled |  | A predefined style for this component. |
| `text` | string |  |  |  | The text displayed on this component. |
| `size` | enum | standard, xsmall, small, medium, large, xlarge | standard |  | m3x: standard (the base button), or an M3 Expressive size: xsmall (32 px), small (40 px), medium (56 px), large (96 px) or xlarge (136 px). |
| `shape` | enum | round, square | round |  | m3x: round (fully rounded ends) or square (rounded corners). |
| `toggle` | boolean |  | False |  | m3x: If True, the button is a toggle button: a click switches selected, and the colours and shape change when selected. |
| `selected` | boolean |  | False |  | m3x: If True, a toggle button is shown as selected. |
| `text_color` | color |  |  |  | The colour of the text on the component. |
| `font_family` | string |  |  |  | The font family to use for this component. |
| `font_size` | number |  |  |  | The font size of the text displayed on this component. |
| `underline` | boolean |  | False |  | If True, this component’s text will be underlined. |
| `italic` | boolean |  | False |  | If True, this component’s text will be italic. |
| `bold` | boolean |  | True |  | If True, this component’s text will be bold. |
| `icon` | icon |  |  |  | The icon to display on this component. |
| `icon_color` | color |  |  |  | The colour of the icon displayed on this component. |
| `icon_size` | number |  |  |  | The size (pixels) of the icon displayed on this component. |
| `icon_align` | enum | left, right | left |  | The position of the icon on this component. |
| `spacing` | spacing |  |  |  | The margin and padding (pixels) of the component. |
| `background_color` | color |  |  |  | The colour of the background of this component. |
| `border` | string |  |  |  | The border of this component. Can take any valid CSS border value. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
~~~~

### 2. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > m3-custom-theme: component inventory

Lines 222 to 249. Card and CardContentContainer

~~~~
## `m3._Components.Card`

Specification: `Card.md`.

Events: `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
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

## `m3._Components.Card.CardContentContainer`

Specification: this file.

Events: `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `margin` | margin |  | 16, 16, 16, 16 |  | The margin (pixels) of this component |
~~~~

### 3. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Dialog`

Lines 358 to 373. Dialog

~~~~
## `m3._Components.Dialog`

Specification: `Dialog.md`.

Events: `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `headline` | string |  |  |  | The headline (title) of the Dialog. |
| `supporting_text` | string |  |  |  | The supporting text below the headline. |
| `icon` | icon |  |  |  | An icon shown above the headline. Basic dialogs only. |
| `full_screen` | boolean |  | False |  | If True, the Dialog fills the whole screen, with a close button and the actions in a top bar. |
| `dismissible` | boolean |  | True |  | If True, the user can dismiss the Dialog by clicking outside it or pressing Escape. show() then returns None. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
~~~~

### 4. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Heading`

Lines 512 to 540. Heading

~~~~
## `m3._Components.Heading`

Specification: this file.

Events: `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `style` | enum | display, headline, title | headline |  | Role of the heading component: display, headline or title |
| `scale` | enum | small, medium, large | medium |  | Size of the heading component |
| `font_size` | number |  |  |  | The font size of the text displayed on this component. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `font_family` | string |  |  |  | The font family to use for this component. |
| `bold` | boolean |  | False |  | If True, this component’s text will be bold. |
| `italic` | boolean |  | False |  | If True, this component’s text will be italic. |
| `text` | string |  |  |  | The text displayed on this component. |
| `underline` | boolean |  | False |  | If True, this component’s text will be underlined. |
| `visible` | boolean |  | True |  | If True |
| `icon` | icon |  |  |  | The icon to display on this component. |
| `text_color` | color |  |  |  | The colour of the text on the component. |
| `background_color` | color |  |  |  | The background colour of this component. |
| `border` | string |  |  |  | The border of this component. Can take any valid CSS border value. |
| `align` | enum | left, center, right, justify | left |  | The position of this component in the available space. |
| `icon_size` | number |  |  |  | The size (pixels) of the icon displayed on this component. |
| `icon_color` | color |  |  |  | The colour of the icon displayed on this component. |
| `spacing` | spacing |  |  |  | The margin and padding (pixels) of the component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `line_height` | string |  |  |  | The line height of the component |
~~~~

### 5. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.IconButtonMenu`

Lines 566 to 588. IconButtonMenu

~~~~
## `m3._Components.IconButtonMenu`

Specification: this file.

Events: `click`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `menu_border` | string |  |  |  | The border of the menu. Can take any valid CSS border value. |
| `menu_background_color` | color |  |  |  | The color of the background of the menu. |
| `appearance` | enum | standard, filled, tonal, outlined | standard |  | A predefined style for this component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
| `button_border` | string |  |  |  | The border of the IconButton. Can take any valid CSS border value. |
| `button_background_color` | color |  |  |  | Color of the background of the IconButton. |
| `icon` | icon |  | mi:star |  | The icon to display on the IconButton. |
| `icon_color` | color |  |  |  | The color of the icon displayed on the IconButton. |
| `margin` | margin |  |  |  | The margin (pixels) of the button. |
| `align` | enum | left, center, right | left |  | The position of this component in the available space. |
| `role` | string |  |  |  |  |
| `menu_items` | object |  |  |  | A list of components to be added to the menu |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
~~~~

### 6. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.MenuItem`

Lines 696 to 726. MenuItem

~~~~
## `m3._Components.MenuItem`

Specification: this file.

Events: `click`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `selected` | boolean |  | False |  | m3x: If True, the item is shown as selected, for example the current choice. Its colours follow the app menu style (m3x_theming.set_menu_style). |
| `leading_icon` | icon |  |  |  | The leading icon to display on this component. |
| `text` | string |  |  |  | The main text displayed on this component |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `trailing_icon` | icon |  |  |  | The trailing icon to display on this component. |
| `trailing_text` | string |  |  |  | The text to be displayed on the right side of the component. Will be to the left of the trailing icon if both exist. |
| `add_icon_space` | boolean |  | False |  | If True, add a space where the leading_icon would be so that this MenuItem is aligned with MenuItems with leading_icons. |
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
| `bold` | boolean |  | False |  | If True, the main text will be bold. |
| `font_family` | string |  |  |  | The font family to use for the main text. |
| `font_size` | number |  |  |  | The font size of the text displayed on this component. |
| `text_color` | color |  |  |  | The colour of the text on the component. |
| `italic` | boolean |  | False |  | If True, the main text will be italic. |
| `underline` | boolean |  | False |  | If True, the main text will be underlined. |
| `background_color` | color |  |  |  | The colour of the background of this component. |
| `visible` | boolean |  | True |  | If True, this component will be displayed |
| `leading_icon_size` | number |  |  |  | The size (pixels) of the leading icon displayed on this component |
| `trailing_icon_size` | number |  |  |  | The size (pixels) of the trailing icon displayed on this component |
| `leading_icon_color` | color |  |  |  | The colour of the leading icon displayed on this component |
| `trailing_icon_color` | color |  |  |  | The colour of the trailing icon displayed on this component |
| `role` | string |  |  |  | A style for this component defined in CSS and added to Roles. |
| `spacing` | spacing |  |  |  | The margin and padding (pixels) of the component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
~~~~

### 7. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > m3-custom-theme: component inventory

Lines 941 to 1056. Text, TextArea, TextBox

~~~~
## `m3._Components.Text`

Specification: this file.

Events: `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `style` | enum | body, label | body |  | Role of the text component: body or label |
| `scale` | enum | small, medium, large | medium |  | Size of the text component |
| `align` | enum | left, center, right, justify | left |  | The position of this component in the available space. |
| `background_color` | color |  |  |  | The background colour of this component. |
| `bold` | boolean |  | False |  | If True, this component’s text will be bold. |
| `border` | string |  |  |  | The border of this component. Can take any valid CSS border value. |
| `font_family` | string |  |  |  | The font family to use for this component. |
| `font_size` | number |  |  |  | The font size of the text displayed on this component. |
| `text_color` | color |  |  |  | The colour of the text on the component. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles |
| `icon` | icon |  |  |  | The icon to display on this component. |
| `italic` | boolean |  | False |  | If True, this component’s text will be italic. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `text` | string |  |  |  | The text displayed on this component. |
| `underline` | boolean |  | False |  | If True, this component’s text will be underlined. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `icon_size` | number |  |  |  | The size (pixels) of the icon displayed on this component. |
| `icon_color` | color |  |  |  | The colour of the icon displayed on this component. |
| `spacing` | spacing |  |  |  | The margin and padding (pixels) of the component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `line_height` | string |  |  |  | The line height of the component |

## `m3._Components.TextInput.TextArea`

Specification: this file.

Events: `change`, `show`, `hide`, `focus`, `lost_focus`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `text` | string |  | None | yes | The input text displayed on this component |
| `height` | number |  |  |  | The initial height of this TextArea |
| `label` | string |  |  |  | The label text of the component. |
| `placeholder` | string |  |  |  | The text to be displayed when the component is empty. |
| `supporting_text` | string |  |  |  | The supporting text displayed underneath this component |
| `character_limit` | number |  | 0 |  | The max number of characters a user can enter into this component. The limit is displayed below the component. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles |
| `align` | enum | left, center, right | left |  | The position of this component in the available space. |
| `appearance` | enum | filled, outlined | filled |  | A predefined style for this component. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `label_color` | color |  |  |  | The colour of the label text on the component. |
| `label_bold` | boolean |  | False |  | If True, the label text will be bold. |
| `label_italic` | boolean |  | False |  | If True, the label text will be italic. |
| `label_underline` | boolean |  | False |  | If True, the label text will be underlined. |
| `label_font_size` | number |  |  |  | The font size of the label text on this component. |
| `label_font_family` | string |  |  |  | The font family to use for the label on this component. |
| `display_bold` | boolean |  | False |  | If True, the input and placeholder text will be bold. |
| `display_italic` | boolean |  | False |  | If True, the input and placeholder text will be italic. |
| `display_underline` | boolean |  | False |  | If True, the input and placeholder text will be underlined. |
| `display_font_family` | string |  |  |  | The font family to use for the input and placeholder text. |
| `display_text_color` | color |  |  |  | The colour of the input text displayed on this component. |
| `display_font_size` | number |  |  |  | The font size of the input and placeholder text. |
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
| `error` | boolean |  | False |  | If True, this component is in an error state. |
| `margin` | margin |  |  |  | The margin (pixels) of this component. |
| `background_color` | color |  |  |  | The colour of the background of this component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `border_color` | color |  |  |  | The colour of the border of this component. |
| `subcontent_color` | color |  |  |  | The colour of the supporting text and the character limit underneath this component. |
| `subcontent_font_family` | string |  |  |  | The font family of the supporting text and the character limit displayed underneath this component. |
| `subcontent_font_size` | number |  |  |  | The font size of the supporting text and character limit displayed underneath this component. |

## `m3._Components.TextInput.TextBox`

Specification: this file.

Events: `trailing_icon_click`, `pressed_enter`, `change`, `show`, `hide`, `focus`, `lost_focus`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `text` | string |  | None | yes | The text displayed on this component. |
| `leading_icon` | icon |  | None |  | The leading icon to display on this component. |
| `trailing_icon` | icon |  | None |  | The trailing icon to display on this component. |
| `type` | enum | text, number, email, tel, url | text |  | The type of data that the user can enter into this box. |
| `hide_text` | boolean |  | False |  | If True, display stars instead of text when the user types input into this component. |
| `leading_icon_color` | color |  |  |  | The colour of the leading icon. |
| `trailing_icon_color` | color |  |  |  | The colour of the trailing icon. |
| `label` | string |  |  |  | The label text of the component. |
| `placeholder` | string |  |  |  | The text to be displayed when the component is empty. |
| `supporting_text` | string |  |  |  | The supporting text displayed underneath this component |
| `character_limit` | number |  | 0 |  | The max number of characters a user can enter into this component. The limit is displayed below the component. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles |
| `align` | enum | left, center, right | left |  | The position of this component in the available space. |
| `appearance` | enum | filled, outlined | filled |  | A predefined style for this component. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `label_color` | color |  |  |  | The colour of the label text on the component. |
| `label_bold` | boolean |  | False |  | If True, the label text will be bold. |
| `label_italic` | boolean |  | False |  | If True, the label text will be italic. |
| `label_underline` | boolean |  | False |  | If True, the label text will be underlined. |
| `label_font_size` | number |  |  |  | The font size of the label text on this component. |
| `label_font_family` | string |  |  |  | The font family to use for the label on this component. |
| `display_bold` | boolean |  | False |  | If True, the input and placeholder text will be bold. |
| `display_italic` | boolean |  | False |  | If True, the input and placeholder text will be italic. |
| `display_underline` | boolean |  | False |  | If True, the input and placeholder text will be underlined. |
| `display_font_family` | string |  |  |  | The font family to use for the input and placeholder text. |
| `display_text_color` | color |  |  |  | The colour of the input text displayed on this component. |
| `display_font_size` | number |  |  |  | The font size of the input and placeholder text. |
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
| `error` | boolean |  | False |  | If True, this component is in an error state. |
| `margin` | margin |  |  |  | The margin (pixels) of this component. |
| `background_color` | color |  |  |  | The colour of the background of this component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `border_color` | color |  |  |  | The colour of the border of this component. |
| `subcontent_color` | color |  |  |  | The colour of the supporting text and the character limit underneath this component. |
| `subcontent_font_family` | string |  |  |  | The font family of the supporting text and the character limit displayed underneath this component. |
| `subcontent_font_size` | number |  |  |  | The font size of the supporting text and character limit displayed underneath this component. |
~~~~

### 8. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\usage-guide.md` > m3-custom-theme: usage guide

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

### 9. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\usage-guide.md` > Status colours and page widths

Lines 149 to 152. Status colours and page widths in the theme

~~~~
## Status colours and page widths

- **Status colours:** `theme:status-success` and `theme:status-pending`, the same in every palette. A failure uses the theme's error colour. A status is never shown by colour alone.
- **Page widths:** set on the screen's outermost `ColumnPanel` as its role: `width-sign-in` (400px), `width-list` (1200px), `width-dashboard` (1200px), `width-editor` (900px), `width-public` (900px), `width-settings` (1000px), `width-onboarding` (600px), `width-grid-card` (320px), `width-modal-form` (480px), `width-modal-detail` (640px).
~~~~

### 10. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\RichTooltip.md` > 3. How it works

Lines 24 to 29. RichTooltip, used for the Watch offer and the Tabs tooltip

~~~~
## 3. How it works

- The rich tooltip is attached to any component in code with `attach(component)`. It is drawn on the page body and placed with the same positioning helper as the base theme's plain tooltip (`_utils/fui.py`), so it follows the component when the page scrolls.
- A rich tooltip that is not persistent appears 500 ms after the pointer rests on the component, or when the component gets keyboard focus, and disappears 150 ms after the pointer leaves. The pointer can move onto the tooltip, for example to reach the action, without it disappearing. The component is linked to it with `aria-describedby`.
- A persistent rich tooltip opens when the component is clicked and closes on a second click, a click elsewhere, the Escape key or the action. It is announced as a dialog.
- `detach()` removes the tooltip from the component.
~~~~

### 11. `C:\dev\project-library-global\anvil-docs\api\anvil.md` > Image Properties

Lines 2500 to 2504. alt_text of the standard Image component, for img_qr

~~~~
#### Image Properties

**alt\_text** - *string*

Textual replacement for the image used by screen readers and displayed on the page if the image can’t be loaded
~~~~

### 12. `C:\dev\dev-mb-1-fda\mb-1-fda-app1\tests\ts-config.yaml`

Lines 71 to 71. approved_components

~~~~
approved_components: [ColumnPanel, FlowPanel, LinearPanel, RepeatingPanel, DataGrid, DataRowPanel, GridPanel, Image, Spacer, Timer, Plot, RichText]
~~~~

### 13. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\custom-component-register.md` > Custom component register: app1

Lines 9 to 18. Custom components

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
