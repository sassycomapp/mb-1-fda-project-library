---
title: "shared-f-031-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-e6d62dec"
type: record
aliases: ["mb-e6d62dec"]
---
# shared-f-031 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## ServicesForm

Where the product takes payments, payment option, deposit and refund fields are added; group services, rooms and images only where the product has them.

### 1. Form

| Item | Value |
|---|---|
| Module path | `services.ServicesForm` |
| Purpose | The services that can be booked, and each one's settings |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/services` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `btn_add` | `Button` (filled) | Filled: “Add service” is the main action | — | — | `services.add.button.tooltip` |
| `dg_services` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `lnk_name` | `Link` | Opens the service from its name | — | — | `services.open.tooltip` |
| `dlg_service` | `Dialog`, `full_screen` on a narrow window, headline `services.editor.title` | A long editor that keeps the list in place | — | — | — |
| `txt_name` | `TextBox` (outlined) | One line for “Name”, with the label and `error` state built in | — | — | `service.name.tooltip` |
| `txt_description` | `TextArea` (outlined) | “Description” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `service.description.tooltip` |
| `assist_description` | `components.AssistButton` | Writes the description with AI | — | — | — |
| `txt_category` | `TextBox` (outlined) | One line for “Category”, with the label and `error` state built in | — | — | `service.category.tooltip` |
| `txt_duration` | `TextBox` (outlined) | One line for “Length in minutes”, with the label and `error` state built in; `type` number gives the number keyboard | — | — | `service.duration.tooltip` |
| `txt_price` | `TextBox` (outlined) | One line for “Price”, with the label and `error` state built in; `type` number gives the number keyboard | — | — | `service.price.tooltip` |
| `cb_meeting` | `Checkbox`, one for each meeting type | Several may be chosen | — | — | `service.meeting.tooltip` |
| `text_meeting_error` | `Text` with icon `mi:error`, `live` True | Says that a video call needs a link; hidden until then | body-medium | — | — |
| `hdg_people` | `Heading` | Names the group of team members below it, `service.people` | title-medium | — | — |
| `cb_practitioners` | `Checkbox`, one for each team member who takes bookings | Several may be chosen | — | — | `service.people.tooltip` |
| `txt_buffer` | `TextBox` (outlined) | One line for “Gap after, minutes”, with the label and `error` state built in; `type` number gives the number keyboard | — | — | `service.buffer.tooltip` |
| `txt_travel` | `TextBox` (outlined) | One line for “Travel time, minutes”, with the label and `error` state built in; `type` number gives the number keyboard | — | — | `service.travel.tooltip` |
| `txt_notice` | `TextBox` (outlined) | One line for “Shortest notice, hours”, with the label and `error` state built in; `type` number gives the number keyboard | — | — | `service.notice.tooltip` |
| `txt_window` | `TextBox` (outlined) | One line for “Book ahead, days”, with the label and `error` state built in; `type` number gives the number keyboard | — | — | `service.window.tooltip` |
| `txt_cancel` | `TextBox` (outlined) | One line for “Free cancellation, hours before”, with the label and `error` state built in; `type` number gives the number keyboard | — | — | `service.free_cancel.tooltip` |
| `dd_intake` | `DropdownMenu` (outlined) | “Questions form”: one saved form, picked in one field without taking screen space | — | — | `service.intake.tooltip` |
| `sw_active` | `Switch`, `label` `service.active.label`, beside a `Text` | An on or off setting; the `Text` shows its name and the `label` gives it to screen readers | — | — | `service.active.tooltip` |
| `card_intake` | `Card` with `CardContentContainer` | Keeps everything about “Questions form” together as one subject | — | — | — |
| `hdg_intake` | `Heading` | Names the “Questions form” panel, as `Card` has no title of its own | title-medium | — | — |
| `dd_form` | `DropdownMenu` (outlined) | “Form to change”: one of the saved forms, or a new one | — | — | `intake.form.tooltip` |
| `txt_form_name` | `TextBox` (outlined) | One line for “Form name”, with the label and `error` state built in | — | — | `intake.name.tooltip` |
| `rp_fields` | `RepeatingPanel` (standard) of rows with a `TextBox`, a `DropdownMenu` and `ibtn_remove_field` | One row for each question: its words, its kind of answer and, for a choice, `txt_choices` | — | — | `intake.field.tooltip` |
| `txt_choices` | `TextBox` (outlined) in the row | The choices, separated by commas; shown for the kind “Choice” | — | — | `intake.choices.tooltip` |
| `ibtn_remove_field` | `IconButton`, `label` `intake.remove.button`, in the row | A small control on each question | — | — | `intake.remove.button.tooltip` |
| `btn_add_field` | `Button` (text) | Text button: “Add question” is a side action, kept quiet | — | — | `intake.add.button.tooltip` |
| `btn_save_intake` | `Button` (outlined) | Outlined: “Save questions” ranks below the main action | — | — | `intake.save.button.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `btn_cancel` | `Button` (outlined) | Outlined: closes without doing anything | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| grid and editor | `services` | `name`, `description`, `category`, `duration_minutes`, `price`, `meeting_types`, `practitioners`, `buffer_minutes`, `travel_buffer_minutes`, `min_notice_hours`, `max_days_ahead`, `free_cancel_hours`, `intake_schema_id`, `is_active` |
| questions form | `booking_metadata_schemas` | `schema_name`, `booking_type`, `field_definitions`, `is_active` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `list_services` | The services, their forms and who can deliver them |
| Add or open | `btn_add_click`, `lnk_name_click` | none | The editor opens |
| Save | `btn_save_click` | `save_service` | Saved, or the refused fields |
| Save questions | `btn_save_intake_click` | `save_intake_form` | Saved and selectable |
| Add a question | `btn_add_field_click` | none | An empty question row is added |
| Cancel | `btn_cancel_click` | none | The editor closes and nothing is saved |
| Choose a form to change | `dd_form_change` | none | Its name and questions show, or an empty form |
| Remove a question | `ibtn_remove_field_click` | none | The row goes; nothing is stored until “Save questions” |

Errors of this form:

- `save_service` and `save_intake_form` `invalid`: each refused field shows `common.invalid.error` and the first one takes the focus; a video call without a link shows `service.video.error` in `text_meeting_error`.
- After a save a `Snackbar` shows `services.saved.message` or `intake.saved.message`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:design_services` |
| Heading | `services.empty.heading` |
| Body text | `services.empty.body` |
| Primary action | `btn_add` |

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
| `services.title` | Services |
| `services.add.button.tooltip` | Make a new bookable service. |
| `services.add.button` | Add service |
| `services.grid.name.column` | Service |
| `services.grid.duration.column` | Length |
| `services.grid.price.column` | Price |
| `services.grid.active.column` | Offered |
| `services.open.tooltip` | Change this service. |
| `services.editor.title` | Service |
| `service.name.tooltip` | What customers see. |
| `service.name.label` | Name |
| `service.description.tooltip` | What the service is. |
| `service.description.label` | Description |
| `service.category.tooltip` | Groups services on your booking page. |
| `service.category.label` | Category |
| `service.duration.tooltip` | How long one booking lasts. |
| `service.duration.label` | Length in minutes |
| `service.price.tooltip` | Shown to customers as text; nothing is charged. |
| `service.price.label` | Price |
| `service.meeting.tooltip` | How this service happens. |
| `meeting.at_business` | At our place |
| `meeting.at_customer` | At your address |
| `meeting.video` | Video call |
| `meeting.phone` | Phone call |
| `service.people.tooltip` | Who can take this booking. |
| `service.people` | Who takes bookings |
| `service.buffer.tooltip` | Free time kept after a booking. |
| `service.buffer.label` | Gap after, minutes |
| `service.travel.tooltip` | Kept free before and after visits. |
| `service.travel.label` | Travel time, minutes |
| `service.notice.tooltip` | How soon a booking can be made. |
| `service.notice.label` | Shortest notice, hours |
| `service.window.tooltip` | How far ahead people can book. |
| `service.window.label` | Book ahead, days |
| `service.free_cancel.tooltip` | Until when customers can cancel themselves. |
| `service.free_cancel.label` | Free cancellation, hours before |
| `service.intake.tooltip` | Questions asked when booking. |
| `service.intake.label` | Questions form |
| `service.active.tooltip` | Turn off to stop new bookings. |
| `service.active.label` | Offered to customers |
| `service.intake.title` | Questions form |
| `intake.name.tooltip` | A name for this set of questions. |
| `intake.name.label` | Form name |
| `intake.field.tooltip` | A question and its kind of answer. |
| `intake.question` | Question |
| `intake.kind` | Answer type |
| `intake.kind.text` | Short text |
| `intake.kind.long` | Long text |
| `intake.kind.choice` | Choice |
| `intake.add.button.tooltip` | Add another question. |
| `intake.add.button` | Add question |
| `intake.save.button.tooltip` | Save this set of questions. |
| `intake.save.button` | Save questions |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `services.empty.heading` | No services yet |
| `services.empty.body` | Add what customers can book. |
| `services.saved.message` | Service saved. |
| `service.video.error` | A video call needs a connected calendar or a meeting link for each person. |
| `common.invalid.error` | Check this field. |
| `help.process.service_add` | Set up a service |
| `intake.form.label` | Form to change |
| `intake.form.tooltip` | Choose a saved form, or make a new one. |
| `intake.form.new` | New form |
| `intake.choices.label` | Choices |
| `intake.choices.tooltip` | Separate the choices with commas. |
| `intake.remove.button` | Remove question |
| `intake.remove.button.tooltip` | Take this question out of the form. |
| `intake.saved.message` | Questions saved. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.service_add` | `services_add` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | Setting services |
| UF-02 | The wizard's services step |

## AvailabilityForm

Admin and Staff see and change only their own hours.

### 1. Form

| Item | Value |
|---|---|
| Module path | `bookings.AvailabilityForm` |
| Purpose | A team member's weekly hours and dates that differ |
| Screen type and width | Editor, 900px |
| Layout | `layouts.AdminLayout` |
| Route | `/availability` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `dd_person` | `DropdownMenu` (outlined) | “Team member”: one of the team; Owner and Manager only, picked in one field without taking screen space | — | — | `availability.person.tooltip` |
| `rp_week` | `RepeatingPanel` (standard) of weekday rows | Seven days, each with one or more sets of hours; a second set leaves a break between the two | — | — | — |
| `sw_day` | `Switch`, `label` the day's name | Open or closed that day; the two times show only while it is on | — | — | `availability.day.tooltip` |
| `tp_start` | `TimePicker` | “From” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.start.tooltip` |
| `tp_end` | `TimePicker` | “To” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.end.tooltip` |
| `ibtn_add_hours` | `IconButton`, `label` `hours.add.button`, in the day's row | A small control on each day; adds a second set of hours, for a break such as lunch | — | — | `hours.add.button.tooltip` |
| `ibtn_remove_hours` | `IconButton`, `label` `hours.remove.button`, on each set after the first | A small control on the set it takes away | — | — | `hours.remove.button.tooltip` |
| `btn_save_hours` | `Button` (filled) | Filled: “Save hours” is the main action | — | — | `availability.save.button.tooltip` |
| `card_exceptions` | `Card` with `CardContentContainer` | Keeps everything about “Days that differ” together as one subject | — | — | — |
| `hdg_exceptions` | `Heading` | Names the “Days that differ” panel, as `Card` has no title of its own | title-medium | — | — |
| `dp_date` | `DatePicker` | “Date” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.exception.date.tooltip` |
| `sw_available` | `Switch`, `label` `availability.exception.available.label`, beside a `Text` | An on or off setting; the `Text` shows its name and the `label` gives it to screen readers | — | — | `availability.exception.available.tooltip` |
| `tp_ex_start` | `TimePicker` | “From” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.exception.start.tooltip` |
| `tp_ex_end` | `TimePicker` | “To” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.exception.end.tooltip` |
| `txt_reason` | `TextBox` (outlined) | One line for “Reason”, with the label and `error` state built in | — | — | `availability.exception.reason.tooltip` |
| `btn_add_exception` | `Button` (outlined) | Outlined: “Add date” ranks below the main action | — | — | `availability.exception.add.button.tooltip` |
| `rp_exceptions` | `RepeatingPanel` (standard) of `ListItem` | One row for each date | — | — | — |
| `ibtn_remove` | `IconButton`, `label` `availability.exception.remove.button`, in the row | A small control on each date | — | — | `availability.exception.remove.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| weekly rows | `availability_rules` | `practitioner_id`, `day_of_week`, `start_time`, `end_time`, `is_active` |
| dates | `availability_exceptions` | `practitioner_id`, `exception_date`, `start_time`, `end_time`, `is_available`, `reason` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_availability` | Hours and dates |
| Save hours | `btn_save_hours_click` | `save_availability` | Saved |
| Add a date | `btn_add_exception_click` | `save_exception` | Listed and left out of slots |
| Choose a person | `dd_person_change` | `get_availability` | That person's hours |
| List the team | `form_show` | `list_team_members`, for an Owner or a Manager | The choices |
| Remove a date | `ibtn_remove_click` | `save_exception` | The date goes from the list and the weekly hours apply again |
| Add a set of hours | `ibtn_add_hours_click` | none | An empty “From” and “To” show under the first; stored with “Save hours” |
| Remove a set of hours | `ibtn_remove_hours_click` | none | The set goes; stored with “Save hours” |

