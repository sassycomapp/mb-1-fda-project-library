---
title: "mb-1-fda-c23-app1-task-02-screens-f-001-extract"
doc-id: "mb-40d3a2c7"
updated: "2027-01-01"
type: record
aliases: ["mb-40d3a2c7"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 02: the screen requirement of auth.LoginForm, the layout it sits on, flow UF-01 and its index row

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > LoginForm

Lines 13 to 109. LoginForm, the whole requirement

~~~~
## LoginForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `auth.LoginForm` |
| Purpose | Sign in with email and password, then the second factor; ask for a new password |
| Screen type and width | Sign-in, 400px, centred card |
| Layout | `layouts.BlankLayout` |
| Route | `/sign-in` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_signin` | `Card` with `CardContentContainer` | One centred card (UI Standards section 7) | — | — | — |
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `txt_email` | `TextBox` (outlined) | One line for “Email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `auth.signin.email.tooltip` |
| `txt_password` | `TextBox` (outlined) | `hide_text` hides the password (UI Standards section 8) | — | — | `auth.signin.password.tooltip` |
| `btn_signin` | `Button` (filled) | Filled: “Sign in” is the main action | — | — | `auth.signin.submit.button.tooltip` |
| `btn_forgot` | `Button` (text) | Text button: “Forgot password?” is a side action, kept quiet | — | — | `auth.signin.forgot.button.tooltip` |
| `txt_code` | `TextBox` (outlined) | One line for “6-digit code”, with the label and `error` state built in | — | — | `auth.signin.code.tooltip` |
| `btn_verify` | `Button` (filled) | Filled: “Verify” is the main action of the second step (shown in place of `btn_signin`) | — | — | `auth.signin.verify.button.tooltip` |
| `btn_passkey` | `Button` (outlined) | The other kind of second factor | — | — | `auth.signin.passkey.button.tooltip` |
| `btn_reset_factor` | `Button` (text) | Text button: “Lost your second factor?” is a side action, kept quiet | — | — | `auth.signin.reset_factor.button.tooltip` |
| `load_wait` | `LoadingIndicator` | A short wait of unknown length | — | — | — |
| `text_message` | `Text` | Error or result, with an icon so that colour is not the only signal | body-medium | — | — |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Sign in | `btn_signin_click` | `sign_in` | The second-factor step shows, or one message for a wrong or locked sign-in |
| Verify code | `btn_verify_click` | `sign_in` with the code as the second factor | Signed in; the home screen of the role opens, or the page the user was on |
| Use passkey | `btn_passkey_click` | `sign_in` with the passkey as the second factor | Signed in; the home screen of the role opens, or the page the user was on |
| Forgot password | `btn_forgot_click` | none (`anvil.users.send_password_reset_email`) | The same message whether or not the address exists |
| Lost second factor | `btn_reset_factor_click` | none (`anvil.users.send_mfa_reset_email`) | An email with a link valid for 10 minutes |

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
| `auth.signin.title` | Sign in |
| `auth.signin.email.tooltip` | The email address of your account. |
| `auth.signin.email.label` | Email |
| `auth.signin.password.tooltip` | Your password. It is hidden as you type. |
| `auth.signin.password.label` | Password |
| `auth.signin.submit.button.tooltip` | Sign in to your account. |
| `auth.signin.submit.button` | Sign in |
| `auth.signin.forgot.button.tooltip` | Get an email to set a new password. |
| `auth.signin.forgot.button` | Forgot password? |
| `auth.signin.code.tooltip` | The code your authenticator app shows now. |
| `auth.signin.code.label` | 6-digit code |
| `auth.signin.verify.button.tooltip` | Check the code and sign in. |
| `auth.signin.verify.button` | Verify |
| `auth.signin.passkey.button.tooltip` | Sign in with your device's passkey or a security key. |
| `auth.signin.passkey.button` | Use passkey or security key |
| `auth.signin.reset_factor.button.tooltip` | Get an email to set up a new one. |
| `auth.signin.reset_factor.button` | Lost your second factor? |
| `auth.signin.failed.error` | Email or password not accepted. Check both, or wait 15 minutes after several tries. |
| `auth.signin.code.error` | That code was not accepted. Enter the code your app shows now. |
| `auth.signin.email_sent.message` | If the address has an account, an email is on its way. |
| `auth.signin.idle.message` | You were signed out after 30 minutes without activity. Sign in again. |
| `auth.signin.fresh.message` | For your safety, sign in again to do this. |
| `help.process.signin` | Sign in |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.signin` | `account_sign_in` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-01 | The whole sign-in |
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements

Lines 227 to 232. BlankLayout elements, as written, before the correction of f-010-35

~~~~
### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `layout_shell` | `m3.Layouts.NavigationDrawerLayout` | Every layout is built on a theme layout; only the help menu fills a slot | — | — | — |
| `help_menu` | `components.HelpMenu` in slot `app_bar_links` | Help videos on every page (UI Standards section 12) | — | — | — |
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Setting up

Lines 16 to 19. UF-01, and UF-02 for the first Owner

~~~~
| Flow | Who | Steps | Ends with |
|---|---|---|---|
| UF-01 Sign in | Team | Email and password, then second factor; first time: set password from the invitation and enrol the second factor (05) | The home screen, the action queue |
| UF-02 Set up the business (CF-2) | Owner | Wizard at first sign-in: language, business profile, AI helper, tone, services, lead rules, team and calendars, channels, storage, approval, follow-up, legal, website code, contact import; optional steps can be skipped and resumed (40) | The instance is live |
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Mybizz-FDA App 1: screen requirement index

Lines 13 to 14. Head of the index

~~~~
| Order | Form | Ticket | Feature | Screens file | State | Help videos | Written |
|---|---|---|---|---|---|---|---|
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Mybizz-FDA App 1: screen requirement index

Lines 22 to 23. The sign-in forms, their state and help videos

~~~~
| 8 | auth.LoginForm | 05 | f-001 | [[[default:shared-features/shared-f-001/screens]]](C:/dev/project-library-global/shared-features/shared-f-001/screens.md) | new | account_sign_in | yes |
| 9 | auth.SetPasswordForm | 05 | f-001 | [[[default:shared-features/shared-f-001/screens]]](C:/dev/project-library-global/shared-features/shared-f-001/screens.md) | new | account_first_sign_in | yes |
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-architecture-reference.md` > 10. Startup and Authentication Routing

Lines 234 to 238. Start-up and sign-in routing

~~~~
## 10. Startup and Authentication Routing

- The startup form, `auth.LoginForm`, applies the saved palette and mode, then routes: no signed-in user → sign-in; signed-in user with setup incomplete → setup wizard (Owner only; other roles see a "setup in progress" page); otherwise → action queue.
- Anvil Users service: email and password, two-factor authentication required for every team member, the Owner on FIDO2 ([[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md)).
- New sign-ups are off; users are created by Mgmt (the Owner) or by the Owner or a Manager (other team members, f-001 rule 16).
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1480 to 1481. Roles of the sign-in forms

~~~~
  auth.LoginForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
  auth.SetPasswordForm: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
~~~~
