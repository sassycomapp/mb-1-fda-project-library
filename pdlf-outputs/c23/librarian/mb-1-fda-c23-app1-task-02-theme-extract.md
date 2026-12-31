---
title: "mb-1-fda-c23-app1-task-02-theme-extract"
doc-id: "mb-63d7a391"
updated: "2027-01-01"
type: record
aliases: ["mb-63d7a391"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 02: every component of the theme, and the properties of those LoginForm uses or is compared with

## Passages

### 1. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\usage-guide.md` > 7. Components

Lines 93 to 139. Section 7, every component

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

### 2. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Button`

Lines 138 to 149. Button: appearance, text, size

~~~~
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
~~~~

### 3. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Button`

Lines 166 to 166. Button: tooltip

~~~~
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
~~~~

### 4. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Card`

Lines 228 to 234. Card: appearance

~~~~
| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `align` | enum | left, center, right, full | left |  | The position of this component in the available space. |
| `appearance` | enum | elevated, filled, outlined | elevated |  | A predefined style for this component. |
~~~~

### 5. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Card.CardContentContainer`

Lines 241 to 249. CardContentContainer

~~~~
## `m3._Components.Card.CardContentContainer`

Specification: this file.

Events: `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `margin` | margin |  | 16, 16, 16, 16 |  | The margin (pixels) of this component |
~~~~

### 6. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Heading`

Lines 518 to 521. Heading: style and scale

~~~~
| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `style` | enum | display, headline, title | headline |  | Role of the heading component: display, headline or title |
| `scale` | enum | small, medium, large | medium |  | Size of the heading component |
~~~~

### 7. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.LoadingIndicator`

Lines 686 to 690. LoadingIndicator: label default is Loading

~~~~

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `contained` | boolean |  | False |  | If True, the shape sits in a round coloured container, for use on top of other content. |
| `label` | string |  | Loading |  | The name of the indicator for screen readers. |
~~~~

### 8. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Text`

Lines 941 to 969. Text, every property: none for a live status message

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
~~~~

### 9. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.TextInput.TextBox`

Lines 1016 to 1029. TextBox: events, type, hide_text, label, supporting_text

~~~~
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
~~~~

### 10. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.TextInput.TextBox`

Lines 1033 to 1034. TextBox: appearance

~~~~
| `appearance` | enum | filled, outlined | filled |  | A predefined style for this component. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
~~~~

### 11. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.TextInput.TextBox`

Lines 1048 to 1052. TextBox: enabled, error, tooltip

~~~~
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
| `error` | boolean |  | False |  | If True, this component is in an error state. |
| `margin` | margin |  |  |  | The margin (pixels) of this component. |
| `background_color` | color |  |  |  | The colour of the background of this component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
~~~~

### 12. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\Snackbar.md` > 1. What it is

Lines 5 to 7. Snackbar leaves by itself

~~~~
## 1. What it is

A Snackbar is a brief message at the bottom of the screen about something the app has done, such as "Message sent". It can offer one action, such as "Undo", and a close button. It leaves the screen by itself after a set time.
~~~~