Errors of this form:

- `save_availability` `invalid`: the end time of each refused day shows `availability.time.error`, or `hours.overlap.error` where two sets of one day overlap.
- `save_exception` `invalid`: an empty date shows `availability.date.error`, a wrong end time `availability.time.error`.
- After a save a `Snackbar` shows `availability.saved.message`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:schedule` |
| Heading | `availability.empty.heading` |
| Body text | `availability.empty.body` |
| Primary action | `btn_save_hours` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | own |
| Staff | own |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `availability.title` | Availability |
| `availability.person.tooltip` | Whose hours to change. |
| `availability.person.label` | Team member |
| `weekday.mon` | Monday |
| `weekday.tue` | Tuesday |
| `weekday.wed` | Wednesday |
| `weekday.thu` | Thursday |
| `weekday.fri` | Friday |
| `weekday.sat` | Saturday |
| `weekday.sun` | Sunday |
| `availability.day.tooltip` | Turn this day on or off. |
| `availability.start.tooltip` | When the day starts. |
| `availability.start.label` | From |
| `availability.end.tooltip` | When the day ends. |
| `availability.end.label` | To |
| `availability.save.button.tooltip` | Save the weekly hours. |
| `availability.save.button` | Save hours |
| `availability.exceptions.title` | Days that differ |
| `availability.exception.date.tooltip` | The day that differs. |
| `availability.exception.date.label` | Date |
| `availability.exception.available.tooltip` | Off blocks the time. |
| `availability.exception.available.label` | Open on this day |
| `availability.exception.start.tooltip` | Leave empty for the whole day. |
| `availability.exception.start.label` | From |
| `availability.exception.end.tooltip` | Leave empty for the whole day. |
| `availability.exception.end.label` | To |
| `availability.exception.reason.tooltip` | A note for your team. |
| `availability.exception.reason.label` | Reason |
| `availability.exception.add.button.tooltip` | Save this date. |
| `availability.exception.add.button` | Add date |
| `availability.empty.heading` | No hours set |
| `availability.empty.body` | Switch on your working days so people can book. |
| `help.process.availability` | Set your working hours |
| `availability.exception.remove.button` | Remove date |
| `availability.exception.remove.button.tooltip` | Remove this date; the weekly hours apply. |
| `availability.time.error` | Choose an end time after the start time. |
| `availability.date.error` | Choose a date. |
| `availability.saved.message` | Saved. |
| `hours.add.button` | Add hours |
| `hours.add.button.tooltip` | Add hours after a break. |
| `hours.remove.button` | Remove hours |
| `hours.remove.button.tooltip` | Take these hours away. |
| `hours.overlap.error` | These hours overlap. Change the times. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.availability` | `availability_set` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | Setting hours |
| UF-02 | The wizard's team and calendars step |

