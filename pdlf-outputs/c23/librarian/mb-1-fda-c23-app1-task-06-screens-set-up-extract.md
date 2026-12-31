---
title: "mb-1-fda-c23-app1-task-06-screens-set-up-extract"
doc-id: "mb-e508bab4"
updated: "2027-01-01"
type: record
aliases: ["mb-e508bab4"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 06: the screen requirements of services.ServicesForm, bookings.AvailabilityForm and settings.BookingTab

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-031\screens.md` > shared-f-031 — Screens

Lines 9 to 416. ServicesForm, AvailabilityForm and BookingTab, whole

~~~~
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
| `dlg_service` | `Dialog`, `full_screen` on a narrow window | A long editor that keeps the list in place | — | — | — |
| `txt_name` | `TextBox` (outlined) | One line for “Name”, with the label and `error` state built in | — | — | `service.name.tooltip` |
| `txt_description` | `TextArea` (outlined) | “Description” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `service.description.tooltip` |
| `assist_description` | `components.AssistButton` | Writes the description with AI | — | — | — |
| `txt_category` | `TextBox` (outlined) | One line for “Category”, with the label and `error` state built in | — | — | `service.category.tooltip` |
| `txt_duration` | `TextBox` (outlined) | One line for “Length in minutes”, with the label and `error` state built in | — | — | `service.duration.tooltip` |
| `txt_price` | `TextBox` (outlined) | One line for “Price”, with the label and `error` state built in | — | — | `service.price.tooltip` |
| `cb_meeting` | `Checkbox`, one for each meeting type | Several may be chosen | — | — | `service.meeting.tooltip` |
| `cb_practitioners` | `Checkbox`, one for each team member who takes bookings | Several may be chosen | — | — | `service.people.tooltip` |
| `txt_buffer` | `TextBox` (outlined) | One line for “Gap after, minutes”, with the label and `error` state built in | — | — | `service.buffer.tooltip` |
| `txt_travel` | `TextBox` (outlined) | One line for “Travel time, minutes”, with the label and `error` state built in | — | — | `service.travel.tooltip` |
| `txt_notice` | `TextBox` (outlined) | One line for “Shortest notice, hours”, with the label and `error` state built in | — | — | `service.notice.tooltip` |
| `txt_window` | `TextBox` (outlined) | One line for “Book ahead, days”, with the label and `error` state built in | — | — | `service.window.tooltip` |
| `txt_cancel` | `TextBox` (outlined) | One line for “Free cancellation, hours before”, with the label and `error` state built in | — | — | `service.free_cancel.tooltip` |
| `dd_intake` | `DropdownMenu` (outlined) | “Questions form”: one saved form, picked in one field without taking screen space | — | — | `service.intake.tooltip` |
| `sw_active` | `Switch` beside a `Text` | An on or off setting; the `Text` names it, as `Switch` has no text of its own | — | — | `service.active.tooltip` |
| `card_intake` | `Card` with `CardContentContainer` | Keeps everything about “Questions form” together as one subject | — | — | — |
| `hdg_intake` | `Heading` | Names the “Questions form” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_form_name` | `TextBox` (outlined) | One line for “Form name”, with the label and `error` state built in | — | — | `intake.name.tooltip` |
| `rp_fields` | `RepeatingPanel` (standard) of `TextBox` and `DropdownMenu` rows | “Question”: one row per question, picked in one field without taking screen space | — | — | `intake.field.tooltip` |
| `btn_add_field` | `Button` (text) | Text button: “Add question” is a side action, kept quiet | — | — | `intake.add.button.tooltip` |
| `btn_save_intake` | `Button` (outlined) | Outlined: “Save questions” ranks below the main action | — | — | `intake.save.button.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |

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

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.service_add` | `services_add` |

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
| `rp_week` | `RepeatingPanel` (standard) of weekday rows | Seven repeated rows | — | — | — |
| `sw_day` | `Switch` | Open or closed that day | — | — | `availability.day.tooltip` |
| `tp_start` | `TimePicker` | “From” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.start.tooltip` |
| `tp_end` | `TimePicker` | “To” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.end.tooltip` |
| `btn_save_hours` | `Button` (filled) | Filled: “Save hours” is the main action | — | — | `availability.save.button.tooltip` |
| `card_exceptions` | `Card` with `CardContentContainer` | Keeps everything about “Days that differ” together as one subject | — | — | — |
| `hdg_exceptions` | `Heading` | Names the “Days that differ” panel, as `Card` has no title of its own | title-medium | — | — |
| `dp_date` | `DatePicker` | “Date” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.exception.date.tooltip` |
| `sw_available` | `Switch` beside a `Text` | An on or off setting; the `Text` names it, as `Switch` has no text of its own | — | — | `availability.exception.available.tooltip` |
| `tp_ex_start` | `TimePicker` | “From” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.exception.start.tooltip` |
| `tp_ex_end` | `TimePicker` | “To” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.exception.end.tooltip` |
| `txt_reason` | `TextBox` (outlined) | One line for “Reason”, with the label and `error` state built in | — | — | `availability.exception.reason.tooltip` |
| `btn_add_exception` | `Button` (outlined) | Outlined: “Add date” ranks below the main action | — | — | `availability.exception.add.button.tooltip` |
| `rp_exceptions` | `RepeatingPanel` (standard) of `ListItem` | One row for each date | — | — | — |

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
| List the team | `form_show` | `list_team_members` | The choices |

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

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.availability` | `availability_set` |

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
| `rp_week` | `RepeatingPanel` (standard) of weekday rows | Seven repeated rows | — | — | — |
| `sw_day` | `Switch` | Open or closed that day | — | — | `hours.day.tooltip` |
| `tp_start` | `TimePicker` | “From” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.start.tooltip` |
| `tp_end` | `TimePicker` | “To” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.end.tooltip` |
| `btn_save_hours` | `Button` (filled) | Filled: “Save hours” is the main action | — | — | `hours.save.button.tooltip` |
| `card_exceptions` | `Card` with `CardContentContainer` | Keeps everything about “Days that differ” together as one subject | — | — | — |
| `hdg_exceptions` | `Heading` | Names the “Days that differ” panel, as `Card` has no title of its own | title-medium | — | — |
| `dp_date` | `DatePicker` | “Date” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.exception.date.tooltip` |
| `sw_available` | `Switch` beside a `Text` | An on or off setting; the `Text` names it, as `Switch` has no text of its own | — | — | `hours.exception.available.tooltip` |
| `tp_ex_start` | `TimePicker` | “From” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.exception.start.tooltip` |
| `tp_ex_end` | `TimePicker` | “To” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.exception.end.tooltip` |
| `txt_reason` | `TextBox` (outlined) | One line for “Reason”, with the label and `error` state built in | — | — | `hours.exception.reason.tooltip` |
| `btn_add_exception` | `Button` (outlined) | Outlined: “Add date” ranks below the main action | — | — | `hours.exception.add.button.tooltip` |
| `rp_exceptions` | `RepeatingPanel` (standard) of `ListItem` | One row for each date | — | — | — |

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

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.opening_hours` | `settings_hours` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The Hours tab |

~~~~
