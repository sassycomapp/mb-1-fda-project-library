---
title: "shared-f-016-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-2a272ca1"
type: record
aliases: ["mb-2a272ca1"]
---
# shared-f-016 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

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
| `btn_export` | `Button` (outlined) | Outlined: “Export” ranks below the main action (Owner and Manager); with no contact chosen it exports every contact that matches the search and the filter | — | — | `contacts.export.button.tooltip` |
| `btn_download` | `Button` (outlined) | Outlined: “Download” ranks below the main action; shown once an export is ready | — | — | `data.download.button.tooltip` |
| `srch_search` | `SearchBar` | The theme's own search field with a suggestion view. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `contacts.search.tooltip` |
| `dd_status` | `DropdownMenu` (outlined) | “Status”: one of three statuses, picked in one field without taking screen space | — | — | `contacts.filter.status.tooltip` |
| `dg_contacts` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `cb_select` | `Checkbox` | Chooses rows to export | — | — | `contacts.select.tooltip` |
| `lnk_name` | `Link` | Opens the record from its name; a button in every row would be noisy | — | — | `contacts.open.tooltip` |
| `ibtn_prev` | `IconButton`, `label` `common.previous.button` | Paging | — | — | `common.previous.tooltip` |
| `ibtn_next` | `IconButton`, `label` `common.next.button` | Paging | — | — | `common.next.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| grid rows | `contacts` | `first_name`, `last_name`, `email`, `phone`, `status`, `last_contact_date` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load, search, filter, page | `form_show`, `srch_search_change`, `srch_search_search`, `dd_status_change`, `ibtn_next_click`, `ibtn_prev_click` | `list_contacts` | The matching contacts. The names found are the search field's `suggestions`, which a phone shows while the field is open |
| Open | `lnk_name_click` | none | `crm.ContactForm` opens |
| Add | `btn_add_click` | none | An empty `crm.ContactForm` opens |
| Import | `btn_import_click` | none | `crm.ImportForm` opens |
| Export | `btn_export_click` | `export_contacts` | After a fresh sign-in, `contacts.export.ready.message` shows and `btn_download` appears |
| Download the export | `btn_download_click` | none | The file downloads from the signed link, valid 24 hours |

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
| `contacts.export.button.tooltip` | Download the chosen contacts as CSV, or all of them. |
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
| `data.download.button.tooltip` | Download the export. |
| `data.download.button` | Download |
| `help.process.contacts_find` | Find and add contacts |
| `help.process.contacts_export` | Export contacts |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.contacts_find` | `contacts_overview` |
| `help.process.contacts_export` | `contacts_export` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-20 | The list the team works from |

## ContactForm