## BookingTab

These rows have no practitioner: they limit every practitioner's slots.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.BookingTab` |
| Purpose | The business's opening hours and closures |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `hours` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `rp_week` | `RepeatingPanel` (standard) of weekday rows | Seven days, each with one or more sets of hours; a second set leaves a break between the two | — | — | — |
| `sw_day` | `Switch`, `label` the day's name | Open or closed that day; the two times show only while it is on | — | — | `hours.day.tooltip` |
| `tp_start` | `TimePicker` | “From” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.start.tooltip` |
| `tp_end` | `TimePicker` | “To” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.end.tooltip` |
| `ibtn_add_hours` | `IconButton`, `label` `hours.add.button`, in the day's row | A small control on each day; adds a second set of hours, for a break such as lunch | — | — | `hours.add.button.tooltip` |
| `ibtn_remove_hours` | `IconButton`, `label` `hours.remove.button`, on each set after the first | A small control on the set it takes away | — | — | `hours.remove.button.tooltip` |
| `btn_save_hours` | `Button` (filled) | Filled: “Save hours” is the main action | — | — | `hours.save.button.tooltip` |
| `card_exceptions` | `Card` with `CardContentContainer` | Keeps everything about “Days that differ” together as one subject | — | — | — |
| `hdg_exceptions` | `Heading` | Names the “Days that differ” panel, as `Card` has no title of its own | title-medium | — | — |
| `dp_date` | `DatePicker` | “Date” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.exception.date.tooltip` |
| `sw_available` | `Switch`, `label` `hours.exception.available.label`, beside a `Text` | An on or off setting; the `Text` shows its name and the `label` gives it to screen readers | — | — | `hours.exception.available.tooltip` |
| `tp_ex_start` | `TimePicker` | “From” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.exception.start.tooltip` |
| `tp_ex_end` | `TimePicker` | “To” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.exception.end.tooltip` |
| `txt_reason` | `TextBox` (outlined) | One line for “Reason”, with the label and `error` state built in | — | — | `hours.exception.reason.tooltip` |
| `btn_add_exception` | `Button` (outlined) | Outlined: “Add date” ranks below the main action | — | — | `hours.exception.add.button.tooltip` |
| `rp_exceptions` | `RepeatingPanel` (standard) of `ListItem` | One row for each date | — | — | — |
| `ibtn_remove` | `IconButton`, `label` `hours.exception.remove.button`, in the row | A small control on each date | — | — | `hours.exception.remove.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| weekly rows | `availability_rules` | `practitioner_id`, `day_of_week`, `start_time`, `end_time`, `is_active` |
| dates | `availability_exceptions` | `practitioner_id`, `exception_date`, `start_time`, `end_time`, `is_available`, `reason` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_availability` | Hours and dates |
| Save hours | `btn_save_hours_click` | `save_availability` | Saved |
| Add a date | `btn_add_exception_click` | `save_exception` | Listed and left out of slots |
| Remove a date | `ibtn_remove_click` | `save_exception` | The date goes from the list and the weekly hours apply again |
| Add a set of hours | `ibtn_add_hours_click` | none | An empty “From” and “To” show under the first; stored with “Save hours” |
| Remove a set of hours | `ibtn_remove_hours_click` | none | The set goes; stored with “Save hours” |

Errors of this form:

- `save_availability` `invalid`: the end time of each refused day shows `hours.time.error`, or `hours.overlap.error` where two sets of one day overlap.
- `save_exception` `invalid`: an empty date shows `hours.date.error`, a wrong end time `hours.time.error`.
- After a save a `Snackbar` shows `hours.saved.message`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:store` |
| Heading | `hours.empty.heading` |
| Body text | `hours.empty.body` |
| Primary action | `btn_save_hours` |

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
| `weekday.mon` | Monday |
| `weekday.tue` | Tuesday |
| `weekday.wed` | Wednesday |
| `weekday.thu` | Thursday |
| `weekday.fri` | Friday |
| `weekday.sat` | Saturday |
| `weekday.sun` | Sunday |
| `hours.day.tooltip` | Turn this day on or off. |
| `hours.start.tooltip` | When the day starts. |
| `hours.start.label` | From |
| `hours.end.tooltip` | When the day ends. |
| `hours.end.label` | To |
| `hours.save.button.tooltip` | Save the weekly hours. |
| `hours.save.button` | Save hours |
| `hours.exceptions.title` | Days that differ |
| `hours.exception.date.tooltip` | The day that differs. |
| `hours.exception.date.label` | Date |
| `hours.exception.available.tooltip` | Off blocks the time. |
| `hours.exception.available.label` | Open on this day |
| `hours.exception.start.tooltip` | Leave empty for the whole day. |
| `hours.exception.start.label` | From |
| `hours.exception.end.tooltip` | Leave empty for the whole day. |
| `hours.exception.end.label` | To |
| `hours.exception.reason.tooltip` | A note for your team. |
| `hours.exception.reason.label` | Reason |
| `hours.exception.add.button.tooltip` | Save this date. |
| `hours.exception.add.button` | Add date |
| `hours.empty.heading` | No hours set |
| `hours.empty.body` | Switch on the days you are open. |
| `help.process.opening_hours` | Set opening hours |
| `hours.exception.remove.button` | Remove date |
| `hours.exception.remove.button.tooltip` | Remove this date; the weekly hours apply. |
| `hours.time.error` | Choose an end time after the start time. |
| `hours.date.error` | Choose a date. |
| `hours.saved.message` | Saved. |
| `hours.add.button` | Add hours |
| `hours.add.button.tooltip` | Add hours after a break. |
| `hours.remove.button` | Remove hours |
| `hours.remove.button.tooltip` | Take these hours away. |
| `hours.overlap.error` | These hours overlap. Change the times. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.opening_hours` | `settings_hours` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The Hours tab |

## CalendarForm

Staff see only their own bookings and no team member choice. The status icon takes `theme:status-pending` for a pending booking and `theme:status-success` for a confirmed or completed one; the status word and icon are always shown. On a narrow window the calendar opens in the day view, otherwise in the week view.

### 1. Form

| Item | Value |
|---|---|
| Module path | `bookings.CalendarForm` |
| Purpose | See the bookings by month, week or day |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/calendar` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `btn_new` | `Button` (filled) | Filled: “New booking” is the main action (Owner, Manager and Admin) | — | — | `calendar.new.button.tooltip` |
| `btn_hours` | `Button` (outlined) | Outlined: “Working hours” ranks below the main action; every team role, as each person keeps their own hours | — | — | `calendar.hours.button.tooltip` |
| `bgrp_view` | `ButtonGroup` (single choice) | One of three views. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `calendar.view.tooltip` |
| `ibtn_prev` | `IconButton`, `label` `common.previous.button` | Moves back | — | — | `common.previous.tooltip` |
| `btn_today` | `Button` (text) | Jumps to today | — | — | `calendar.today.tooltip` |
| `ibtn_next` | `IconButton`, `label` `common.next.button` | Moves on | — | — | `common.next.tooltip` |
| `dd_person` | `DropdownMenu` (outlined) | “Team member”: one of the team, picked in one field without taking screen space | — | — | `calendar.person.tooltip` |
| `cb_cancelled` | `Checkbox` | Shows cancelled bookings | — | — | `calendar.cancelled.tooltip` |
| `grid_days` | `GridPanel` (standard) with a `RepeatingPanel` per day | The theme has no calendar or grid container | — | — | — |
| `chip_item` | `Chip` (assist) with icon | One booking or blocked time, small enough for a day cell | — | — | `calendar.item.tooltip` |
| `ibtn_add` | `IconButton`, `label` `calendar.add.button`, in each day and, in the week and day views, each empty hour | A named control that a keyboard reaches, where a click on an empty cell has none (Owner, Manager and Admin) | — | — | `calendar.add.button.tooltip` |
| `text_item_status` | `Text` with icon | The status icon beside the item; `icon_color` carries the status colour, which `Chip` has no property for | body-small | — | — |
| `tmr_refresh` | `Timer` (standard) | Refreshes every 60 seconds; the theme has none | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| items | `bookings` | `start_datetime`, `end_datetime`, `status`, `service_id`, `contact_id`, `practitioner_id` |
| blocked times | `availability_exceptions` | `exception_date`, `start_time`, `end_time` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| List the team | `form_show` | `list_team_members`, for an Owner, a Manager or an Admin | The person filter |
| Page load, view, move, filter, timer | `form_show`, `bgrp_view_change`, `ibtn_prev_click`, `ibtn_next_click`, `btn_today_click`, `dd_person_change`, `cb_cancelled_change`, `tmr_refresh_tick` | `get_calendar_items` | The period's items |
| Open a booking | `chip_item_click` | none | `bookings.BookingForm` opens |
| New booking | `btn_new_click` | none | `bookings.BookingForm` opens empty |
| New booking on a day | `ibtn_add_click` | none | `bookings.BookingForm` opens with that day, its team member and, in the week and day views, its hour filled in |
| Open the working hours | `btn_hours_click` | none | `bookings.AvailabilityForm` opens |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:event` |
| Heading | `calendar.empty.heading` |
| Body text | `calendar.empty.body` |
| Primary action | `btn_new` |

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
| `calendar.title` | Calendar |
| `calendar.new.button.tooltip` | Make a booking. |
| `calendar.new.button` | New booking |
| `calendar.view.tooltip` | Choose month, week or day. |
| `calendar.view.month` | Month |
| `calendar.view.week` | Week |
| `calendar.view.day` | Day |
| `common.previous.tooltip` | Earlier page. |
| `common.previous.button` | Previous |
| `calendar.today.tooltip` | Go to today. |
| `calendar.today.button` | Today |
| `common.next.tooltip` | Next page. |
| `common.next.button` | Next |
| `calendar.person.tooltip` | Show one person's bookings. |
| `calendar.person.label` | Team member |
| `calendar.cancelled.tooltip` | Show cancelled bookings too. |
| `calendar.cancelled` | Show cancelled |
| `weekday.mon` | Monday |
| `weekday.tue` | Tuesday |
| `weekday.wed` | Wednesday |
| `weekday.thu` | Thursday |
| `weekday.fri` | Friday |
| `weekday.sat` | Saturday |
| `weekday.sun` | Sunday |
| `calendar.item.tooltip` | Open this booking. |
| `booking.status.pending` | Pending |
| `booking.status.confirmed` | Confirmed |
| `booking.status.completed` | Completed |
| `booking.status.no_show` | Did not attend |
| `booking.status.cancelled` | Cancelled |
| `calendar.empty.heading` | Nothing booked |
| `calendar.empty.body` | Bookings for these days appear here. |
| `help.process.calendar` | Read and use the calendar |
| `calendar.add.button` | New booking at this time |
| `calendar.add.button.tooltip` | Make a booking here. |
| `calendar.hours.button` | Working hours |
| `calendar.hours.button.tooltip` | Set the hours people can book. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.calendar` | `calendar_overview` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | The calendar |

