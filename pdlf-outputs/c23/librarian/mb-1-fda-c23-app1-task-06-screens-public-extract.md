---
title: "mb-1-fda-c23-app1-task-06-screens-public-extract"
doc-id: "mb-b204c7e3"
updated: "2027-01-01"
type: record
aliases: ["mb-b204c7e3"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 06: the screen requirements of bookings.PublicBookingForm, bookings.ManageBookingForm and bookings.RecurringForm

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-031\screens.md` > shared-f-031 — Screens

Lines 680 to 997. PublicBookingForm, ManageBookingForm and RecurringForm, whole

~~~~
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
| `chip_slot` | `Chip` (filter) | One free time; a click chooses it | — | — | `book.slot.tooltip` |
| `text_zone` | `Text` | Names the time zone of the shown times | body-small | — | — |
| `sw_zone` | `Switch` beside a `Text` | Shows the business's time zone; the `Text` names it, as `Switch` has no text of its own | — | — | `book.zone.tooltip` |
| `dd_meeting` | `DropdownMenu` (outlined) | “How to meet”: the service's types, picked in one field without taking screen space | — | — | `book.meeting.tooltip` |
| `txt_address` | `TextArea` (outlined) | “Your address” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `book.address.tooltip` |
| `txt_name` | `TextBox` (outlined) | One line for “Your name”, with the label and `error` state built in | — | — | `book.name.tooltip` |
| `txt_email` | `TextBox` (outlined) | One line for “Email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `book.email.tooltip` |
| `txt_phone` | `TextBox` (outlined) | One line for “Phone”, with the label and `error` state built in; `type` tel gives the number keyboard | — | — | `book.phone.tooltip` |
| `rp_intake` | `RepeatingPanel` (standard) of `TextBox` | The service's questions | — | — | — |
| `txt_notes` | `TextArea` (outlined) | “Notes” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `book.notes.tooltip` |
| `cb_accept` | `Checkbox` | Never ticked in advance (f-026 rule 9) | — | — | `book.accept.tooltip` |
| `lnk_policies` | `Link` | Opens the published policies | — | — | `book.policy.tooltip` |
| `btn_book` | `Button` (filled) | Filled: “Confirm booking” is the main action | — | — | `book.confirm.button.tooltip` |
| `hdg_done` | `Heading` | Confirms the booking on screen | headline-small | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| service cards | `services` | `name`, `description`, `duration_minutes`, `price`, `meeting_types` |
| questions | `booking_metadata_schemas` | `field_definitions` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_booking_page`, `acceptance_box` | Services; the acceptance text where policies are published |
| Choose person, day, zone | `dd_person_change`, `dp_day_change`, `sw_zone_change` | `get_free_times` | Free slots |
| Confirm | `btn_book_click` | `create_booking` | Booked, shown on screen and emailed; or the nearest free times |
| Choose a time | `chip_slot_click` | none | The time is chosen for the booking |
| Choose a service | `icard_service_click` | none | The guided steps open for that service |
| Read the policies | `lnk_policies_click` | none | `public_pages.PolicyForm` opens |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:event_busy` |
| Heading | `book.empty.heading` |
| Body text | `book.empty.body` |
| Primary action | `btn_book` |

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
| `book.accept.tooltip` | Needed before you can book. |
| `book.policy.tooltip` | Read the document. |
| `book.privacy.link` | See our Privacy Policy |
| `book.confirm.button.tooltip` | Book this time. |
| `book.confirm.button` | Confirm booking |
| `book.empty.heading` | Nothing to book just now |
| `book.empty.body` | Please contact us to arrange a time. |
| `book.done.message` | You are booked. We have emailed the details. |
| `booking.slot_taken` | That time was just taken. Choose another. |
| `book.accept.error` | Tick the box to book. |
| `book.person.any` | Any available |
| `meeting.at_business` | At our place |
| `meeting.at_customer` | At your address |
| `meeting.video` | Video call |
| `meeting.phone` | Phone call |
| `help.process.book` | Book a time |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.book` | `public_booking` |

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
| `btn_reschedule` | `Button` (filled) | Filled: “Change time” is the main action | — | — | `manage.move.button.tooltip` |
| `dp_day` | `DatePicker` | “New day” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `manage.day.tooltip` |
| `rp_slots` | `RepeatingPanel` (standard) of `Chip` (filter) | The free slots | — | — | — |
| `chip_slot` | `Chip` (filter) | One free time; a click chooses it | — | — | `manage.slot.tooltip` |
| `btn_cancel_booking` | `Button` (outlined) | Outlined: “Cancel booking” ranks below the main action | — | — | `manage.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog` | Confirms the cancellation | — | — | — |
| `text_contact` | `Text` | How to reach the business after the free-cancellation time | body-medium | — | — |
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
| Cancel | `btn_cancel_booking_click` | `cancel_by_token` | Cancelled after confirmation |
| Choose a time | `chip_slot_click` | none | The time is chosen; “Change time” moves the booking to it |
| Book again | `btn_book_again_click` | none | `bookings.PublicBookingForm` opens |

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
| `manage.move.button.tooltip` | Choose another time. |
| `manage.move.button` | Change time |
| `manage.day.tooltip` | Choose a day. |
| `manage.day.label` | New day |
| `manage.slot.tooltip` | Move to this time. |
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

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.manage_booking` | `public_manage_booking` |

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
| `dlg_repeat` | `Dialog` | A short form over the booking | — | — | — |
| `dd_pattern` | `DropdownMenu` (outlined) | “How often”: one of three fixed values, picked in one field without taking screen space | — | — | `repeat.pattern.tooltip` |
| `dp_end` | `DatePicker` | “Until” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `repeat.end.tooltip` |
| `btn_create` | `Button` (filled) | Filled: “Make series” is the main action | — | — | `repeat.create.button.tooltip` |
| `rp_clashes` | `RepeatingPanel` (standard) of `ListItem` | Lists times that could not be booked | — | — | — |
| `btn_stop` | `Button` (text) | Text button: “Stop series” is a side action, kept quiet (destructive, shown for an existing series) | — | — | `repeat.stop.button.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| pattern and end | `recurring_series` | `pattern`, `start_date`, `end_date`, `status` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_booking` | The booking and any series |
| Make series | `btn_create_click` | `create_recurring_series` | Bookings made; clashes listed |
| Stop series | `btn_stop_click` | `cancel_recurring_series` | Future bookings cancelled after confirmation |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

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

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.repeat` | `booking_repeat` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | Repeating bookings |
~~~~
