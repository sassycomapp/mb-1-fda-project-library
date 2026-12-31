---
title: "mb-1-fda-c23-app1-task-01-rules-naming-extract"
doc-id: "mb-e6b178b4"
updated: "2026-12-31"
type: record
aliases: ["mb-e6b178b4"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23 task 1, app1, correcting the design review: the component name prefix table with the prefix rule, and the alternative text property of the standard Image component

## Passages

### 1. `C:\dev\project-library-global\specifications-global\spec-nomenclature.md` > 1.6 Anvil application code

Lines 112 to 183. A component name starts with the prefix of its type; the prefix tables

~~~~
**Components:** every component's Python name starts with its type's prefix, followed by its purpose in lowercase with underscores, for example `btn_save` or `txt_email`.

Theme components (`m3-custom-theme`):

| Component | Prefix |
|---|---|
| Avatar | `av_` |
| AvatarMenu | `avm_` |
| Badge | `bdg_` |
| BottomSheet | `bsh_` |
| Button | `btn_` |
| ButtonGroup | `bgrp_` |
| ButtonMenu | `bmenu_` |
| Card | `card_` |
| CardContentContainer | `cc_` |
| Carousel | `car_` |
| Checkbox | `cb_` |
| Chip | `chip_` |
| CircularProgressIndicator | `cpi_` |
| DatePicker | `dp_` |
| Dialog | `dlg_` |
| Divider | `div_` |
| DropdownMenu | `dd_` |
| FabMenu | `fabm_` |
| FileLoader | `fu_` |
| FloatingActionButton | `fab_` |
| Heading | `hdg_` |
| IconButton | `ibtn_` |
| IconButtonMenu | `ibm_` |
| InteractiveCard | `icard_` |
| LinearProgressIndicator | `lpi_` |
| Link | `lnk_` |
| ListItem | `li_` |
| LoadingIndicator | `load_` |
| MenuItem | `mnu_` |
| NavigationBar | `navbar_` |
| NavigationLink | `nav_` |
| PaneLayout | `pane_` |
| RadioButton | `rb_` |
| RadioGroupPanel | `rg_` |
| SearchBar | `srch_` |
| SidesheetContent | `side_` |
| Slider | `sld_` |
| SplitButton | `split_` |
| Switch | `sw_` |
| Tabs | `tabs_` |
| Text | `text_` |
| TextArea | `txt_` |
| TextBox | `txt_` |
| TimePicker | `tp_` |
| ToggleIconButton | `tib_` |
| Toolbar | `tbar_` |
| TopAppBar | `appbar_` |

A decorative IconButton, with no click event, takes `ico_` instead of `ibtn_`, for example `ico_empty_vault`.

Anvil standard components, used only where `approved_components` in `ts-config.yaml` lists them:

| Component | Prefix |
|---|---|
| ColumnPanel | `col_` |
| FlowPanel | `flow_` |
| LinearPanel | `lin_` |
| GridPanel | `grid_` |
| DataGrid | `dg_` |
| DataRowPanel | `drp_` |
| RepeatingPanel | `rp_` |
| Image | `img_` |
| Spacer | `sp_` |
| Timer | `tmr_` |
| Plot | `plot_` |
| RichText | `rt_` |
~~~~

### 2. `C:\dev\project-library-global\anvil-docs\api\anvil.md` > Image Properties

Lines 2500 to 2504. Alternative text property (alt_text) of the standard Image component

~~~~
#### Image Properties

**alt\_text** - *string*

Textual replacement for the image used by screen readers and displayed on the page if the image can’t be loaded
~~~~