## BookingForm

Only the actions the status allows are shown. A new booking is made by an Owner, a Manager or an Admin; Staff open and act on their own bookings, and the address `/bookings/new` shows them the error page. The status icon takes `theme:status-pending` for a pending booking and `theme:status-success` for a confirmed or completed one; the status word and icon are always shown.

### 1. Form

| Item | Value |
|---|---|
| Module path | `bookings.BookingForm` |
| Purpose | Make a booking for a customer, or act on one |
| Screen type and width | Editor, 900px; a new booking runs in the layout's sidesheet |
| Layout | `layouts.AdminLayout` |
| Route | `/bookings/{booking_id}`; `/bookings/new` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `side_new` | The layout's sidesheet with `SidesheetContent` | A guided multi-step task (UI Standards section 8); for a change of time it shows the day, the free times and `btn_move_save` only | — | — | — |
| `dd_service` | `DropdownMenu` (outlined) | “Service”: one of the services, picked in one field without taking screen space | — | — | `booking.service.tooltip` |
| `dd_person` | `DropdownMenu` (outlined) | “Team member”: one of the team, or any available, picked in one field without taking screen space | — | — | `booking.person.tooltip` |
| `dp_day` | `DatePicker` | “Day” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `booking.day.tooltip` |
| `rp_slots` | `RepeatingPanel` (standard) of `Chip` (filter) | The free slots as quick choices | — | — | — |
| `text_slots_error` | `Text` with icon `mi:error`, `live` True | Says that the time was taken, or that the day has no free time; hidden until then | body-medium | — | — |
| `chip_slot` | `Chip` (filter) | One free time; a click chooses it | — | — | `booking.slot.tooltip` |
| `dd_meeting` | `DropdownMenu` (outlined) | “Meeting type”: the service's types, picked in one field without taking screen space | — | — | `booking.meeting.tooltip` |
| `txt_address` | `TextArea` (outlined) | “Customer's address” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `booking.address.tooltip` |
| `txt_first` | `TextBox` (outlined) | One line for “First name”, with the label and `error` state built in | — | — | `booking.first_name.tooltip` |
| `txt_email` | `TextBox` (outlined) | One line for “Email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `booking.email.tooltip` |
| `txt_phone` | `TextBox` (outlined) | One line for “Phone”, with the label and `error` state built in; `type` tel gives the number keyboard | — | — | `booking.phone.tooltip` |
| `rp_intake` | `RepeatingPanel` (standard) of `TextBox`, `TextArea` or `DropdownMenu` | The service's questions, each in the field of its kind of answer; the tooltip is on every field | — | — | `booking.intake.tooltip` |
| `txt_notes` | `TextArea` (outlined) | “Notes” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `booking.notes.tooltip` |
| `btn_create` | `Button` (filled) | Filled: “Book” is the main action of a new booking | — | — | `booking.create.button.tooltip` |
| `btn_move_save` | `Button` (filled) | Filled: “Move booking” is the main action while the time is changed; enabled once a time is chosen | — | — | `booking.move_save.button.tooltip` |
| `li_facts` | `ListItem` rows | Shows the facts of an existing booking | — | — | — |
| `text_status` | `Text` with icon | A short state with a word and an icon; `icon_color` carries the status colour, which `Chip` has no property for | body-medium | — | — |
| `btn_confirm` | `Button` (filled) | Filled: “Confirm” is the main action of a pending booking | — | — | `booking.confirm.button.tooltip` |
| `btn_complete` | `Button` (filled) | Filled: “Mark completed” is the main action of a confirmed booking | — | — | `booking.complete.button.tooltip` |
| `btn_no_show` | `Button` (outlined) | Outlined: “Did not attend” ranks below the main action | — | — | `booking.no_show.button.tooltip` |
| `btn_move` | `Button` (outlined) | Outlined: “Change time” ranks below the main action | — | — | `booking.move.button.tooltip` |
| `btn_repeat` | `Button` (outlined) | Outlined: “Repeat” ranks below the main action | — | — | `booking.repeat.button.tooltip` |
| `btn_cancel_booking` | `Button` (outlined) | Outlined: “Cancel booking” ranks below the main action (destructive) | — | — | `booking.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `booking.cancel.button` | Confirms a cancellation and asks who wanted it | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `rg_by` | `RadioGroupPanel` with `RadioButton` | Who wanted it: one of two, both visible; `cancel_booking` needs the answer, so `btn_do` is enabled once it is given | — | — | `booking.cancel.by.tooltip` |
| `btn_do` | `Button` (filled) | Filled: the main action of the dialog, named for what it does | — | — | `booking.cancel.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `booking.keep.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| facts | `bookings` | `booking_number`, `status`, `start_datetime`, `service_id`, `practitioner_id`, `contact_id`, `meeting_type`, `customer_address`, `call_link`, `special_requests`, `source` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_booking`, `list_services`, `list_team_members` | The booking, or the choices for a new one |
| Choose service, person, day | `dd_service_change`, `dd_person_change`, `dp_day_change` | `get_free_times` | Free slots |
| Book | `btn_create_click` | `create_booking` | Booked and confirmed by email, or the nearest free times |
| Confirm | `btn_confirm_click` | `confirm_booking` | Confirmed |
| Completed | `btn_complete_click` | `complete_booking` | Completed |
| No show | `btn_no_show_click` | `mark_no_show` | Recorded |
| Change time | `btn_move_click` | none | The sidesheet opens with the day and the free times |
| Move the booking | `btn_move_save_click` | `reschedule_booking` | Moved; new invite sent |
| Ask before cancelling | `btn_cancel_booking_click` | none | `dlg_confirm` opens |
| Cancel the booking | `btn_do_click` | `cancel_booking` | Cancelled, and the customer is told |
| Keep the booking | `btn_do_cancel_click` | none | The dialog closes and nothing changes |
| Repeat | `btn_repeat_click` | none | `bookings.RecurringForm` opens |
| Choose a time | `chip_slot_click` | none | The time is chosen for the booking |

