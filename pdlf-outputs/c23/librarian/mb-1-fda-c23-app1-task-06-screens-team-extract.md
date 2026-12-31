---
title: "mb-1-fda-c23-app1-task-06-screens-team-extract"
doc-id: "mb-f4c41ba2"
updated: "2027-01-01"
type: record
aliases: ["mb-f4c41ba2"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 06: the screen requirements of bookings.CalendarForm and bookings.BookingForm

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-031\screens.md` > shared-f-031 — Screens

Lines 417 to 679. CalendarForm and BookingForm, whole

~~~~
## CalendarForm

Staff see only their own bookings and no team member choice. The status icon takes `theme:status-pending` for a pending booking and `theme:status-success` for a confirmed or completed one; the status word and icon are always shown.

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
| `bgrp_view` | `ButtonGroup` (single choice) | One of three views. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `calendar.view.tooltip` |
| `ibtn_prev` | `IconButton` | Moves back | — | — | `common.previous.tooltip` |
| `btn_today` | `Button` (text) | Jumps to today | — | — | `calendar.today.tooltip` |
| `ibtn_next` | `IconButton` | Moves on | — | — | `common.next.tooltip` |
| `dd_person` | `DropdownMenu` (outlined) | “Team member”: one of the team, picked in one field without taking screen space | — | — | `calendar.person.tooltip` |
| `cb_cancelled` | `Checkbox` | Shows cancelled bookings | — | — | `calendar.cancelled.tooltip` |
| `grid_days` | `GridPanel` (standard) with a `RepeatingPanel` per day | The theme has no calendar or grid container | — | — | — |
| `chip_item` | `Chip` (assist) with icon | One booking or blocked time, small enough for a day cell | — | — | `calendar.item.tooltip` |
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
| List the team | `form_show` | `list_team_members` | The person filter |
| Page load, view, move, filter, timer | `form_show`, `bgrp_view_change`, `ibtn_prev_click`, `ibtn_next_click`, `btn_today_click`, `dd_person_change`, `cb_cancelled_change`, `tmr_refresh_tick` | `get_calendar_items` | The period's items |
| Open a booking | `chip_item_click` | none | `bookings.BookingForm` opens |
| New booking | `btn_new_click` | none | `bookings.BookingForm` opens empty, or with the chosen slot |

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

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.calendar` | `calendar_overview` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | The calendar |

## BookingForm

Only the actions the status allows are shown. The status icon takes `theme:status-pending` for a pending booking and `theme:status-success` for a confirmed or completed one; the status word and icon are always shown.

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
| `side_new` | The layout's sidesheet with `SidesheetContent` | A guided multi-step task (UI Standards section 8) | — | — | — |
| `dd_service` | `DropdownMenu` (outlined) | “Service”: one of the services, picked in one field without taking screen space | — | — | `booking.service.tooltip` |
| `dd_person` | `DropdownMenu` (outlined) | “Team member”: one of the team, or any available, picked in one field without taking screen space | — | — | `booking.person.tooltip` |
| `dp_day` | `DatePicker` | “Day” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `booking.day.tooltip` |
| `rp_slots` | `RepeatingPanel` (standard) of `Chip` (filter) | The free slots as quick choices | — | — | — |
| `chip_slot` | `Chip` (filter) | One free time; a click chooses it | — | — | `booking.slot.tooltip` |
| `dd_meeting` | `DropdownMenu` (outlined) | “Meeting type”: the service's types, picked in one field without taking screen space | — | — | `booking.meeting.tooltip` |
| `txt_address` | `TextArea` (outlined) | “Customer's address” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `booking.address.tooltip` |
| `txt_first` | `TextBox` (outlined) | One line for “First name”, with the label and `error` state built in | — | — | `booking.first_name.tooltip` |
| `txt_email` | `TextBox` (outlined) | One line for “Email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `booking.email.tooltip` |
| `txt_phone` | `TextBox` (outlined) | One line for “Phone”, with the label and `error` state built in; `type` tel gives the number keyboard | — | — | `booking.phone.tooltip` |
| `rp_intake` | `RepeatingPanel` (standard) of `TextBox` | The service's questions | — | — | — |
| `txt_notes` | `TextArea` (outlined) | “Notes” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `booking.notes.tooltip` |
| `btn_create` | `Button` (filled) | Filled: “Book” is the main action of a new booking | — | — | `booking.create.button.tooltip` |
| `li_facts` | `ListItem` rows | Shows the facts of an existing booking | — | — | — |
| `text_status` | `Text` with icon | A short state with a word and an icon; `icon_color` carries the status colour, which `Chip` has no property for | body-medium | — | — |
| `btn_confirm` | `Button` (filled) | Filled: “Confirm” is the main action of a pending booking | — | — | `booking.confirm.button.tooltip` |
| `btn_complete` | `Button` (filled) | Filled: “Mark completed” is the main action of a confirmed booking | — | — | `booking.complete.button.tooltip` |
| `btn_no_show` | `Button` (outlined) | Outlined: “Did not attend” ranks below the main action | — | — | `booking.no_show.button.tooltip` |
| `btn_move` | `Button` (outlined) | Outlined: “Change time” ranks below the main action | — | — | `booking.move.button.tooltip` |
| `btn_repeat` | `Button` (outlined) | Outlined: “Repeat” ranks below the main action | — | — | `booking.repeat.button.tooltip` |
| `btn_cancel_booking` | `Button` (text) | Text button: “Cancel booking” is a side action, kept quiet (destructive) | — | — | `booking.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog` | Confirms a cancellation and asks who wanted it | — | — | — |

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
| Change time | `btn_move_click` | `get_free_times`, `reschedule_booking` | Moved; new invite sent |
| Cancel | `btn_cancel_booking_click` | `cancel_booking` | Cancelled after confirmation |
| Repeat | `btn_repeat_click` | none | `bookings.RecurringForm` opens |
| Choose a time | `chip_slot_click` | none | The time is chosen for the booking |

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
| `booking.confirm.button` | Confirm |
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

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.booking_new` | `booking_new` |
| `help.process.booking_manage` | `booking_manage` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | Book, complete and mark no-show |

~~~~
