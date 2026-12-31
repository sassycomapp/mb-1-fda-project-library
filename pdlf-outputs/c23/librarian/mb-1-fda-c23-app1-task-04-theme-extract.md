---
title: "mb-1-fda-c23-app1-task-04-theme-extract"
doc-id: "mb-05bbbcf7"
updated: "2027-01-01"
type: record
aliases: ["mb-05bbbcf7"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 04: the theme components used by both halves, settings and Vault forms, AI and email forms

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

### 4. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.DropdownMenu`

Lines 389 to 437. DropdownMenu

~~~~
## `m3._Components.DropdownMenu`

Specification: this file.

Events: `change`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `background_color` | color |  |  |  | The colour of the background of this component. |
| `label_bold` | boolean |  | False |  | If True, the label text will be bold |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
| `label_font_family` | string |  |  |  | The font family to use for this component's label |
| `label_font_size` | number |  |  |  | The height of text displayed on this component's label in pixels |
| `label_color` | color |  |  |  | The colour of the label text on the component. |
| `label_italic` | boolean |  | False |  | If True, the label text will be italic |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `align` | enum | left, center, right, full | left |  | The position of this component in the available space. |
| `items` | text[] |  |  |  | The items to display in the menu |
| `placeholder` | string |  |  |  | The text to be displayed when the selected_value is None |
| `appearance` | enum | filled, outlined | filled |  | A predefined style for this component. |
| `selected_value` | object |  |  | yes (change) | The value of the currently selected item. Can only be set at runtime. |
| `label_underline` | boolean |  | False |  | If True, the label text will be underlined |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `label` | string |  |  |  | Label text associated with the component. Usually the prompt. |
| `items_bold` | boolean |  | False |  | If True, the menu items will be bold |
| `items_italic` | boolean |  | False |  | If True, the menu items will be italic |
| `items_underline` | boolean |  | False |  | If True, the menu items will be underlined |
| `items_text_color` | color |  |  |  | The colour of the menu items' text |
| `menu_background_color` | color |  |  |  | The background colour of the menu |
| `items_font_family` | string |  |  |  | The font family to use for the menu items |
| `items_font_size` | number |  |  |  | The font size of the menu items |
| `allow_none` | boolean |  | False |  | If True, a placeholder item is added to the menu with value None |
| `selected_italic` | boolean |  | False |  | If True and there is a selected item, the displayed text is in italic. |
| `selected_bold` | boolean |  | False |  | If True and there is a selected item, the displayed text is bold |
| `selected_underline` | boolean |  | False |  | If True and there is a selected item, the displayed text is underlined |
| `selected_font_family` | string |  |  |  | The font-family of the displayed text if there is a selected item |
| `selected_font_size` | number |  |  |  | The font size (pixels) of the displayed text if there is a selected item |
| `selected_text_color` | color |  |  |  | The colour of the displayed text if there is a selected item |
| `margin` | margin |  |  |  | The margin (pixels) of the component. |
| `error` | boolean |  | False |  | If True, this component is in an error state. |
| `icon` | icon |  |  |  | The leading icon to display on this component. |
| `icon_color` | color |  |  |  | The colour of the leading icon |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component |
| `supporting_text` | string |  |  |  | The supporting text displayed underneath this component |
| `supporting_text_color` | color |  |  |  | The colour of the supporting text underneath this component |
| `supporting_text_font_size` | number |  |  |  | The font size of the supporting text displayed underneath this component |
| `supporting_text_font_family` | string |  |  |  | The font family to use for the supporting text underneath this component |
| `border_color` | color |  |  |  |  |
~~~~

### 5. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Heading`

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

### 6. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > m3-custom-theme: component inventory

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