Errors of this form:

- In `text_slots_error`, above the free times: `slot_taken` `booking.slot_taken`, and the times load again; a day without a free time `booking.no_times`.
- `invalid`: each refused field shows `common.field.invalid.error`.
- `invalid_status`: a `Snackbar` shows `booking.status.error` and the booking loads again.
- `acceptance_needed` does not arise: a booking made by the team has no acceptance box.
- After a change a `Snackbar` shows `booking.saved.message`.

### 5. Empty State

No empty state: the form asks for input and lists no data.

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
| `booking.title` | Booking |
| `booking.new.title` | New booking |
| `booking.service.tooltip` | What is being booked. |
| `booking.service.label` | Service |
| `booking.person.tooltip` | Who will take it. |
| `booking.person.label` | Team member |
| `booking.day.tooltip` | The day of the booking. |
| `booking.day.label` | Day |
| `booking.slot.tooltip` | Choose a start time. |
| `booking.slot` | Time |
| `booking.meeting.tooltip` | How the meeting happens. |
| `booking.meeting.label` | Meeting type |
| `booking.address.tooltip` | Needed for a visit. |
| `booking.address.label` | Customer's address |
| `booking.first_name.tooltip` | The customer's first name. |
| `booking.first_name.label` | First name |
| `booking.email.tooltip` | Where the confirmation goes. |
| `booking.email.label` | Email |
| `booking.phone.tooltip` | With country code. |
| `booking.phone.label` | Phone |
| `booking.notes.tooltip` | Anything to know beforehand. |
| `booking.notes.label` | Notes |
| `booking.create.button.tooltip` | Make the booking and send the confirmation. |
| `booking.create.button` | Book |
| `booking.status.pending` | Pending |
| `booking.status.confirmed` | Confirmed |
| `booking.status.completed` | Completed |
| `booking.status.no_show` | Did not attend |
| `booking.status.cancelled` | Cancelled |
| `booking.confirm.button.tooltip` | Confirm this booking. |
| `booking.confirm.button` | Confirm booking |
| `booking.complete.button.tooltip` | The meeting took place. |
| `booking.complete.button` | Mark completed |
| `booking.no_show.button.tooltip` | The customer did not come. |
| `booking.no_show.button` | Did not attend |
| `booking.move.button.tooltip` | Choose another time. |
| `booking.move.button` | Change time |
| `booking.repeat.button.tooltip` | Make this booking repeat. |
| `booking.repeat.button` | Repeat |
| `booking.cancel.button.tooltip` | Cancel and tell the customer. |
| `booking.cancel.button` | Cancel booking |
| `booking.cancel.by_business` | We are cancelling |
| `booking.cancel.by_customer` | The customer asked |
| `booking.slot_taken` | That time was just taken. Choose another. |
| `booking.person.any` | Any available |
| `booking.saved.message` | Booking saved. |
| `booking.cancel.body` | Cancel this booking and email the customer? |
| `help.process.booking_new` | Book for a customer |
| `help.process.booking_manage` | Change or finish a booking |
| `booking.move_save.button` | Move booking |
| `booking.move_save.button.tooltip` | Move the booking to the chosen time. |
| `booking.cancel.by.tooltip` | Say who wanted to cancel. |
| `booking.status.error` | This booking has changed. Look at it again. |
| `booking.no_times` | No free times on this day. Choose another day. |
| `common.field.invalid.error` | This value was not accepted. Check it and try again. |
| `booking.keep.button` | Keep booking |
| `booking.keep.button.tooltip` | Close and change nothing. |
| `booking.intake.tooltip` | The customer's answer to this question. |
| `booking.source` | Came from: {source} |
| `booking.source.blog` | Blog |
| `booking.source.landing_page` | Landing page |
| `booking.source.social` | Social media |
| `booking.source.direct` | Direct |
| `booking.source.other` | Another place |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.booking_new` | `booking_new` |
| `help.process.booking_manage` | `booking_manage` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | Book, complete and mark no-show |

## PublicBookingForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `bookings.PublicBookingForm` |
| Purpose | A visitor books a service at a free time |
| Screen type and width | Public page, 900px |
| Layout | `layouts.CustomerLayout` |
| Route | `/book`, `/book/{team member}`; a signed link may carry lead and channel |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `rp_services` | `RepeatingPanel` (standard) of `InteractiveCard` | The whole card chooses the service | — | — | — |
| `icard_service` | `InteractiveCard` | One service; the whole card is the choice | — | — | `book.service.tooltip` |
| `side_steps` | The layout's sidesheet with `SidesheetContent` | The guided steps (UI Standards section 8) | — | — | — |
| `dd_person` | `DropdownMenu` (outlined) | “With”: a practitioner, or any available, picked in one field without taking screen space | — | — | `book.person.tooltip` |
| `dp_day` | `DatePicker` | “Day” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `book.day.tooltip` |
| `rp_slots` | `RepeatingPanel` (standard) of `Chip` (filter) | The free slots | — | — | — |
| `text_slots_error` | `Text` with icon `mi:error`, `live` True | Says that the time was taken, or that the day has no free time; hidden until then | body-medium | — | — |
| `chip_slot` | `Chip` (filter) | One free time; a click chooses it | — | — | `book.slot.tooltip` |
| `text_zone` | `Text` | Names the time zone of the shown times | body-small | — | — |
| `sw_zone` | `Switch`, `label` `book.zone.label`, beside a `Text` | An on or off setting; the `Text` shows its name and the `label` gives it to screen readers | — | — | `book.zone.tooltip` |
| `dd_meeting` | `DropdownMenu` (outlined) | “How to meet”: the service's types, picked in one field without taking screen space | — | — | `book.meeting.tooltip` |
| `txt_address` | `TextArea` (outlined) | “Your address” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `book.address.tooltip` |
| `txt_name` | `TextBox` (outlined) | One line for “Your name”, with the label and `error` state built in | — | — | `book.name.tooltip` |
| `txt_email` | `TextBox` (outlined) | One line for “Email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `book.email.tooltip` |
| `txt_phone` | `TextBox` (outlined) | One line for “Phone”, with the label and `error` state built in; `type` tel gives the number keyboard | — | — | `book.phone.tooltip` |
| `rp_intake` | `RepeatingPanel` (standard) of `TextBox`, `TextArea` or `DropdownMenu` | The service's questions, each in the field of its kind of answer; the tooltip is on every field | — | — | `book.intake.tooltip` |
| `txt_notes` | `TextArea` (outlined) | “Notes” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `book.notes.tooltip` |
| `cb_accept` | `Checkbox` | Never ticked in advance (f-026 rule 9) | — | — | `book.accept.tooltip` |
| `text_accept_error` | `Text` with icon `mi:error`, `live` True | Says that the box must be ticked; hidden until then | body-medium | — | — |
| `lnk_policies` | `Link` | Opens the published policies | — | — | `book.policy.tooltip` |
| `btn_book` | `Button` (filled) | Filled: “Confirm booking” is the main action | — | — | `book.confirm.button.tooltip` |
| `hdg_done` | `Heading` | Takes the place of the steps and the focus, and confirms the booking on screen with its service, day and time | headline-small | — | — |
| `btn_again` | `Button` (outlined) | The empty state's action; outlined, as “Confirm booking” is the main action | — | — | `book.again.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| service cards | `services` | `name`, `description`, `duration_minutes`, `price`, `meeting_types` |
| questions | `booking_metadata_schemas` | `field_definitions` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_booking_page`, `acceptance_box` | Services; the acceptance text where policies are published. An address that names no team member shows the services of everyone |
| Choose person, day, zone | `dd_person_change`, `dp_day_change`, `sw_zone_change` | `get_free_times` | Free slots |
| Confirm | `btn_book_click` | `create_booking` | Booked, shown on screen and emailed; or the nearest free times |
| Choose a time | `chip_slot_click` | none | The time is chosen for the booking |
| Choose a service | `icard_service_click` | none | The guided steps open for that service |
| Read the policies | `lnk_policies_click` | none | `public_pages.PolicyForm` opens |
| Look again | `btn_again_click` | `get_booking_page` | The services load again |

Errors of this form:

- In `text_slots_error`, above the free times: `slot_taken` `booking.slot_taken`. The times load again and everything typed stays.
- In `text_accept_error`, with the `error` state of `cb_accept`: `acceptance_needed` `book.accept.error`.
- `invalid`: each refused field shows `common.field.invalid.error`, and the first one takes the focus.
- A day without a free time shows `book.no_times` in `text_slots_error`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:event_busy` |
| Heading | `book.empty.heading` |
| Body text | `book.empty.body` |
| Primary action | `btn_again` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | all |
| SignedOut | all |

