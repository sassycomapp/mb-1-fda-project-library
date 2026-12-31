---
title: "mb-1-fda-c23-app1-task-05-components-extract"
doc-id: "mb-6219bcb9"
updated: "2027-01-01"
type: record
aliases: ["mb-6219bcb9"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 05: the entries of the theme inventory for the components on the 10 forms of f-016 and f-026, and for likely alternatives

## Passages

### 1. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Button`

Lines 138 to 152. Button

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
| `shape` | enum | round, square | round |  | m3x: round (fully rounded ends) or square (rounded corners). |
| `toggle` | boolean |  | False |  | m3x: If True, the button is a toggle button: a click switches selected, and the colours and shape change when selected. |
| `selected` | boolean |  | False |  | m3x: If True, a toggle button is shown as selected. |
~~~~

### 2. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Card`

Lines 226 to 239. Card

~~~~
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
~~~~

### 3. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Checkbox`

Lines 273 to 283. Checkbox

~~~~
Events: `change`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `checked` | boolean |  | False | yes (change) | Whether or not the checkbox is checked. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
| `error` | boolean |  | False |  | Whether or not the checkbox is in an error state. |
| `text` | string |  |  |  | The text displayed on this component. |
| `allow_indeterminate` | boolean |  | False |  | Support an indeterminate state. The indeterminate state can only be set in code by setting checked=None. |
~~~~

### 4. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Chip`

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

### 5. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.DatePicker`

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

### 6. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Dialog`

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

### 7. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.DropdownMenu`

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

### 8. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.DropdownMenu`

Lines 429 to 433. DropdownMenu: error, icon, tooltip, supporting text

~~~~
| `error` | boolean |  | False |  | If True, this component is in an error state. |
| `icon` | icon |  |  |  | The leading icon to display on this component. |
| `icon_color` | color |  |  |  | The colour of the leading icon |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component |
| `supporting_text` | string |  |  |  | The supporting text displayed underneath this component |
~~~~

### 9. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.FileLoader`

Lines 463 to 476. FileLoader

~~~~
Events: `change`, `focus`, `lost_focus`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `file` | object |  |  |  | The currently selected file (or the first, if multiple files are selected). This is a Media object. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `file_types` | string |  |  |  | Specify what type of file to upload. Can accept a MIME type (eg "image/png" or "image/*"), an extension (eg ".png") or a comma-separated set of them (eg ".png,.jpg,.jpeg") |
| `files` | object |  |  |  | A list of currently selected files. Each file is a Media object. |
| `multiple` | boolean |  | False |  | If True, this FileLoader can load multiple files at the same time |
| `show_state` | boolean |  | False |  | If True, display a message indicating the number of selected files. |
| `text` | string |  | File upload |  | The text displayed on this component. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `icon` | icon |  | mi:file_upload |  |  |
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
~~~~

### 10. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.IconButton`

Lines 546 to 556. IconButton

~~~~
Events: `click`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `appearance` | enum | standard, filled, tonal, outlined | standard |  | A predefined style for this component. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `size` | enum | standard, xsmall, small, medium, large, xlarge | standard |  | m3x: standard (the base icon button), or an M3 Expressive size: xsmall (32 px), small (40 px), medium (56 px), large (96 px) or xlarge (136 px). |
| `button_width` | enum | narrow, default, wide | default |  | m3x: narrow, default or wide: the space beside the icon, for Expressive sizes. |
| `shape` | enum | round, square | round |  | m3x: round (a circle or pill) or square (rounded corners). A selected ToggleIconButton switches to the other shape. |
| `icon` | icon |  | mi:star |  | Icon to display on button |
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
~~~~

### 11. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.LinearProgressIndicator`

Lines 616 to 622. LinearProgressIndicator

~~~~
| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `type` | enum | determinate, indeterminate | indeterminate |  | Display a determinate or indeterminate progress indicator. Use determinate to set the progress with the progress property. Use indeterminate to express an unspecified amount of wait time. |
| `progress` | number |  | 0 |  | The percentage of progress for the determinate type indicator. This property is irrelevant for the indeterminate type. |
~~~~

### 12. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.ListItem`

Lines 660 to 675. ListItem

~~~~
Events: `click`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `headline` | string |  | List item |  | The main text of the item. |
| `supporting_text` | string |  |  |  | A second line of text below the headline. |
| `overline` | string |  |  |  | A small line of text above the headline. |
| `three_line` | boolean |  | False |  | If True, the supporting text may take two lines and the item is 88 px high. |
| `leading_icon` | icon |  |  |  | An icon at the start of the item. |
| `leading_avatar_text` | string |  |  |  | Text (usually initials) shown in a round avatar at the start of the item. |
| `leading_image` | uri |  |  |  | An image shown at the start of the item. |
| `trailing_text` | string |  |  |  | A short text at the end of the item, such as a time or a count. |
| `trailing_icon` | icon |  |  |  | An icon at the end of the item. |
| `clickable` | boolean |  | False |  | If True, the item reacts to the mouse and keyboard and raises the click event. |
| `selected` | boolean |  | False |  | If True, the item is shown as selected. |
| `enabled` | boolean |  | True |  | If True, a clickable item can be clicked. |
~~~~

### 13. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.SearchBar`

Lines 833 to 842. SearchBar

~~~~
Events: `search`, `change`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `text` | string |  |  | yes (change) | The text in the search bar. |
| `placeholder` | string |  | Search |  | The text shown in the empty search bar. |
| `suggestions` | text[] |  |  |  | Suggestions shown below the bar while the user types, one per line. The list shows the suggestions that contain the typed text. |
| `max_suggestions` | number |  | 8 |  | The largest number of suggestions shown at once. |
| `enabled` | boolean |  | True |  | If True, the user can type in the search bar. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
~~~~

### 14. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Switch`

Lines 904 to 909. Switch

~~~~
Events: `change`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `selected_icon` | icon |  |  |  | Optional icon to appear on the Switch when toggled on. |
| `selected` | boolean |  | False | yes (change) | If True, this component is toggled on. |
~~~~

### 15. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Tabs`

Lines 928 to 936. Tabs

~~~~
Events: `change`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `items` | text[] |  | Tab 1, Tab 2, Tab 3 |  | The label of each tab, one per line. |
| `icons` | text[] |  |  |  | Optional: one icon per tab, in the same order as the items, one per line, for example mi:home. Leave empty for tabs without icons. |
| `selected_index` | number |  | 0 | yes (change) | The position of the selected tab, counting from 0. |
| `type` | enum | primary, secondary | primary |  | primary tabs sit at the top of a page and switch its main views. secondary tabs sit inside a part of a page and switch its content. |
| `scrollable` | boolean |  | False |  | If True, tabs keep their natural width and the row scrolls sideways. If False, the tabs share the width equally. |
~~~~

### 16. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.TextInput.TextBox`

Lines 1020 to 1030. TextBox

~~~~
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
~~~~

### 17. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.TextInput.TextArea`

Lines 979 to 984. TextArea

~~~~
| `text` | string |  | None | yes | The input text displayed on this component |
| `height` | number |  |  |  | The initial height of this TextArea |
| `label` | string |  |  |  | The label text of the component. |
| `placeholder` | string |  |  |  | The text to be displayed when the component is empty. |
| `supporting_text` | string |  |  |  | The supporting text displayed underneath this component |
| `character_limit` | number |  | 0 |  | The max number of characters a user can enter into this component. The limit is displayed below the component. |
~~~~

### 18. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.ButtonGroup`

Lines 176 to 182. ButtonGroup, a possible alternative

~~~~
| `items` | text[] |  | Day, Week, Month |  | The label of each button, one per line. |
| `icons` | text[] |  |  |  | Optional: one icon per button, in the same order as the items, one per line, for example mi:list. |
| `type` | enum | connected, standard | connected |  | connected: the buttons are joined into one bar, for choosing between options. standard: the buttons stand apart, for related actions. |
| `selection` | enum | none, single, multiple | single |  | none: the buttons are actions. single: exactly one button is selected. multiple: any number of buttons can be selected. |
| `selected_index` | number |  |  | yes (change) | The position of the selected button, counting from 0 (single selection; empty selects the first button). With multiple selection, the first selected button. |
| `selected_indices` | object |  |  |  | The positions of all selected buttons, as a list (multiple selection). |
| `appearance` | enum | filled, tonal, outlined | filled |  | The colours of the buttons: filled, tonal or outlined. |
~~~~

### 19. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.FloatingActionButton`

Lines 501 to 506. FloatingActionButton, a possible alternative

~~~~
| `icon` | icon |  | mi:add |  | The icon on the button. |
| `text` | string |  |  |  | A label after the icon. With a label, the button is an extended FAB. |
| `size` | enum | regular, medium, large | regular |  | The size: regular (56 px), medium (80 px) or large (96 px). |
| `appearance` | enum | primary_container, secondary_container, tertiary_container, primary, secondary, tertiary | primary_container |  | The colour: the three container colours are tonal, the three plain colours are filled and stronger. |
| `floating` | boolean |  | False |  | If True, the button floats in the bottom right corner of the window, above the page. |
| `tooltip` | string |  |  |  | A description of the action for screen readers. Needed when the button has no label. |
~~~~
