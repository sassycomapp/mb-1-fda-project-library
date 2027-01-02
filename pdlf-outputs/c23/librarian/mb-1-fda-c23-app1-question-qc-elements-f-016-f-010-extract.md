---
title: "mb-1-fda-c23-app1-question-qc-elements-f-016-f-010-extract"
doc-id: "mb-c7250002"
updated: "2027-01-02"
type: record
aliases: ["mb-c7250002"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Section 2. Elements of the five forms of shared-f-016 and of ThemeTab of shared-f-010, for the QC

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-016\screens.md` > 2. Elements

Lines 27 to 42. ContactListForm

~~~~
### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `btn_add` | `Button` (filled) | Filled: “Add contact” is the main action | — | — | `contacts.add.button.tooltip` |
| `btn_import` | `Button` (outlined) | Outlined: “Import” ranks below the main action | — | — | `contacts.import.button.tooltip` |
| `btn_export` | `Button` (outlined) | Outlined: “Export” ranks below the main action (Owner and Manager); with no contact chosen it exports every contact that matches the search and the filter | — | — | `contacts.export.button.tooltip` |
| `btn_download` | `Button` (outlined) | Outlined: “Download” ranks below the main action; shown once an export is ready | — | — | `data.download.button.tooltip` |
| `srch_search` | `SearchBar` | The theme's own search field with a suggestion view. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `contacts.search.tooltip` |
| `dd_status` | `DropdownMenu` (outlined) | “Status”: one of three statuses, picked in one field without taking screen space | — | — | `contacts.filter.status.tooltip` |
| `dg_contacts` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `cb_select` | `Checkbox` | Chooses rows to export | — | — | `contacts.select.tooltip` |
| `lnk_name` | `Link` | Opens the record from its name; a button in every row would be noisy | — | — | `contacts.open.tooltip` |
| `ibtn_prev` | `IconButton`, `label` `common.previous.button` | Paging | — | — | `common.previous.tooltip` |
| `ibtn_next` | `IconButton`, `label` `common.next.button` | Paging | — | — | `common.next.tooltip` |
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-016\screens.md` > 2. Elements

Lines 146 to 176. ContactForm

~~~~
### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title: the person's name | headline-large | — | — |
| `card_details` | `Card` with `CardContentContainer` | Keeps everything about “Details” together as one subject | — | — | — |
| `hdg_details` | `Heading` | Names the “Details” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_first` | `TextBox` (outlined) | One line for “First name”, with the label and `error` state built in | — | — | `contact.first.tooltip` |
| `txt_last` | `TextBox` (outlined) | One line for “Last name”, with the label and `error` state built in | — | — | `contact.last.tooltip` |
| `txt_email` | `TextBox` (outlined) | One line for “Email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `contact.email.tooltip` |
| `txt_phone` | `TextBox` (outlined) | One line for “Phone”, with the label and `error` state built in; `type` tel gives the number keyboard | — | — | `contact.phone.tooltip` |
| `txt_company` | `TextBox` (outlined) | One line for “Company”, with the label and `error` state built in | — | — | `contact.company.tooltip` |
| `txt_tags` | `TextBox` (outlined) | One line for “Tags”, with the label and `error` state built in | — | — | `contact.tags.tooltip` |
| `dd_status` | `DropdownMenu` (outlined) | “Status”: one of three statuses, picked in one field without taking screen space | — | — | `contact.status.tooltip` |
| `dd_language` | `DropdownMenu` (outlined) | “Language”: one of the offered languages, picked in one field without taking screen space | — | — | `contact.language.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `sw_dnc` | `Switch`, `label` `contact.dnc.label`, beside a `Text` | An on or off setting; the `Text` shows its name and the `label` gives it to screen readers | — | — | `contact.dnc.tooltip` |
| `text_opt_out` | `Text` with icon | Shows an email opt-out | body-medium | — | — |
| `assist_sentiment` | `components.AssistButton` | The AI summary of the person, where the product has the assist | — | — | — |
| `card_timeline` | `Card` with `CardContentContainer` | Keeps everything about “Timeline” together as one subject | — | — | — |
| `hdg_timeline` | `Heading` | Names the “Timeline” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_note` | `TextArea` (outlined) | “Add a note” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `contact.note.tooltip` |
| `btn_note` | `Button` (outlined) | Outlined: “Add note” ranks below the main action | — | — | `contact.note.button.tooltip` |
| `rp_timeline` | `RepeatingPanel` (standard) of `ListItem` | Each event is a headline with supporting text and an icon | — | — | — |
| `btn_earlier` | `Button` (text) | Text button: “Show earlier” is a side action, kept quiet | — | — | `contact.earlier.button.tooltip` |
| `btn_merge` | `Button` (outlined) | Outlined: “Merge” ranks below the main action (Owner and Manager) | — | — | `contact.merge.button.tooltip` |
| `btn_delete` | `Button` (text) | Text button: “Delete” is a side action, kept quiet (destructive, Owner only) | — | — | `contact.delete.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `contact.delete.title` | Confirms a deletion | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: “Delete” is the main action of the dialog | — | — | `contact.delete.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `common.cancel.button.tooltip` |
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-016\screens.md` > 2. Elements

Lines 313 to 331. LeadsForm

~~~~
### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `tabs_stage` | `Tabs` (secondary) | One stage in view; a row of seven columns would not fit a phone. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `leads.stage.tabs.tooltip` |
| `dd_assignee` | `DropdownMenu` (outlined) | “Assigned to”: one of the team, picked in one field without taking screen space | — | — | `leads.filter.assignee.tooltip` |
| `rp_leads` | `RepeatingPanel` (standard) of `Card` | Each lead has several facts and actions, more than a `ListItem` holds | — | — | — |
| `lnk_contact` | `Link` | Opens the person's record | — | — | `leads.contact.tooltip` |
| `text_urgent` | `Text` with icon | Marks an urgent lead with a word and icon; `Chip` is a button, and this has no action | body-small | — | — |
| `text_summary` | `Text` | What was asked | body-medium | — | — |
| `dd_stage` | `DropdownMenu` (outlined) | “Stage”: moving a stage is one choice, picked in one field without taking screen space | — | — | `lead.stage.tooltip` |
| `dd_owner` | `DropdownMenu` (outlined) | “Assigned to”: one of the team, picked in one field without taking screen space | — | — | `lead.assign.tooltip` |
| `txt_next` | `TextBox` (outlined) | One line for “Next action”, with the label and `error` state built in | — | — | `lead.next.tooltip` |
| `dp_next` | `DatePicker` | “Next action date” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `lead.next_date.tooltip` |
| `btn_save` | `Button` (outlined) | Outlined: “Save” repeats on every lead, so it is not filled | — | — | `common.save.button.tooltip` |
| `btn_archive` | `Button` (text) | Text button: “Archive” is a side action, kept quiet | — | — | `lead.archive.button.tooltip` |
| `btn_more` | `Button` (text) | Text button: “Show more” is a side action, kept quiet; shown while there are more | — | — | `leads.more.button.tooltip` |
| `btn_contacts` | `Button` (outlined) | The empty state's action | — | — | `leads.contacts.button.tooltip` |
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-016\screens.md` > 2. Elements

Lines 442 to 455. ImportForm

~~~~
### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `text_help` | `Text` | Says what file is needed | body-medium | — | — |
| `fu_file` | `FileLoader`, `file_types` `.csv` | “CSV file” opens the device's file chooser | — | — | `import.file.tooltip` |
| `text_file_error` | `Text` with icon `mi:error`, `live` True | Says why a file was refused; hidden until then | body-small | — | — |
| `rp_mapping` | `RepeatingPanel` (standard) of `DropdownMenu` | “Field”: one choice of field for each column of the file, picked in one field without taking screen space | — | — | `import.map.tooltip` |
| `cb_consent` | `Checkbox` | Shown only where the product sends marketing | — | — | `import.consent.tooltip` |
| `btn_import` | `Button` (filled) | Filled: “Import” is the main action | — | — | `import.run.button.tooltip` |
| `lpi_run` | `LinearProgressIndicator` | Shows the background task is running | — | — | — |
| `text_result` | `Text`, `live` True | Counts of added, matched and refused rows; a screen reader speaks them when they appear | body-large | — | — |
| `dg_refused` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-016\screens.md` > 2. Elements

Lines 538 to 552. MergeForm

~~~~
### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `text_help` | `Text` | Says what happens | body-medium | — | — |
| `hdg_keep` | `Heading` | The record that stays | title-medium | — | — |
| `srch_other` | `SearchBar` | Finds the second record. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `merge.search.tooltip` |
| `li_other` | `ListItem` | Shows the chosen second record with its email and phone | — | — | — |
| `btn_merge` | `Button` (filled) | Filled: “Merge” is the main action | — | — | `merge.run.button.tooltip` |
| `btn_cancel` | `Button` (outlined) | Outlined: closes without doing anything | — | — | `common.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `merge.title` | Confirms, as a merge cannot be undone | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: “Merge” is the main action of the dialog | — | — | `merge.run.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `common.cancel.button.tooltip` |
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements

Lines 409 to 425. ThemeTab

~~~~
### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `flow_palettes` | `FlowPanel` (standard) | Holds the choice of palettes; the theme has no container component | — | — | — |
| `rg_palettes` | `RadioGroupPanel` in `flow_palettes` | One choice out of eight, by pointer or keyboard, with the chosen one marked | — | — | — |
| `rp_palettes` | `RepeatingPanel` (standard) in `rg_palettes` | Repeated cards (UI Standards section 3, item 6); the role lays them side by side and wraps them | items-wrap | — | — |
| `card_palette` | `Card` with `CardContentContainer`, `palette` the card's own palette | Shows each palette in its own colours | width-grid-card | — | — |
| `rb_palette` | `RadioButton`, `text` the palette's name, `value` its code | The choice itself, and the card's title | — | — | `settings.palette.card.tooltip` |
| `col_swatch` | `ColumnPanel` (standard) | Shows the palette's main colours | palette-swatch | — | — |
| `text_palette_fit` | `Text` | Kind of business the palette suits | body-small | — | — |
| `btn_sample_filled` | `Button` (filled), `sample` True | Sample of a main button: a picture of one, out of the Tab order, with no click and no tooltip, so “Save” stays the one filled button | — | — | — |
| `btn_sample_outlined` | `Button` (outlined), `sample` True | Sample of a secondary button | — | — | — |
| `lnk_sample` | `Link`, `sample` True | Sample of a link | — | — | — |
| `hdg_sample_heading` | `Heading` | Sample of a heading (scope rule 8) | headline-small | — | — |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `settings.palette.save.button.tooltip` |
| `btn_cancel` | `Button` (outlined) | Outlined: “Cancel” is the secondary action | — | — | `settings.palette.cancel.button.tooltip` |
~~~~