### 7. Text

| Phrase key | English text |
|---|---|
| `book.title` | Book a time |
| `book.service.tooltip` | Choose this service. |
| `book.person.tooltip` | Who you would like to see. |
| `book.person.label` | With |
| `book.day.tooltip` | Choose a day. |
| `book.day.label` | Day |
| `book.slot.tooltip` | Choose a start time. |
| `book.zone.tooltip` | Show times in the business time zone. |
| `book.zone.label` | Business time zone |
| `book.meeting.tooltip` | Choose how to meet. |
| `book.meeting.label` | How to meet |
| `book.address.tooltip` | Needed for a visit. |
| `book.address.label` | Your address |
| `book.name.tooltip` | Your full name. |
| `book.name.label` | Your name |
| `book.email.tooltip` | Your confirmation goes here. |
| `book.email.label` | Email |
| `book.phone.tooltip` | With country code. |
| `book.phone.label` | Phone |
| `book.notes.tooltip` | Anything we should know. |
| `book.notes.label` | Notes |
| `book.accept.tooltip` | Tick this to book. |
| `book.policy.tooltip` | Read the document. |
| `book.privacy.link` | See our Privacy Policy |
| `book.confirm.button.tooltip` | Book this time. |
| `book.confirm.button` | Confirm booking |
| `book.empty.heading` | Nothing to book just now |
| `book.empty.body` | Please contact us to arrange a time. Our details are at the foot of this page. |
| `book.done.message` | You are booked. We have emailed the details. |
| `booking.slot_taken` | That time was just taken. Choose another. |
| `book.accept.error` | Tick the box to book. |
| `book.person.any` | Any available |
| `meeting.at_business` | At our place |
| `meeting.at_customer` | At your address |
| `meeting.video` | Video call |
| `meeting.phone` | Phone call |
| `help.process.book` | Book a time |
| `book.no_times` | No free times on this day. Choose another day. |
| `common.field.invalid.error` | This value was not accepted. Check it and try again. |
| `book.again.button` | Look again |
| `book.again.button.tooltip` | See if anything can be booked now. |
| `book.intake.tooltip` | Helps us prepare for the booking. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.book` | `public_booking` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-13 | The whole of booking |

## ManageBookingForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `bookings.ManageBookingForm` |
| Purpose | A customer changes or cancels their booking from the emailed link |
| Screen type and width | Public page, 900px |
| Layout | `layouts.CustomerLayout` |
| Route | `/booking/{token}` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `li_facts` | `ListItem` rows | Service, date, time and status | — | — | — |
| `btn_reschedule` | `Button` (filled) | Filled: “Change time” is the main action; enabled once a time is chosen | — | — | `manage.move.button.tooltip` |
| `dp_day` | `DatePicker` | “New day” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `manage.day.tooltip` |
| `rp_slots` | `RepeatingPanel` (standard) of `Chip` (filter) | The free slots | — | — | — |
| `text_slots_error` | `Text` with icon `mi:error`, `live` True | Says why the booking was not moved; hidden until then | body-medium | — | — |
| `chip_slot` | `Chip` (filter) | One free time; a click chooses it | — | — | `manage.slot.tooltip` |
| `btn_cancel_booking` | `Button` (outlined) | Outlined: “Cancel booking” ranks below the main action | — | — | `manage.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `manage.cancel.button` | Confirms the cancellation | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: the main action of the dialog, named for what it does | — | — | `manage.cancel.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `booking.keep.button.tooltip` |
| `text_contact` | `Text`, `live` True | How to reach the business after the free-cancellation time | body-medium | — | — |
| `btn_book_again` | `Button` (outlined) | The empty state's action | — | — | `manage.book.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| facts | `bookings` | `start_datetime`, `status`, `service_id` |
| contact details | `business_profile` | `contact_email`, `phone` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_booking_by_token` | The booking |
| Choose a day | `dp_day_change` | `get_free_times` | Free slots |
| Move | `btn_reschedule_click` | `reschedule_by_token` | Moved; new invite sent |
| Ask before cancelling | `btn_cancel_booking_click` | none | `dlg_confirm` opens |
| Cancel the booking | `btn_do_click` | `cancel_by_token` | Cancelled; the page says so and `btn_book_again` shows |
| Keep the booking | `btn_do_cancel_click` | none | The dialog closes and nothing changes |
| Choose a time | `chip_slot_click` | none | The time is chosen; “Change time” moves the booking to it |
| Book again | `btn_book_again_click` | none | `bookings.PublicBookingForm` opens |

Errors of this form:

- `not_found`: the empty state shows.
- `window_passed`: `text_contact` shows `manage.window.message` with the contact details, and the buttons to change and cancel are hidden. They are hidden from the start once the time has passed.
- In `text_slots_error`, above the free times: `slot_taken` `booking.slot_taken` and `invalid` `book.no_times`, and the times load again.
- In `text_slots_error`: `rate_limited` `manage.rate.error`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:event_busy` |
| Heading | `manage.empty.heading` |
| Body text | `manage.empty.body` |
| Primary action | `btn_book_again` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | all |
| SignedOut | all |

