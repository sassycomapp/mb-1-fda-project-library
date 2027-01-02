---
title: "mb-1-fda-c23-app1-question-qc-sections-8-13-confirm-extract"
doc-id: "mb-7d7dbf82"
updated: "2027-01-02"
type: record
aliases: ["mb-7d7dbf82"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 23 app1: UI Standards sections 8 and 13 whole; shared-f-001 screens.md screen section headings and the whole confirm page /_/api/account/confirm-email; the documents that record the step 23 deviation. The ledger rows themselves are not in this file: extract.py copies from documents only

## Passages

### 1. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 8. Controls and Text Styles

Lines 131 to 155. Section 8, whole

~~~~
## 8. Controls and Text Styles

1. A screen has at most one filled button, for its primary action. Secondary actions use outlined buttons; low-emphasis actions use text buttons.
2. Text styles follow the theme's type roles: page title `headline-large`; section title `headline-small`; card or panel title `title-medium`; body text `body-medium`; caption `body-small`. Field labels are the input components' own labels.
3. Text inputs, dropdowns and date pickers use the outlined appearance.
4. Dropdown items are set in code.
5. A password field hides its text.
6. A failed input shows the component's own error state, with the message in its supporting text.
7. A guided multi-step task uses the layout's sidesheet: the data of each step is carried in `self.item`, and the server is called once, at the last step. Signing in is not such a task: its steps stay on their centred card, and each step calls the server.
8. **Dialogs.** A `Dialog` has a headline, which is a phrase key, and its content sits in a `ColumnPanel` with the role of its width. Its action button is filled and named for what it does, never only "Confirm". An action that cannot be undone, or that stops something working, asks first in a dialog. One dialog shows at a time: a dialog that asks first takes the place of the one that is open, and choosing to do nothing brings that one back. Where the action itself is a cancellation, the other button says what is kept ("Keep booking"), never "Cancel". Its Cancel button is outlined. A filled button inside a dialog is the one filled button while the dialog is open.
9. **Messages.** The result of an action shows in a `Snackbar`, unless the screen requirement names another place.
10. **A refused or failed call never passes in silence.** A screen requirement lists the errors that are its own, each with its place and its text. These errors are the same on every form, so a screen requirement does not list them:

   | Error | What happens | Phrase key | English text |
   |---|---|---|---|
   | `not_allowed`, for a signed-in user | `Snackbar` | `common.action.refused.error` | You cannot do this. Reload the page and try again. |
   | `not_allowed`, when the session has ended | The sign-in page opens, and after sign-in the same form opens again | `auth.signin.idle.message` | You were signed out after 30 minutes without activity. Sign in again. |
   | `fresh_second_factor_needed` | The sign-in page opens, and after sign-in the form it came from opens and carries out the waiting action once | `auth.signin.fresh.message` | For your safety, sign in again to do this. |
   | `demo_read_only` | `Snackbar` | `common.demo_read_only.error` | The demo cannot be changed. Make changes in your own account. |
   | `rate_limited` | `Snackbar` | `common.rate_limited.error` | Too many tries. Wait a little, then try again. |
   | `not_found` | `Snackbar` | `common.not_found.error` | This is no longer here. Reload the page. |
   | No connection, `unavailable`, or any other failure | `Snackbar`; what the user typed stays | `common.failed.error` | That did not work. Try again. |

11. **Waiting.** While a form waits for its first data, and while an action runs, a `LoadingIndicator` named `load_wait` shows, with `label` `common.loading.label` "Please wait", and the button that started the action is disabled. A screen requirement does not list it.
12. **Typed work is not lost in silence.** When a user leaves a form, or a tab of it, with something typed or chosen and not saved, a `Dialog` named `dlg_leave` asks first: headline `common.leave.title` "Leave without saving?", text `common.leave.body` "What you changed here is not saved.", filled button `common.leave.button` "Leave", outlined button `common.leave.stay.button` "Keep editing". The Cancel button of a dialog, search fields and filters do not ask. A palette that is only previewed does not ask: the saved one returns. A screen requirement does not list it.
~~~~

### 2. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 13. Accessibility

Lines 191 to 203. Section 13, whole

~~~~
## 13. Accessibility

1. Every form meets WCAG 2.2 AA.
2. Every flow can be completed by keyboard, in a logical order, and keyboard focus is always visible.
3. A dialog or sidesheet holds keyboard focus until it closes, and Escape closes it.
4. Every icon-only button has a name: its `label`. A `Switch` has a `label` too.
5. Every error message says what to fix.
6. No state is shown by colour alone: error, success and required states also carry an icon and a text.
7. Every text and control colour pair reaches 4.5:1 contrast for normal text and 3:1 for large text and controls, in light and dark mode.
8. Every touch target is at least 44 by 44 pixels, with at least 8 pixels between neighbouring targets.
9. Motion follows the user's reduced-motion setting.
10. Every picture has its `alt_text`: what it holds, or empty where the text beside it says the same.
11. A `Text` that appears with a result or an error has `live` True, so a screen reader speaks it.
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > LoginForm

Lines 13 to 13. Screen section heading 1 of 6

~~~~
## LoginForm
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > SetPasswordForm

Lines 171 to 171. Screen section heading 2 of 6

~~~~
## SetPasswordForm
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > UsersForm

Lines 305 to 305. Screen section heading 3 of 6

~~~~
## UsersForm
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > AccountForm

Lines 491 to 491. Screen section heading 4 of 6

~~~~
## AccountForm
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > AuditForm

Lines 692 to 692. Screen section heading 5 of 6

~~~~
## AuditForm
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > Page: ConfirmEmail

Lines 860 to 937. Screen section 6 of 6: the confirm page, whole

~~~~
## Page: ConfirmEmail

A server-served page, not an Anvil form: it is built from these requirements as plain HTML, coloured from the saved palette, so it uses native HTML elements in place of theme components. It shows in the user's language.

### 1. Form

| Item | Value |
|---|---|
| Page name | `auth.ConfirmEmail` |
| Purpose | Confirm a new sign-in email from the emailed link |
| Screen type and width | Sign-in, 400px, centred card |
| Layout | None: a server-served page sits on no layout |
| Route | `/_/api/account/confirm-email` |

### 2. Elements

| Element | HTML element | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `txt_title` | `<h1>` | The one heading of the page | headline-small | — | — |
| `btn_confirm` | `<button type="submit">` | A button, so that a mail program that opens links by itself confirms nothing | — | — | `account.email.confirm.button.tooltip` |
| `txt_result` | `<p role="status">` | Read out by screen readers when it appears | body-medium | — | — |
| `lnk_help` | `<a>` | Opens the help video in a new tab; the theme's help menu cannot stand in a server-served page | — | — | `account.email.confirm.help.tooltip` |

### 3. Data

The page shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Confirm | `btn_confirm_click` | `confirm_email_change` | The button goes and `txt_result` shows `account.email.confirm.done` |
| Watch the help video | `lnk_help_click` | none | The video opens in a new tab |

Errors of this page, all in `txt_result`: `used` `account.email.confirm.used.error`, `expired` `account.email.confirm.expired.error`, `not_found` `account.email.confirm.not_found.error`, `email_taken` `account.email.taken.error`.

### 5. Empty State

No empty state: the page asks for one confirmation.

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
| `account.email.confirm.title` | Confirm your new email |
| `account.email.confirm.button` | Confirm this email |
| `account.email.confirm.button.tooltip` | Use this as your sign-in email. |
| `account.email.confirm.help.tooltip` | Watch a short video about your account. |
| `account.email.confirm.help.link` | Help |
| `account.email.confirm.done` | Your sign-in email is changed. |
| `account.email.confirm.used.error` | This link was already used. If your email did not change, ask for the change again in My account. |
| `account.email.confirm.expired.error` | This link has expired. Ask for the change again in My account. |
| `account.email.confirm.not_found.error` | This link is not valid. Ask for the change again in My account. |
| `account.email.taken.error` | Another account uses this address. Ask for the change again in My account with a different address. |
| `help.process.account` | Change your details and password |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.account` | `account_details` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The last step of changing the sign-in email |
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-receipt.md` > Deviation

Lines 45 to 47. What the step receipt says under Deviation

~~~~
## Deviation

None. The corrections were made with the review, as the build plan agreed with David on 1 January 2027 sets out (`C:\pdlf\pdlf-library\claudes-workshop\mb-1-fda-build-plan.md`, section 2, part B). David decided on 2 January 2027 that the ratings and the comparison of every element are made for all features, and both are made.
~~~~

### 10. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > How to read it

Lines 14 to 14. What the design review says on ratings, theme comparison and the decision of 2 January 2027

~~~~
- **Reviews.** Usability: the seven passes of `/plan-design-review`, rated 0 to 10 for each of the 24 features. Theme usage: every element against every component of `usage-guide.md` sections 6 and 7. David decided on 2 January 2027 that no feature goes without either. The always-available controls: UI Standards section 12. Accessibility: UI Standards section 13.
~~~~
