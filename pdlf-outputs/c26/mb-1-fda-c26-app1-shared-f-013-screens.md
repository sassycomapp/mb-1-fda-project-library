---
title: "shared-f-013-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-3f76b0b4"
type: record
aliases: ["mb-3f76b0b4"]
---
# shared-f-013 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## PlanForm

There is no change-plan button (D25). An annual plan and a referral kit are added only where the product has them.

### 1. Form

| Item | Value |
|---|---|
| Module path | `billing.PlanForm` |
| Purpose | The plan, the next renewal and the way to payment and invoices |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `plan_billing` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_plan` | `Card` with `CardContentContainer` | Keeps everything about “Plan and billing” together as one subject | — | — | — |
| `hdg_plan` | `Heading` | Names the “Plan and billing” panel, as `Card` has no title of its own | title-medium | — | — |
| `li_plan` | `ListItem` | The plan and the next renewal date | — | — | — |
| `rp_lines` | `RepeatingPanel` (standard) of `ListItem` | The lines of the next invoice and the total | — | — | — |
| `btn_portal` | `Button` (filled) | Filled: “Payment and invoices” is the main action | — | — | `plan.portal.button.tooltip` |
| `text_none` | `Text` | For an account with no subscription (rule 14) | body-medium | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| plan and lines | `plan_summary` | `plan`, `renews_on`, `currency`, `lines`, `total` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_plan_summary` | The plan and invoice preview |
| Payment and invoices | `btn_portal_click` | `get_portal_link` | Paddle's page opens |

Errors of this form:

- In a `Snackbar`: `mgmt_unavailable` `plan.unavailable.error`.
- `no_subscription`: `text_none` shows and “Payment and invoices” is hidden.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:receipt_long` |
| Heading | `plan.empty.heading` |
| Body text | `plan.empty.body` |
| Primary action | `btn_portal` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | none |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `plan.title` | Plan and billing |
| `plan.total` | Total before tax |
| `plan.portal.button.tooltip` | Open Paddle to change your card or see invoices. |
| `plan.portal.button` | Payment and invoices |
| `plan.none.body` | This account has no subscription. |
| `plan.empty.heading` | No plan details yet |
| `plan.empty.body` | Your plan details appear here soon. |
| `plan.unavailable.error` | Cannot reach billing just now. Try again. |
| `help.process.plan` | Your plan and invoices |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.plan` | `settings_plan` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-32 | The Plan tab |

## SuspendedForm

A visitor or customer sees only the "Temporarily unavailable" text, with no reason.

### 1. Form

| Item | Value |
|---|---|
| Module path | `billing.SuspendedForm` |
| Purpose | The one page shown while the account is suspended, or the public site is unavailable |
| Screen type and width | Sign-in width, 400px |
| Layout | `layouts.BlankLayout` |
| Route | Shown in place of any page |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title: the reason | headline-large | — | — |
| `text_body` | `Text` | The detail for the reason and the role | body-medium | — | — |
| `btn_payment` | `Button` (filled) | Filled: “Manage payment” is the main action (Owner and payment reason only) | — | — | `suspended.payment.button.tooltip` |
| `btn_settings` | `Button` (text) | Open to Owners | — | — | `suspended.settings.button.tooltip` |
| `btn_help` | `Button` (text) | Open to Owners | — | — | `suspended.help.button.tooltip` |
| `btn_export` | `Button` (text) | Open to Owners | — | — | `suspended.export.button.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_account_state` | The reason, dates and buttons for the role |
| Manage payment | `btn_payment_click` | `get_portal_link` | Paddle's page opens |
| Open Settings, Help or export | `btn_settings_click`, `btn_help_click`, `btn_export_click` | none | Those screens open |

Errors of this form:

- In a `Snackbar`: `mgmt_unavailable` `plan.unavailable.error`.
- `no_subscription`: “Manage payment” is hidden and `suspended.other.body` shows.

### 5. Empty State

No empty state: the form asks for input and lists no data.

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
| `suspended.payment.title` | Payment is needed to continue |
| `suspended.exit.title` | This account is closing |
| `suspended.other.title` | This account is suspended |
| `suspended.public.title` | Temporarily unavailable |
| `suspended.payment.body` | Customers lose access on {closed_date}; the account closes on {exit_date}. |
| `suspended.ask.body` | Please ask the business owner. |
| `suspended.exit.body` | Your data is copied into your business's own Cloudflare storage. |
| `suspended.other.body` | Contact support@mybizz.live. |
| `suspended.public.body` | Please try again later. |
| `suspended.payment.button.tooltip` | Open Paddle to pay. |
| `suspended.payment.button` | Manage payment |
| `suspended.settings.button.tooltip` | Open settings. |
| `suspended.settings.button` | Settings |
| `suspended.help.button.tooltip` | Ask Mybizz for help. |
| `suspended.help.button` | Help |
| `suspended.export.button.tooltip` | Export your data. |
| `suspended.export.button` | Export data |
| `help.process.suspended` | If your account is suspended |
| `plan.unavailable.error` | Cannot reach billing just now. Try again. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.suspended` | `account_suspended` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-32 | Payment-needed page |