### 7. Text

| Phrase key | English text |
|---|---|
| `manage.title` | Your booking |
| `manage.move.button.tooltip` | Move your booking to the chosen time. |
| `manage.move.button` | Change time |
| `manage.day.tooltip` | Choose a day. |
| `manage.day.label` | New day |
| `manage.slot.tooltip` | Choose this time. |
| `manage.cancel.button.tooltip` | Cancel your booking. |
| `manage.cancel.button` | Cancel booking |
| `manage.book.button.tooltip` | Go to the booking page. |
| `manage.book.button` | Book a time |
| `manage.empty.heading` | This link no longer works |
| `manage.empty.body` | The booking may have passed. You can book again or contact us. |
| `manage.window.message` | It is too late to change this online. Please contact us. |
| `manage.cancel.body` | Cancel your booking? |
| `manage.rate.error` | Too many tries. Wait an hour. |
| `help.process.manage_booking` | Change or cancel your booking |
| `manage.moved.message` | Your booking is moved. We have emailed the new details. |
| `manage.cancelled.message` | Your booking is cancelled. |
| `book.no_times` | No free times on this day. Choose another day. |
| `booking.slot_taken` | That time was just taken. Choose another. |
| `booking.keep.button` | Keep booking |
| `booking.keep.button.tooltip` | Close and change nothing. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.manage_booking` | `public_manage_booking` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-14 | The whole of changing a booking |

## RecurringForm

Staff repeat, and stop, only their own bookings.

### 1. Form

| Item | Value |
|---|---|
| Module path | `bookings.RecurringForm` |
| Purpose | Repeat a confirmed booking, or stop a series |
| Screen type and width | Modal form, 480px |
| Layout | A dialog over `bookings.BookingForm` |
| Route | None: a dialog |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `dlg_repeat` | `Dialog`, modal form 480px, headline `repeat.title` | A short form over the booking | — | — | — |
| `dd_pattern` | `DropdownMenu` (outlined) | “How often”: one of three fixed values, picked in one field without taking screen space | — | — | `repeat.pattern.tooltip` |
| `dp_end` | `DatePicker` | “Until” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `repeat.end.tooltip` |
| `text_clashes` | `Text`, `live` True | Names the list of times below it, `repeat.clashes.title`; hidden until there are any | body-large | — | — |
| `btn_create` | `Button` (filled) | Filled: “Make series” is the main action | — | — | `repeat.create.button.tooltip` |
| `rp_clashes` | `RepeatingPanel` (standard) of `ListItem` | Lists times that could not be booked | — | — | — |
| `btn_stop` | `Button` (text) | Text button: “Stop series” is a side action, kept quiet (destructive, shown for an existing series) | — | — | `repeat.stop.button.tooltip` |
| `btn_cancel` | `Button` (outlined) | Outlined: closes without doing anything | — | — | `common.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `repeat.stop.button` | Asks before a series is stopped; it takes the place of `dlg_repeat` | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: the main action of the dialog, named for what it does | — | — | `repeat.stop.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `repeat.keep.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| pattern and end | `recurring_series` | `pattern`, `start_date`, `end_date`, `status` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_booking` | The booking and any series |
| Make series | `btn_create_click` | `create_recurring_series` | Bookings made; clashes listed |
| Ask before stopping | `btn_stop_click` | none | `dlg_confirm` opens |
| Stop series | `btn_do_click` | `cancel_recurring_series` | Future bookings cancelled |
| Keep the series | `btn_do_cancel_click` | none | The first dialog shows again |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

Errors of this form:

- On `dp_end`: `invalid` `repeat.end.error`. When a series is stopped `invalid` means that it has ended: the booking loads again.

### 5. Empty State

No empty state: the form asks for input and lists no data.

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
| `repeat.title` | Repeat booking |
| `repeat.pattern.tooltip` | How often it repeats. |
| `repeat.pattern.label` | How often |
| `repeat.end.tooltip` | At most 12 months ahead. |
| `repeat.end.label` | Until |
| `repeat.create.button.tooltip` | Book the repeats. |
| `repeat.create.button` | Make series |
| `repeat.clashes.title` | These times are taken and need moving |
| `repeat.stop.button.tooltip` | Cancel the future bookings of this series. |
| `repeat.stop.button` | Stop series |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `repeat.weekly` | Weekly |
| `repeat.fortnightly` | Every two weeks |
| `repeat.monthly` | Monthly |
| `repeat.end.error` | Choose a date within 12 months. |
| `repeat.stop.body` | Cancel every future booking in this series? |
| `help.process.repeat` | Repeat a booking |
| `repeat.keep.button` | Keep series |
| `repeat.keep.button.tooltip` | Go back and change nothing. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.repeat` | `booking_repeat` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | Repeating bookings |
