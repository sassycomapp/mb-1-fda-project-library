---
title: "mb-1-fda-c23-app1-task-04-theme-ai-email-extract"
doc-id: "mb-7e35ae44"
updated: "2027-01-01"
type: record
aliases: ["mb-7e35ae44"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 04: the theme components only AiTab, AssistButton and EmailTab use

## Passages

### 1. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.IconButton`

Lines 542 to 564. IconButton

~~~~
## `m3._Components.IconButton`

Specification: `IconButton.md`.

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
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `border` | string |  |  |  | Custom border of this component. Can take any valid CSS border value. |
| `background_color` | color |  |  |  | The colour of the background of this component. |
| `icon_color` | color |  |  |  | The colour of the icon displayed on this component. |
| `align` | enum | left, center, right | left |  | The position of this component in the available space. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `margin` | margin |  |  |  | The margin (pixels) of the component. |
~~~~

### 2. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.LinearProgressIndicator`

Lines 610 to 627. LinearProgressIndicator

~~~~
## `m3._Components.LinearProgressIndicator`

Specification: this file.

Events: `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `type` | enum | determinate, indeterminate | indeterminate |  | Display a determinate or indeterminate progress indicator. Use determinate to set the progress with the progress property. Use indeterminate to express an unspecified amount of wait time. |
| `progress` | number |  | 0 |  | The percentage of progress for the determinate type indicator. This property is irrelevant for the indeterminate type. |
| `wavy` | boolean |  | False |  | If True, the indicator is drawn as an M3 Expressive wave. |
| `margin` | margin |  |  |  | The margin (pixels) of the component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `progress_color` | color |  |  |  | The color of the progress bar. |
| `track_color` | color |  |  |  | The color of the track |
~~~~

### 3. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.ListItem`

Lines 656 to 679. ListItem

~~~~
## `m3._Components.ListItem`

Specification: `ListItem.md`.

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
| `divider` | boolean |  | False |  | If True, a thin line is drawn under the item. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
~~~~