Staff see the record and add notes; the fields are read-only and the buttons they may not use are hidden. A new record shows the details only; the timeline, “Merge” and “Delete” show once it is saved. Where the product takes payments, the totals are shown in the details.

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
| `sw_dnc` | `Switch`, `label` `contact.dnc.label`, beside a `Text` | An on or off setting; the `Text` shows its name and the `label` gives it to screen readers | — | — | `contact.dnc.tooltip` |
| `text_opt_out` | `Text` with icon | Shows an email opt-out | body-medium | — | — |
| `assist_sentiment` | `components.AssistButton` | The AI summary of the person, where the product has the assist | — | — | — |
| `card_timeline` | `Card` with `CardContentContainer` | Keeps everything about “Timeline” together as one subject | — | — | — |
| `hdg_timeline` | `Heading` | Names the “Timeline” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_note` | `TextArea` (outlined) | “Add a note” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `contact.note.tooltip` |
| `btn_note` | `Button` (outlined) | Outlined: “Add note” ranks below the main action | — | — | `contact.note.button.tooltip` |
| `rp_timeline` | `RepeatingPanel` (standard) of `ListItem` | Each event is a headline with supporting text and an icon; the headline is `contact.event.*`, with the channel `contact.channel.*`, and who did it `contact.actor.*` | — | — | — |
| `btn_earlier` | `Button` (text) | Text button: “Show earlier” is a side action, kept quiet | — | — | `contact.earlier.button.tooltip` |
| `btn_merge` | `Button` (outlined) | Outlined: “Merge” ranks below the main action (Owner and Manager) | — | — | `contact.merge.button.tooltip` |
| `btn_delete` | `Button` (text) | Text button: “Delete” is a side action, kept quiet (destructive, Owner only) | — | — | `contact.delete.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `contact.delete.title` | Confirms a deletion | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: “Delete” is the main action of the dialog | — | — | `contact.delete.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `common.cancel.button.tooltip` |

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
| Ask before deleting | `btn_delete_click` | none | `dlg_confirm` opens |
| Delete | `btn_do_click` | `delete_contact` | Removed, and the contact list opens |
| Keep the contact | `btn_do_cancel_click` | none | The dialog closes and nothing changes |

Errors of this form:

- On `txt_email`: `email_in_use` `contact.email_in_use.error`; neither an email nor a phone number, `contact.need_one.error`.
- On the field it names: `field_invalid` `common.field.invalid.error`.
- On `txt_note`: `empty` `contact.note.empty.error`.
- In a `Snackbar`: `has_records` `contact.has_records.error`. When “Do not contact” is not saved, the switch goes back to its old position.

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
| `contact.email_in_use.error` | Another contact has this email. Use another one, or merge the two contacts. |
| `contact.has_records.error` | This contact has bookings or invoices and cannot be deleted. Use a data request to erase the person. |
| `contact.delete.body` | Delete {name} and their history? |
| `common.delete.button` | Delete |
| `help.process.contact_record` | Keep a contact up to date |
| `help.process.do_not_contact` | Stop messages to a person |
| `contact.delete.title` | Delete contact |
| `contact.note.empty.error` | Write the note first. |
| `common.field.invalid.error` | This value was not accepted. Check it and try again. |
| `common.cancel.button` | Cancel |
| `common.cancel.button.tooltip` | Close without saving. |
| `contact.event.contact_created` | Contact added |
| `contact.event.update_suggested` | Change suggested |
| `contact.event.booking` | Booking |
| `contact.event.no_show` | Did not attend |
| `contact.event.order` | Order |
| `contact.event.payment` | Payment |
| `contact.event.refund` | Refund |
| `contact.event.membership` | Membership |
| `contact.event.quote` | Quote |
| `contact.event.review` | Review |
| `contact.event.note` | Note |
| `contact.event.stage_move` | Lead stage changed |
| `contact.event.consent` | Consent changed |
| `contact.event.contacts_merged` | Contacts merged |
| `contact.event.checkin` | Check-in |
| `contact.event.work_order` | Work order |
| `contact.event.package` | Package |
| `contact.event.email_bounced` | Email could not be delivered |
| `contact.event.email_complained` | Email marked as spam |
| `contact.event.message_in` | Message received |
| `contact.event.message_out` | Message sent |
| `contact.channel.email` | Email |
| `contact.channel.webform` | Web form |
| `contact.channel.webchat` | Website chat |
| `contact.channel.whatsapp` | WhatsApp |
| `contact.channel.sms` | SMS |
| `contact.actor.user` | Team member |
| `contact.actor.ai` | AI |
| `contact.actor.system` | Automatic |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.contact_record` | `contact_record` |
| `help.process.do_not_contact` | `contact_do_not_contact` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-20 | The record and its timeline |

## LeadsForm

Staff see and change only their own leads, so `dd_assignee` and `dd_owner` are hidden from them. The team members offered in the assignee lists come from `list_team_members`.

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

### 3. Data

