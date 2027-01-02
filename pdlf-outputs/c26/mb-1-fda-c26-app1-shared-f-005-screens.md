---
title: "shared-f-005-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-48bd83c8"
type: record
aliases: ["mb-48bd83c8"]
---
# shared-f-005 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## DashboardForm

Cards are only those of the role: Staff see only their own bookings and today's list; alerts are for Owner and Manager. Each card shows the value, the change against the earlier period and a trend. The home screen is the action queue (D4).

### 1. Form

| Item | Value |
|---|---|
| Module path | `dashboard.DashboardForm` |
| Purpose | How the business is doing, with alerts and recent activity |
| Screen type and width | Dashboard, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/dashboard` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `btn_return` | `Button` (text) | Returns to the screen the user came from | — | — | `common.return.button.tooltip` |
| `bgrp_period` | `ButtonGroup` (single choice) | One of four periods. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `dashboard.period.tooltip` |
| `dp_start` | `DatePicker` | “From” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property; shown for “Custom” | — | — | `dashboard.from.tooltip` |
| `dp_end` | `DatePicker` | “To” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property; shown for “Custom” | — | — | `dashboard.to.tooltip` |
| `rp_alerts` | `RepeatingPanel` (standard) of `Card` | Each alert with its one action; the message is `dashboard.alert.*` | — | — | — |
| `btn_act` | `Button` (outlined) | Outlined: “Open” ranks below the main action on an alert | — | — | `dashboard.alert.open.button.tooltip` |
| `btn_dismiss` | `Button` (text) | Text button: “Dismiss” is a side action, kept quiet | — | — | `dashboard.alert.dismiss.button.tooltip` |
| `flow_cards` | `FlowPanel` (standard) | Holds the cards side by side and wraps them on a narrow screen; the theme has no container component | — | — | — |
| `rp_cards` | `RepeatingPanel` (standard) of `Card` in `flow_cards` | Cards that wrap on a narrow screen | — | — | — |
| `text_change` | `Text` with icon | The change against the earlier period, `dashboard.change`, with its plus or minus sign and an arrow icon, never by colour alone | body-small | — | — |
| `plot_trend` | `Plot` (standard) | The daily trend as one small line in the card, in the theme's primary colour; the theme has no chart. `text_change` says the same in words | — | — | — |
| `lnk_customer` | `Link` | Opens a named customer's record (rule 11) | — | — | `dashboard.customer.tooltip` |
| `card_activity` | `Card` with `CardContentContainer` | The activity feed | — | — | — |
| `hdg_activity` | `Heading` | Names the “Recent activity” panel, as `Card` has no title of its own | title-medium | — | — |
| `rp_activity` | `RepeatingPanel` (standard) of `ListItem` | One line per entry | — | — | — |
| `btn_more` | `Button` (text) | Text button: “Show more” is a side action, kept quiet | — | — | `dashboard.more.button.tooltip` |
| `btn_analytics` | `Button` (filled) | Filled: “View analytics” is the main action (Owner and Manager) | — | — | `dashboard.analytics.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| figures | `daily_summary` | `booking_count`, `meetings_attended`, `meetings_no_show`, `new_contacts`, `enquiries_by_channel`, `answered_within`, `followups_sent`, `stage_moves`, `approvals_total`, `approvals_unedited`, `ai_outcomes`, `errors` |
| alerts | `dashboard_alerts` | `key`, `status`, `count`, `records` |
| feed | `activity_log` | `description`, `actor`, `created_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load, period | `form_show`, `bgrp_period_change`, `dp_start_change`, `dp_end_change` | `get_dashboard`, `get_activity_feed`; `get_alerts` for an Owner or a Manager | Cards, alerts, activity |
| Act on alert | `btn_act_click` | `act_on_alert` | Opens the place to fix it |
| Dismiss | `btn_dismiss_click` | `dismiss_alert` | Hidden |
| More activity | `btn_more_click` | `get_activity_feed` | Older entries |
| Analytics | `btn_analytics_click` | none | `analytics.AnalyticsForm` opens |
| Return | `btn_return_click` | none | Back to the previous screen |
| Open a customer | `lnk_customer_click` | none | `crm.ContactForm` opens |

Errors of this form:

- On `dp_end`: `bad_range` `dashboard.range.error`; the figures shown before stay.
- In a `Snackbar`: `alert_closed` `dashboard.alert.closed.message`, and the alerts load again.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:insights` |
| Heading | `dashboard.empty.heading` |
| Body text | `dashboard.empty.body` |
| Primary action | `btn_return` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `dashboard.title` | Dashboard |
| `common.return.button.tooltip` | Go back. |
| `common.return.button` | Return |
| `dashboard.period.tooltip` | Choose the period. |
| `period.today` | Today |
| `period.week` | This week |
| `period.month` | This month |
| `period.custom` | Custom |
| `dashboard.from.tooltip` | Start of your period. |
| `dashboard.from.label` | From |
| `dashboard.to.tooltip` | End of your period. |
| `dashboard.to.label` | To |
| `dashboard.alert.open.button.tooltip` | Deal with this alert. |
| `dashboard.alert.open.button` | Open |
| `dashboard.alert.dismiss.button.tooltip` | Hide until something changes. |
| `dashboard.alert.dismiss.button` | Dismiss |
| `card.bookings` | Bookings made |
| `card.show_rate` | Show rate |
| `card.new_contacts` | New contacts |
| `card.enquiries` | Enquiries by channel |
| `card.response_time` | Answered within 5, 15 and 60 minutes |
| `card.follow_ups` | Follow-ups sent |
| `card.stage_moves` | Stage movement |
| `card.approvals` | Drafts approved without major edit |
| `card.ai_outcomes` | AI results |
| `card.errors` | Channel and backup errors |
| `card.today` | Today's bookings |
| `dashboard.customer.tooltip` | Open this customer. |
| `dashboard.activity.title` | Recent activity |
| `dashboard.more.button.tooltip` | Load older entries. |
| `dashboard.more.button` | Show more |
| `dashboard.analytics.button.tooltip` | See the breakdowns. |
| `dashboard.analytics.button` | View analytics |
| `dashboard.empty.heading` | No figures yet |
| `dashboard.empty.body` | Figures appear after your first enquiries and bookings. |
| `dashboard.range.error` | Choose a start before the end. |
| `dashboard.change` | {percent} against the period before |
| `help.process.dashboard` | Read your dashboard |
| `dashboard.alert.closed.message` | This alert is already dealt with. |
| `dashboard.alert.unanswered_enquiries` | {count} enquiries have waited more than 24 hours for an answer. |
| `dashboard.alert.policy_values_changed` | {count} published policies hold details that have changed. Review and publish them again. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.dashboard` | `dashboard_overview` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-23 | Cards and alerts |

## AnalyticsForm

Where the product takes payments, revenue columns are added.

### 1. Form

| Item | Value |
|---|---|
| Module path | `analytics.AnalyticsForm` |
| Purpose | Breakdowns by service, person, channel and team activity, with export and reports |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/analytics` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `tabs_view` | `Tabs` | Four views of one subject. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `analytics.view.tabs.tooltip` |
| `dp_start` | `DatePicker` | “From” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `analytics.from.tooltip` |
| `dp_end` | `DatePicker` | “To” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `analytics.to.tooltip` |
| `dg_view` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `btn_csv` | `Button` (outlined) | Outlined: “CSV” ranks below the main action | — | — | `analytics.csv.button.tooltip` |
| `btn_pdf` | `Button` (outlined) | Outlined: “PDF” ranks below the main action | — | — | `analytics.pdf.button.tooltip` |
| `dd_frequency` | `DropdownMenu` (outlined) | “Email me”: daily, weekly or monthly, picked in one field without taking screen space | — | — | `analytics.frequency.tooltip` |
| `btn_schedule` | `Button` (filled) | Filled: “Schedule” is the main action | — | — | `analytics.schedule.button.tooltip` |
| `rp_schedules` | `RepeatingPanel` (standard) of `ListItem` | My scheduled reports | — | — | — |
| `btn_cancel_report` | `Button` (outlined) | Outlined: “Stop” ranks below the main action | — | — | `analytics.stop.button.tooltip` |
| `btn_year` | `Button` (outlined) | The empty state's action; outlined, as the form keeps its one main action | — | — | `analytics.year.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| rows | `daily_summary` | `date`, `enquiries_by_channel`, `activity_by_user` |
| service view | `service_performance` | `service_id`, `date`, `booking_count`, `completed_count` |
| person view | `practitioner_performance` | `practitioner_id`, `date`, `booking_count` |
| reports | `report_schedules` | `view`, `frequency`, `active`, `last_sent_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load, view, period | `form_show`, `tabs_view_change`, `dp_start_change`, `dp_end_change` | `get_analytics`, `list_reports` | The view's rows and my reports |
| Export | `btn_csv_click`, `btn_pdf_click` | `export_view` | A file downloads |
| Schedule | `btn_schedule_click` | `schedule_report` | Saved |
| Stop | `btn_cancel_report_click` | `cancel_report` | Stopped |
| Show a longer period | `btn_year_click` | `get_analytics` | “From” is set 12 months back and “To” to today, and the rows load again |

Errors of this form:

- On `dp_end`: `bad_range` `analytics.range.error`; the rows shown before stay.
- In a `Snackbar`: `unknown_view` and `not_yours` `common.action.refused.error`; after “Schedule” `analytics.scheduled.message`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:bar_chart` |
| Heading | `analytics.empty.heading` |
| Body text | `analytics.empty.body` |
| Primary action | `btn_year` |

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
| `analytics.title` | Analytics |
| `analytics.view.tabs.tooltip` | Choose which breakdown to see. |
| `analytics.view.services` | By service |
| `analytics.view.people` | By team member |
| `analytics.view.channels` | By channel |
| `analytics.view.activity` | Team activity |
| `analytics.from.tooltip` | Start of the period. |
| `analytics.from.label` | From |
| `analytics.to.tooltip` | End of the period. |
| `analytics.to.label` | To |
| `analytics.grid.name.column` | Name |
| `analytics.grid.count.column` | Count |
| `analytics.grid.rate.column` | Rate |
| `analytics.csv.button.tooltip` | Download as a spreadsheet file. |
| `analytics.csv.button` | CSV |
| `analytics.pdf.button.tooltip` | Download as a PDF. |
| `analytics.pdf.button` | PDF |
| `analytics.frequency.tooltip` | How often to email this view. |
| `analytics.frequency.label` | Email me |
| `analytics.schedule.button.tooltip` | Email this view to me. |
| `analytics.schedule.button` | Schedule |
| `analytics.stop.button.tooltip` | Stop this report. |
| `analytics.stop.button` | Stop |
| `analytics.empty.heading` | No figures in this period |
| `analytics.empty.body` | Choose a longer period. |
| `analytics.daily` | Daily |
| `analytics.weekly` | Weekly |
| `analytics.monthly` | Monthly |
| `analytics.scheduled.message` | Report scheduled. |
| `help.process.analytics` | Use analytics |
| `analytics.range.error` | Choose a start before the end. |
| `analytics.year.button` | Show the last 12 months |
| `analytics.year.button.tooltip` | Look at the whole year. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.analytics` | `analytics_overview` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-23 | Breakdowns and export |
