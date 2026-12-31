---
title: "mb-1-fda-c23-app1-task-05-screens-f-016-extract"
doc-id: "mb-94bddf88"
updated: "2027-01-01"
type: record
aliases: ["mb-94bddf88"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 05: the screen requirements of the five forms of f-016

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-016\screens.md` > ContactListForm

Lines 13 to 126. Whole form

~~~~
## ContactListForm

Where the product has segments, a segment filter stands beside the status filter.

### 1. Form

| Item | Value |
|---|---|
| Module path | `crm.ContactListForm` |
| Purpose | Find, add, import and export contacts |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/contacts` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `btn_add` | `Button` (filled) | Filled: “Add contact” is the main action | — | — | `contacts.add.button.tooltip` |
| `btn_import` | `Button` (outlined) | Outlined: “Import” ranks below the main action | — | — | `contacts.import.button.tooltip` |
| `btn_export` | `Button` (outlined) | Outlined: “Export” ranks below the main action (Owner and Manager) | — | — | `contacts.export.button.tooltip` |
| `srch_search` | `SearchBar` | The theme's own search field with a suggestion view. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `contacts.search.tooltip` |
| `dd_status` | `DropdownMenu` (outlined) | “Status”: one of three statuses, picked in one field without taking screen space | — | — | `contacts.filter.status.tooltip` |
| `dg_contacts` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `cb_select` | `Checkbox` | Chooses rows to export | — | — | `contacts.select.tooltip` |
| `lnk_name` | `Link` | Opens the record from its name; a button in every row would be noisy | — | — | `contacts.open.tooltip` |
| `ibtn_prev` | `IconButton` | Paging | — | — | `common.previous.tooltip` |
| `ibtn_next` | `IconButton` | Paging | — | — | `common.next.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| grid rows | `contacts` | `first_name`, `last_name`, `email`, `phone`, `status`, `last_contact_date` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load, search, filter, page | `form_show`, `srch_search_change`, `dd_status_change`, `ibtn_next_click`, `ibtn_prev_click` | `list_contacts` | The matching contacts |
| Open | `lnk_name_click` | none | `crm.ContactForm` opens |
| Add | `btn_add_click` | none | An empty `crm.ContactForm` opens |
| Import | `btn_import_click` | none | `crm.ImportForm` opens |
| Export | `btn_export_click` | `export_contacts` | After a fresh sign-in, a download link valid 24 hours |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:contacts` |
| Heading | `contacts.empty.heading` |
| Body text | `contacts.empty.body` |
| Primary action | `btn_add` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `contacts.title` | Contacts |
| `contacts.add.button.tooltip` | Make a new contact record. |
| `contacts.add.button` | Add contact |
| `contacts.import.button.tooltip` | Add many contacts from a CSV file. |
| `contacts.import.button` | Import |
| `contacts.export.button.tooltip` | Download the chosen contacts as CSV. |
| `contacts.export.button` | Export |
| `contacts.search.tooltip` | Find by name, email or phone. |
| `contacts.search.placeholder` | Search contacts |
| `contacts.filter.status.tooltip` | Show one kind of contact. |
| `contacts.filter.status.label` | Status |
| `contacts.grid.name.column` | Name |
| `contacts.grid.email.column` | Email |
| `contacts.grid.phone.column` | Phone |
| `contacts.grid.status.column` | Status |
| `contacts.grid.last.column` | Last contact |
| `contacts.select.tooltip` | Choose this contact. |
| `contacts.select` | Choose |
| `contacts.open.tooltip` | Open this contact. |
| `common.previous.tooltip` | Earlier page. |
| `common.previous.button` | Previous |
| `common.next.tooltip` | Next page. |
| `common.next.button` | Next |
| `contact.status.lead` | Lead |
| `contact.status.customer` | Customer |
| `contact.status.inactive` | Inactive |
| `contacts.empty.heading` | No contacts yet |
| `contacts.empty.body` | Contacts appear when people enquire or book. You can also add or import them. |
| `contacts.export.ready.message` | Your download is ready for 24 hours. |
| `help.process.contacts_find` | Find and add contacts |
| `help.process.contacts_export` | Export contacts |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.contacts_find` | `contacts_overview` |
| `help.process.contacts_export` | `contacts_export` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-20 | The list the team works from |
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-016\screens.md` > ContactForm

Lines 128 to 276. Whole form

~~~~
## ContactForm

Staff see the record and add notes; the fields are read-only and the buttons they may not use are hidden. Where the product takes payments, the totals are shown in the details.

### 1. Form

| Item | Value |
|---|---|
| Module path | `crm.ContactForm` |
| Purpose | One person's record: details, contact rules, notes and the timeline |
| Screen type and width | Editor, 900px, sectioned panels |
| Layout | `layouts.AdminLayout` |
| Route | `/contacts/{contact_id}`; `/contacts/new` for a new record |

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
| `sw_dnc` | `Switch` beside a `Text` | An on or off setting; the `Text` names it, as `Switch` has no text of its own | — | — | `contact.dnc.tooltip` |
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
| `dlg_confirm` | `Dialog` | Confirms a deletion | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| detail fields | `contacts` | `first_name`, `last_name`, `email`, `phone`, `company`, `tags`, `status`, `language` |
| `sw_dnc`, `text_opt_out` | `contacts` | `do_not_contact`, `email_opt_out` |
| `rp_timeline` | `contact_events` | `event_type`, `event_date`, `event_data`, `actor` |
| `rp_timeline` | `messages` | `channel`, `direction`, `body`, `created_at` |
| `rp_timeline` | `email_messages` | `direction`, `subject`, `received_at`, `sent_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_contact`, `get_timeline` | Record and newest 50 events |
| Save | `btn_save_click` | `save_contact` | Saved, or the message on the field |
| Do not contact | `sw_dnc_change` | `set_do_not_contact` | Set and shown on the timeline |
| Add note | `btn_note_click` | `add_note` | The note heads the timeline |
| Show earlier | `btn_earlier_click` | `get_timeline` | Older events added |
| Merge | `btn_merge_click` | none | `crm.MergeForm` opens with this contact kept |
| Delete | `btn_delete_click` | `delete_contact` | Removed, or refused when records link to it |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:timeline` |
| Heading | `contact.timeline.empty.heading` |
| Body text | `contact.timeline.empty.body` |
| Primary action | `btn_note` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | own |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `contact.new.title` | New contact |
| `contact.details.title` | Details |
| `contact.first.tooltip` | Given name. |
| `contact.first.label` | First name |
| `contact.last.tooltip` | Family name. |
| `contact.last.label` | Last name |
| `contact.email.tooltip` | An email or a phone number is needed. |
| `contact.email.label` | Email |
| `contact.phone.tooltip` | With country code. |
| `contact.phone.label` | Phone |
| `contact.company.tooltip` | The business this person works for. |
| `contact.company.label` | Company |
| `contact.tags.tooltip` | Your own labels, separated by commas. |
| `contact.tags.label` | Tags |
| `contact.status.tooltip` | Lead, customer or inactive. |
| `contact.status.label` | Status |
| `contact.language.tooltip` | The language of messages to this person. |
| `contact.language.label` | Language |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `contact.dnc.tooltip` | Stop every automatic message to this person. |
| `contact.dnc.label` | Do not contact |
| `contact.opt_out` | Opted out of email |
| `contact.timeline.title` | Timeline |
| `contact.note.tooltip` | A note cannot be changed later. |
| `contact.note.label` | Add a note |
| `contact.note.button.tooltip` | Save the note to the timeline. |
| `contact.note.button` | Add note |
| `contact.earlier.button.tooltip` | Load older events. |
| `contact.earlier.button` | Show earlier |
| `contact.merge.button.tooltip` | Join two records of one person. |
| `contact.merge.button` | Merge |
| `contact.delete.button.tooltip` | Remove this contact. |
| `contact.delete.button` | Delete |
| `contact.status.lead` | Lead |
| `contact.status.customer` | Customer |
| `contact.status.inactive` | Inactive |
| `contact.timeline.empty.heading` | Nothing yet |
| `contact.timeline.empty.body` | Bookings, messages and notes appear here. |
| `contact.saved.message` | Saved. |
| `contact.need_one.error` | Enter an email or a phone number. |
| `contact.email_in_use.error` | Another contact has this email. |
| `contact.has_records.error` | This contact has bookings or invoices and cannot be deleted. Use a data request to erase the person. |
| `contact.delete.body` | Delete {name} and their history? |
| `common.delete.button` | Delete |
| `help.process.contact_record` | Keep a contact up to date |
| `help.process.do_not_contact` | Stop messages to a person |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.contact_record` | `contact_record` |
| `help.process.do_not_contact` | `contact_do_not_contact` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-20 | The record and its timeline |
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-016\screens.md` > LeadsForm

Lines 278 to 394. Whole form

~~~~
## LeadsForm

Staff see and change only their own leads. The team members offered in the assignee lists come from `list_team_members`.

### 1. Form

| Item | Value |
|---|---|
| Module path | `crm.LeadsForm` |
| Purpose | Follow enquiries through the stages |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/leads` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `tabs_stage` | `Tabs` (secondary) | One stage in view; a row of seven columns would not fit a phone. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `leads.stage.tabs.tooltip` |
| `dd_assignee` | `DropdownMenu` (outlined) | “Assigned to”: one of the team, picked in one field without taking screen space | — | — | `leads.filter.assignee.tooltip` |
| `rp_leads` | `RepeatingPanel` (standard) of `Card` | Each lead has several facts and actions, more than a `ListItem` holds | — | — | — |
| `lnk_contact` | `Link` | Opens the person's record | — | — | `leads.contact.tooltip` |
| `chip_urgent` | `Chip` (assist) with icon | Marks an urgent lead with a word and icon | — | — | — |
| `text_summary` | `Text` | What was asked | body-medium | — | — |
| `dd_stage` | `DropdownMenu` (outlined) | “Stage”: moving a stage is one choice, picked in one field without taking screen space | — | — | `lead.stage.tooltip` |
| `dd_owner` | `DropdownMenu` (outlined) | “Assigned to”: one of the team, picked in one field without taking screen space | — | — | `lead.assign.tooltip` |
| `txt_next` | `TextBox` (outlined) | One line for “Next action”, with the label and `error` state built in | — | — | `lead.next.tooltip` |
| `dp_next` | `DatePicker` | “Next action date” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `lead.next_date.tooltip` |
| `btn_save` | `Button` (outlined) | Outlined: “Save” repeats on every lead, so it is not filled | — | — | `common.save.button.tooltip` |
| `btn_archive` | `Button` (text) | Text button: “Archive” is a side action, kept quiet | — | — | `lead.archive.button.tooltip` |
| `btn_contacts` | `Button` (outlined) | The empty state's action | — | — | `leads.contacts.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| cards | `leads` | `name`, `urgency`, `summary`, `source`, `stage`, `assigned_to_id`, `next_action`, `next_action_at`, `service_key` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load, stage, assignee | `form_show`, `tabs_stage_change`, `dd_assignee_change` | `list_leads`, `list_team_members` | The leads |
| Move stage | `dd_stage_change` | `move_lead_stage` | Moved and written to the timeline |
| Assign | `dd_owner_change` | `assign_lead` | Assigned |
| Save next action | `btn_save_click` | `set_next_action` | Saved |
| Archive | `btn_archive_click` | `archive_lead` | Leaves the list |
| Open contact | `lnk_contact_click` | none | `crm.ContactForm` opens |
| Go to contacts | `btn_contacts_click` | none | `crm.ContactListForm` opens |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:filter_alt` |
| Heading | `leads.empty.heading` |
| Body text | `leads.empty.body` |
| Primary action | `btn_contacts` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | own |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `leads.title` | Leads |
| `leads.stage.tabs.tooltip` | Choose a stage. |
| `lead.stage.new_enquiry` | New enquiry |
| `lead.stage.responded` | Responded |
| `lead.stage.meeting_booked` | Meeting booked |
| `lead.stage.proposal_quote` | Proposal or quote |
| `lead.stage.won` | Won |
| `lead.stage.lost_not_fit` | Lost or not a fit |
| `lead.stage.stalled` | Stalled |
| `leads.filter.assignee.tooltip` | Show one person's leads. |
| `leads.filter.assignee.label` | Assigned to |
| `leads.contact.tooltip` | Open the contact. |
| `lead.urgent` | Urgent |
| `lead.stage.tooltip` | Move to another stage. |
| `lead.stage.label` | Stage |
| `lead.assign.tooltip` | Who looks after this lead. |
| `lead.assign.label` | Assigned to |
| `lead.next.tooltip` | What to do next. |
| `lead.next.label` | Next action |
| `lead.next_date.tooltip` | When to do it. |
| `lead.next_date.label` | Next action date |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `lead.archive.button.tooltip` | Take this lead off the list. |
| `lead.archive.button` | Archive |
| `leads.contacts.button.tooltip` | Open the contact list. |
| `leads.contacts.button` | Go to contacts |
| `leads.empty.heading` | No leads at this stage |
| `leads.empty.body` | New enquiries appear here by themselves. |
| `help.process.leads` | Work your leads |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.leads` | `leads_stages` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-20 | Moving a lead on |
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-016\screens.md` > ImportForm

Lines 396 to 483. Whole form

~~~~
## ImportForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `crm.ImportForm` |
| Purpose | Add many contacts from a CSV file, matching the columns |
| Screen type and width | Editor, 900px |
| Layout | `layouts.AdminLayout` |
| Route | `/contacts/import` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `text_help` | `Text` | Says what file is needed | body-medium | — | — |
| `fu_file` | `FileLoader` | “CSV file” opens the device's file chooser | — | — | `import.file.tooltip` |
| `rp_mapping` | `RepeatingPanel` (standard) of `DropdownMenu` | “Field”: one choice of field for each column of the file, picked in one field without taking screen space | — | — | `import.map.tooltip` |
| `cb_consent` | `Checkbox` | Shown only where the product sends marketing | — | — | `import.consent.tooltip` |
| `btn_import` | `Button` (filled) | Filled: “Import” is the main action | — | — | `import.run.button.tooltip` |
| `lpi_run` | `LinearProgressIndicator` | Shows the background task is running | — | — | — |
| `hdg_result` | `Heading` | Counts of added, matched and refused rows | title-medium | — | — |
| `dg_refused` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| mapping choices | `contacts` | `first_name`, `last_name`, `email`, `phone`, `company`, `tags` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Choose a file | `fu_file_change` | none | Its columns are listed for matching |
| Import | `btn_import_click` | `import_contacts` | Progress, then the counts and refused rows |

### 5. Empty State

No empty state: the form asks for input and lists no data.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `import.title` | Import contacts |
| `import.intro.body` | Choose a CSV file with a header row. People already in your contacts are matched, not doubled. |
| `import.file.tooltip` | The file to import. |
| `import.file.label` | CSV file |
| `import.map.tooltip` | What this column holds. |
| `import.map.label` | Field |
| `import.map.skip` | Do not import |
| `import.consent.tooltip` | Only tick if these people agreed. |
| `import.consent` | I hold marketing consent for this list |
| `import.run.button.tooltip` | Start importing. |
| `import.run.button` | Import |
| `import.refused.row.column` | Row |
| `import.refused.reason.column` | Reason |
| `import.result.message` | {created} added, {matched} matched, {refused} refused. |
| `import.file.error` | This file is not a CSV we can read. |
| `import.paused.error` | Imports are paused. Contact support@mybizz.live. |
| `help.process.contacts_import` | Import your contacts |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.contacts_import` | `contacts_import` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-20 | Import |
| UF-02 | The wizard's contact import step uses this form |
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-016\screens.md` > MergeForm

Lines 485 to 575. Whole form

~~~~
## MergeForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `crm.MergeForm` |
| Purpose | Join two records of one person |
| Screen type and width | Editor, 900px |
| Layout | `layouts.AdminLayout` |
| Route | `/contacts/{contact_id}/merge` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `text_help` | `Text` | Says what happens | body-medium | — | — |
| `hdg_keep` | `Heading` | The record that stays | title-medium | — | — |
| `srch_other` | `SearchBar` | Finds the second record. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `merge.search.tooltip` |
| `li_other` | `ListItem` | Shows the chosen second record with its email and phone | — | — | — |
| `btn_merge` | `Button` (filled) | Filled: “Merge” is the main action | — | — | `merge.run.button.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog` | Confirms, as a merge cannot be undone | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| records | `contacts` | `first_name`, `last_name`, `email`, `phone` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_contact` | The kept record shows |
| Search | `srch_other_change` | `list_contacts` | Matches to choose |
| Merge | `btn_merge_click` | `merge_contacts` | After confirmation the records are joined and the kept one opens |
| Cancel | `btn_cancel_click` | none | Back to the contact |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:person_search` |
| Heading | `merge.empty.heading` |
| Body text | `merge.empty.body` |
| Primary action | `srch_other` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `merge.title` | Merge contacts |
| `merge.intro.body` | The second record moves into the first and is removed. The strictest contact rules are kept. |
| `merge.keep` | Keep |
| `merge.search.tooltip` | Find the other record of this person. |
| `merge.search.placeholder` | Find the second record |
| `merge.run.button.tooltip` | Join the two records. |
| `merge.run.button` | Merge |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `merge.empty.heading` | Choose the second record |
| `merge.empty.body` | Search by name, email or phone. |
| `merge.confirm.body` | Merge {other} into {keep}? This cannot be undone. |
| `merge.two_accounts.error` | Both records have a customer account, so they cannot be merged. |
| `common.confirm.button` | Confirm |
| `help.process.contacts_merge` | Merge duplicate contacts |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.contacts_merge` | `contacts_merge` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-20 | Merge |
~~~~