| Element | Table | Column |
|---|---|---|
| cards | `leads` | `name`, `urgency`, `summary`, `stage`, `assigned_to_id`, `next_action`, `next_action_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load, stage, assignee | `form_show`, `tabs_stage_change`, `dd_assignee_change` | `list_leads`, `list_team_members` | The leads |
| Move stage | `dd_stage_change` | `move_lead_stage` | Moved and written to the timeline |
| Assign | `dd_owner_change` | `assign_lead` | Assigned |
| Save next action | `btn_save_click` | `set_next_action` | Saved |
| Show more | `btn_more_click` | `list_leads` | The next 50 leads |
| Archive | `btn_archive_click` | `archive_lead` | Leaves the list |
| Open contact | `lnk_contact_click` | none | `crm.ContactForm` opens |
| Go to contacts | `btn_contacts_click` | none | `crm.ContactListForm` opens |

Errors of this form:

- In a `Snackbar`: `stage_invalid` `lead.stage.error`; the lead shows its true stage again.

After each change a `Snackbar` shows `lead.saved.message`, and after an archive `lead.archived.message`.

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
| `leads.more.button.tooltip` | Load more leads. |
| `leads.more.button` | Show more |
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
| `lead.stage.error` | This lead has changed. Look at its stage and try again. |
| `lead.saved.message` | Saved. |
| `lead.archived.message` | Lead archived. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.leads` | `leads_stages` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-20 | Moving a lead on |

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
| `fu_file` | `FileLoader`, `file_types` `.csv` | “CSV file” opens the device's file chooser | — | — | `import.file.tooltip` |
| `text_file_error` | `Text` with icon `mi:error`, `live` True | Says why a file was refused; hidden until then | body-small | — | — |
| `rp_mapping` | `RepeatingPanel` (standard) of `DropdownMenu` | “Field”: one choice of field for each column of the file, picked in one field without taking screen space | — | — | `import.map.tooltip` |
| `cb_consent` | `Checkbox` | Shown only where the product sends marketing | — | — | `import.consent.tooltip` |
| `btn_import` | `Button` (filled) | Filled: “Import” is the main action | — | — | `import.run.button.tooltip` |
| `lpi_run` | `LinearProgressIndicator` | Shows the background task is running | — | — | — |
| `text_result` | `Text`, `live` True | Counts of added, matched and refused rows; a screen reader speaks them when they appear | body-large | — | — |
| `dg_refused` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table; the reason is `import.refused.*` | — | mobile | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| mapping choices | `contacts` | `first_name`, `last_name`, `email`, `phone`, `company`, `tags` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Choose a file | `fu_file_change` | none | Its columns are listed for matching, each with the field that fits its name already chosen. “Import” is enabled once a column holds the email or the phone number |
| Import | `btn_import_click` | `import_contacts` | Progress, then the counts and refused rows |

Errors of this form:

- In `text_file_error`: `file_invalid` `import.file.error`, `imports_paused` `import.paused.error`.

Nothing is loaded with the page: it starts with the choice of a file.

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
| `import.file.error` | This file cannot be read. Save it as CSV with a header row and choose it again. |
| `import.paused.error` | Imports are paused. Contact support@mybizz.live. |
| `help.process.contacts_import` | Import your contacts |
| `import.refused.no_contact` | No email address and no phone number |
| `import.refused.email` | The email address is not valid |
| `import.refused.phone` | The phone number is not valid |
| `import.refused.other` | This row could not be read |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.contacts_import` | `contacts_import` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-20 | Import |
| UF-02 | The wizard's contact import step uses this form |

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
| `btn_cancel` | `Button` (outlined) | Outlined: closes without doing anything | — | — | `common.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `merge.title` | Confirms, as a merge cannot be undone | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: “Merge” is the main action of the dialog | — | — | `merge.run.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `common.cancel.button.tooltip` |
| `btn_contacts` | `Button` (outlined) | The empty state's action; outlined, as “Merge” is the main action | — | — | `merge.contacts.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| records | `contacts` | `first_name`, `last_name`, `email`, `phone` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_contact` | The kept record shows |
| Search | `srch_other_change` | `list_contacts` | Matches to choose |
| Choose the second record | `srch_other_search` | none | `li_other` shows it and “Merge” is enabled |
| Ask before merging | `btn_merge_click` | none | `dlg_confirm` opens |
| Merge | `btn_do_click` | `merge_contacts` | The records are joined and the kept one opens |
| Do not merge | `btn_do_cancel_click` | none | The dialog closes and nothing changes |
| Cancel | `btn_cancel_click` | none | Back to the contact |
| Go back to the list | `btn_contacts_click` | none | `crm.ContactListForm` opens |

Errors of this form:

- In a `Snackbar`: `same_contact` `merge.same.error`, `two_accounts` `merge.two_accounts.error`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:person_search` |
| Heading | `merge.empty.heading` |
| Body text | `merge.empty.body` |
| Primary action | `btn_contacts` |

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
| `help.process.contacts_merge` | Merge duplicate contacts |
| `merge.same.error` | This is the same record. Choose another one. |
| `merge.contacts.button` | Back to contacts |
| `merge.contacts.button.tooltip` | Find the record in your contacts. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.contacts_merge` | `contacts_merge` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-20 | Merge |
