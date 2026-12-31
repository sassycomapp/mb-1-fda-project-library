---
title: "mb-1-fda-c23-app1-question-qc-theme-extract"
doc-id: "mb-c802081d"
updated: "2026-12-31"
type: record
aliases: ["mb-c802081d"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC inspection, Step 23 task 1, app1: (2) m3-custom-theme documentation on layout properties and slots, and the properties of Heading, Text, MenuItem, RadioGroupPanel, RadioButton, Card, NavigationLink, Dialog, m3.RichTooltip and the standard Image component

## Passages

### 1. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > m3-custom-theme: component inventory

Lines 10 to 45. Properties and slot names of both layouts, with rail_style, rail_adaptive, navigation_rail_collapse_to, show_sidesheet

~~~~
## `m3.Layouts.NavigationDrawerLayout`

Specification: this file.

Slots: `app_bar_links`, `app_bar_title`, `content`, `navigation`, `sidesheet`.

Events: none.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `navigation_drawer_color` | color |  |  |  | The color of the Navigation Drawer on Forms using this Layout. |
| `background_color` | string |  |  |  | The background color of Forms using this Layout. |
| `text_color` | string |  |  |  | The default color of the text on Forms using this Layout. |
| `show_sidesheet` | boolean |  | False |  | If True, the sidesheet will be shown on Forms using this Layout. |
| `content_padding` | padding |  | 8, 8, 8, 8 |  | The padding (pixels) around the content of the page |

## `m3.Layouts.NavigationRailLayout`

Specification: this file.

Slots: `content`, `navigation`, `sidesheet`, `slot_2`, `slot_4`.

Events: none.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `navigation_rail_collapse_to` | enum | bottom_app_bar, modal_navigation_drawer | bottom_app_bar |  | The way the side navigation will collapse on mobile. |
| `navigation_rail_color` | color |  |  |  |  |
| `background_color` | color |  |  |  | The background color of Forms using this Layout. |
| `text_color` | color |  |  |  | Default color of the text on Forms using this layout |
| `show_sidesheet` | boolean |  | True |  |  |
| `navigation_rail_vertical_align` | enum | top, center, bottom | top |  | The vertical position of the content in the navigation rail. |
| `rail_style` | enum | standard, expressive | standard |  | m3x: standard (the base 80 px rail) or expressive (the M3 Expressive rail: 96 px wide, with a menu button that expands it to 220 px with full labels). Phone widths keep the base behaviour. |
| `rail_adaptive` | boolean |  | False |  | m3x: If True, an expressive rail expands by itself on large and extra-large windows (1200 px and wider) and collapses on smaller ones. The menu button still switches it until the window changes size class. |
| `rail_expanded` | boolean |  | False |  | m3x: If True, an expressive rail starts expanded. The menu button at the top of the rail switches it. |
| `content_padding` | padding |  | 8, 8, 8, 8 |  | The padding (pixels) around the content of the page |
~~~~

### 2. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\NavigationRail.md` > 1. What it is

Lines 5 to 7. What rail_style changes and phone behaviour

~~~~
## 1. What it is

M3 Expressive replaces the 80 px navigation rail with a 96 px rail that has a menu button at the top. The menu button expands the rail to 220 px, where each destination shows its icon and full label side by side; it takes the place of a standard navigation drawer on larger windows. With the default value (`rail_style` standard) the layout keeps the base rail. Phone widths (under 600 px) keep the base behaviour in both styles: the rail becomes a bottom app bar or a modal drawer, as `navigation_rail_collapse_to` says.
~~~~

### 3. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\NavigationRail.md` > NavigationRailLayout (M3 Expressive rail)

Lines 22 to 35. How the expressive rail works and its added properties

~~~~
## 3. How it works

- The menu button switches `rail_expanded`. Its icon is `menu` while collapsed and `menu_open` while expanded; it carries `aria-expanded` and the label "Expand navigation" or "Collapse navigation".
- The expanded rail is a standard rail: it pushes the page content over rather than covering it. With the side sheet open, the content narrows by the rail's width and the side sheet's.
- `navigation_rail_vertical_align` still places the destinations at the top, centre or bottom; the menu button stays at the top.
- The destinations are the base NavigationLink components; nothing changes for them.

## 4. API (added properties)

| Name | Type | Default | Meaning |
|---|---|---|---|
| `rail_style` | enum | `'standard'` | `standard` (the base 80 px rail) or `expressive`. |
| `rail_expanded` | boolean | `False` | True: an expressive rail is expanded. The menu button switches it. |
| `rail_adaptive` | boolean | `False` | True: an expressive rail expands by itself on large and extra-large windows (1200 px and wider) and collapses on smaller ones. The menu button still switches it until the window changes size class. |
~~~~

### 4. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\Layouts\NavigationRailLayout\form_template.yaml`

Lines 14 to 37. Where each anvil-slot element sits in the rail layout (theme code, no document states it)

~~~~
        <div class="anvil-m3-navigation-rail-content" anvil-slot="anvil-m3-navigation-rail-content">
            <p anvil-if-slot-empty="anvil-m3-navigation-rail-content" class="anvil-designer-only" style="font-style: italic;">Add navigation links here</p>
        </div>
      </div>

      <div anvil-name="anvil-m3-top-app-bar" class="anvil-m3-top-app-bar">
        <!--TODO: change this to an icon button-->
        <div class="anvil-m3-title-container">
          <div anvil-name="anvil-m3-drawer-open-btn" class="anvil-m3-drawer-open-btn">
            <span class="material-symbols-outlined">menu</span>
          </div>
          <div anvil-slot="anvil-m3-app-title" class="anvil-m3-app-title"><span anvil-if-slot-empty="anvil-m3-app-title" class="anvil-designer-only" style="font-style: italic;">Drop optional title here</span></div>
        </div>
        <div class="anvil-m3-app-bar-links" anvil-slot="anvil-m3-app-bar-links"><span anvil-if-slot-empty="anvil-m3-app-bar-links" class="anvil-designer-only"  style="font-style: italic; font-size:14px;">Drop optional icon buttons here</span></div>
      </div>

      <div anvil-name="anvil-m3-navigation-drawer-scrim" class="anvil-m3-navigation-drawer-scrim"></div>
      <div anvil-name="anvil-m3-sidesheet-scrim" class="anvil-m3-sidesheet-scrim"></div>

      <div class="anvil-m3-content anvil-m3-content-navigation-rail" anvil-slot="anvil-m3-content" anvil-name="anvil-m3-content">
        <p anvil-if-slot-empty="anvil-m3-content" class="anvil-designer-only" style="font-style: italic;">Add content here</p>
      </div>
      <div class="anvil-m3-sidesheet anvil-m3-open" anvil-slot="anvil-m3-sidesheet" anvil-name="anvil-m3-sidesheet">
        <p anvil-if-slot-empty="anvil-m3-sidesheet" class="anvil-designer-only" style="font-style: italic;">Add optional sidesheet content here</p>
~~~~

### 5. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\Layouts\NavigationRailLayout\form_template.yaml`

Lines 78 to 98. Which slot name targets which anvil-slot element (theme code)

~~~~
slots:
  content:
    index: 0
    set_layout_properties: {slot: anvil-m3-content}
    target: {name: '', type: container}
  navigation:
    index: 0
    set_layout_properties: {slot: anvil-m3-navigation-rail-content}
    target: {name: '', type: container}
  sidesheet:
    index: 0
    set_layout_properties: {slot: anvil-m3-sidesheet}
    target: {name: '', type: container}
  slot_2:
    index: 0
    set_layout_properties: {slot: anvil-m3-app-bar-links}
    target: {name: '', type: container}
  slot_4:
    index: 0
    set_layout_properties: {slot: anvil-m3-app-title}
    target: {name: '', type: container}
~~~~

### 6. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Heading`

Lines 512 to 539. Heading properties, including icon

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
~~~~

### 7. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Text`

Lines 941 to 969. Text properties, including icon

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

### 8. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.MenuItem`

Lines 696 to 726. MenuItem properties: trailing_icon, selected, enabled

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

### 9. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.RadioGroupPanel`

Lines 819 to 827. RadioGroupPanel events and selected_value

~~~~
## `m3._Components.RadioGroupPanel`

Specification: this file.

Events: `change`, `hide`, `show`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `selected_value` | object |  |  | yes | Value property of the selected RadioButton |
~~~~

### 10. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.RadioButton`

Lines 790 to 817. RadioButton events and properties

~~~~
## `m3._Components.RadioButton`

Specification: this file.

Events: `select`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `selected` | boolean |  | False |  | If True, the component is in the selected state. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
| `text` | string |  |  |  | The text displayed on this component. |
| `value` | string |  |  |  | The value of the group when this radio button is selected |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `align` | enum | left, center, right | left |  | The position of this component in the available space. |
| `background_color` | color |  |  |  | The colour of the background of this component. |
| `bold` | boolean |  | False |  | If True, this component’s text will be bold. |
| `border` | string |  |  |  | The border of this component. Can take any valid CSS border value. |
| `font_family` | string |  |  |  | The font family to use for this component. |
| `font_size` | number |  |  |  | The font size of the text displayed on this component. |
| `text_color` | color |  |  |  | The colour of the text on the component. |
| `italic` | boolean |  | False |  | If True, this component’s text will be italic. |
| `underline` | boolean |  | False |  | If True, this component’s text will be underlined. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `spacing` | spacing |  |  |  | The margin and padding (pixels) of the component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `radio_color` | color |  |  |  | The color of the radio button. |
| `group` | object |  |  |  | This button's RadioGroup. No more than one RadioButton in any RadioGroup can be selected at a time. If this radio button is placed inside a RadioGroupPanel, by default this property will refer to that RadioGroupPanel. If this radio button has no enclosing RadioGroupPanel, by default this property will refer to to a global RadioGroup containing all radio buttons that don't have an enclosing RadioGroupPanel. You can override this default by manually setting this property to a RadioGroup object. |
~~~~

### 11. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Card`

Lines 222 to 239. Card events and properties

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
~~~~

### 12. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.NavigationLink`

Lines 745 to 773. NavigationLink properties, including badge_count

~~~~
## `m3._Components.NavigationLink`

Specification: this file.

Events: `click`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `url` | string |  |  |  | The target URL of the link |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `text` | string |  | Label |  | The text displayed on this component. |
| `selected` | boolean |  | False |  | If True, the component is in the selected state. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `badge` | boolean |  | False |  | If True, display a notification badge on the icon. |
| `badge_count` | number |  |  |  | The number to display on the badge |
| `text_color` | color |  |  |  | The colour of the text on the component. |
| `font_size` | string |  |  |  | The font size of the text displayed on this component. |
| `font_family` | string |  |  |  | The font family to use for this component. |
| `icon_color` | color |  |  |  | The colour of the icon displayed on this component. |
| `icon_size` | string |  |  |  | The size (pixels) of the icon displayed on this component. |
| `icon` | icon |  | mi:star |  | The icon to display on this component. |
| `navigate_to` | form |  |  |  | The Form to navigate to when the link is clicked |
| `spacing` | spacing |  |  |  | The margin and padding (pixels) of the component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `italic` | boolean |  | False |  | If True, this component’s text will be italic. |
| `underline` | boolean |  | False |  | If True, this component’s text will be underlined. |
| `bold` | boolean |  | False |  | If True, this component’s text will be bold. |
| `background_color` | color |  |  |  | The color of the background of this component |
~~~~

### 13. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.Dialog`

Lines 358 to 373. Dialog title property is headline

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

### 14. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\RichTooltip.md` > 4. API

Lines 31 to 45. m3.RichTooltip action_text and on_action

~~~~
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

### 15. `C:\dev\project-library-global\anvil-docs\api\anvil.md` > Image Properties

Lines 2500 to 2504. Alternative text property of the standard Image component

~~~~
#### Image Properties

**alt\_text** - *string*

Textual replacement for the image used by screen readers and displayed on the page if the image can’t be loaded
~~~~
