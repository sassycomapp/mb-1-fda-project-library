---
title: "mb-1-fda-c23-app1-task-04-theme-settings-extract"
doc-id: "mb-20feb151"
updated: "2027-01-01"
type: record
aliases: ["mb-20feb151"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 04: the theme components only SettingsForm, BusinessProfileTab and VaultForm use

## Passages

### 1. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.FileLoader`

Lines 459 to 491. FileLoader

~~~~
## `m3._Components.FileLoader`

Specification: this file.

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
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `text_color` | color |  |  |  | The colour of the text on the component. |
| `icon_color` | color |  |  |  | The colour of the icon displayed on this component. |
| `background_color` | color |  |  |  | The colour of the background of this component. |
| `underline` | boolean |  | False |  | If True, this component’s text will be underlined. |
| `italic` | boolean |  | False |  | If True, this component’s text will be italic. |
| `bold` | boolean |  | False |  | If True, this component’s text will be bold. |
| `font_family` | string |  |  |  | The font family to use for this component. |
| `font_size` | number |  |  |  | The font size of the text displayed on this component. |
| `icon_size` | number |  |  |  | The size (pixels) of the icon displayed on this component. |
| `align` | enum | left, center, right, full | left |  | The position of this component in the available space. |
| `border` | string |  |  |  | The border of this component. Can take any valid CSS border value. |
| `spacing` | spacing |  |  |  | The margin and padding (pixels) of the component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `appearance` | enum | text, elevated, filled, tonal, outlined | text |  | A predefined style for this component. |
~~~~

### 2. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.IconButtonMenu`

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

### 3. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.MenuItem`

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

### 4. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Tabs`

Lines 924 to 939. Tabs

~~~~
## `m3._Components.Tabs`

Specification: `Tabs.md`.

Events: `change`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `items` | text[] |  | Tab 1, Tab 2, Tab 3 |  | The label of each tab, one per line. |
| `icons` | text[] |  |  |  | Optional: one icon per tab, in the same order as the items, one per line, for example mi:home. Leave empty for tabs without icons. |
| `selected_index` | number |  | 0 | yes (change) | The position of the selected tab, counting from 0. |
| `type` | enum | primary, secondary | primary |  | primary tabs sit at the top of a page and switch its main views. secondary tabs sit inside a part of a page and switch its content. |
| `scrollable` | boolean |  | False |  | If True, tabs keep their natural width and the row scrolls sideways. If False, the tabs share the width equally. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
~~~~
