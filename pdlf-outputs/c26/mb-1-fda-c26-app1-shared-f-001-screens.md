---
title: "shared-f-001-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-2090755f"
type: record
aliases: ["mb-2090755f"]
---
# shared-f-001 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## LoginForm

One state of the card shows at a time:

1. **First step:** email and password.
2. **Second step:** only the kinds of second factor that the account has, and `btn_reset_factor`.
3. **Setup in progress:** a Manager, Admin or Staff member who signs in before the setup is finished sees `auth.signin.setup.message` and `btn_signout`.
4. **Owner's devices:** an Owner with fewer than two registered devices, or with any other kind of second factor, sees `btn_add_passkey` until two devices are registered. With setup finished the text is `auth.signin.owner_factor.message` and `btn_continue` shows; with setup not finished it is `auth.signin.owner_factor.setup.message` and `btn_signout` shows.

The form is opened with a reason:

- **None:** the page load routes a signed-in user, as the actions state.
- **`idle`:** the session had ended; `auth.signin.idle.message` shows, and after sign-in the form it came from opens.
- **`reset`:** a password was set on an account that has a second factor; `auth.setpw.reset_done.message` shows.
- **`fresh`:** an action needs a fresh second factor. `auth.signin.fresh.message` shows and there is no routing. After sign-in the form it came from opens, and its `form_show` carries out the waiting action once. The action and its values are held in the browser only.

`get_public_header` and the setup state are wired with the tickets that build them.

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
| `img_logo` | `Image` (standard), `height` 40, `alt_text` empty | The business's logo; the theme has no component that shows a stored picture, and the name beside it says the same | — | — | — |
| `text_business_name` | `Text` | Shows whose sign-in this is | body-large | — | — |
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `text_step` | `Text` | Says which of the two steps shows | body-small | — | — |
| `txt_email` | `TextBox` (outlined) | One line for “Email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `auth.signin.email.tooltip` |
| `txt_password` | `TextBox` (outlined) | `hide_text` hides the password (UI Standards section 8) | — | — | `auth.signin.password.tooltip` |
| `btn_signin` | `Button` (filled) | Filled: “Sign in” is the main action | — | — | `auth.signin.submit.button.tooltip` |
| `btn_forgot` | `Button` (text) | Text button: “Forgot password?” is a side action, kept quiet | — | — | `auth.signin.forgot.button.tooltip` |
| `txt_code` | `TextBox` (outlined), `type` tel | One line for “6-digit code”, with the label and `error` state built in; the number keyboard comes up | — | — | `auth.signin.code.tooltip` |
| `btn_verify` | `Button` (filled) | Filled: “Verify” is the main action of the second step (shown in place of `btn_signin`) | — | — | `auth.signin.verify.button.tooltip` |
| `btn_passkey` | `Button` (outlined) | The other kind of second factor | — | — | `auth.signin.passkey.button.tooltip` |
| `btn_reset_factor` | `Button` (text) | Text button: “Lost your second factor?” is a side action, kept quiet | — | — | `auth.signin.reset_factor.button.tooltip` |
| `btn_back` | `Button` (outlined) | Outlined: the way back, on the second step and on the first step of a fresh sign-in | — | — | `common.back.button.tooltip` |
| `btn_add_passkey` | `Button` (filled) | Filled: the main action of the Owner's devices state | — | — | `auth.setpw.passkey.button.tooltip` |
| `btn_continue` | `Button` (text) | Text button: going on without the Owner actions is a side action, kept quiet | — | — | `auth.signin.owner_factor.later.button.tooltip` |
| `btn_signout` | `Button` (outlined) | Outlined: the way out of a state that cannot go on | — | — | `nav.account.menu.signout.tooltip` |
| `load_wait` | `LoadingIndicator`, `label` `common.loading.label` | A short wait of unknown length | — | — | — |
| `text_message` | `Text`, `live` True | Error or result, with an icon so that colour is not the only signal | body-medium | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| `img_logo` | `business_profile` | `logo` |
| `text_business_name` | `business_profile` | `business_name` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_public_header`, `get_my_account` | Name and logo show. With no valid session the first step shows. A signed-in user is routed in this order: the Owner's devices state while `owner_factor_needed` is true; `onboarding.WizardForm` for an Owner whose setup is not finished; the setup state for another role; otherwise the home screen of the role |
| Sign in | `btn_signin_click`, `txt_password_pressed_enter` | `sign_in` | The second-factor step shows, or one message for a wrong or locked sign-in |
| Verify code | `btn_verify_click`, `txt_code_pressed_enter` | `sign_in` with the code as the second factor | Signed in; the user is routed as at page load, and where there is a form to return to, that form opens in place of the home screen |
| Use passkey | `btn_passkey_click` | `sign_in` with the passkey as the second factor | As “Verify code” |
| Forgot password | `btn_forgot_click` | `request_password_reset` | `auth.signin.email_sent.message`, the same whether or not the address has an account. With no address typed, `txt_email` shows `auth.signin.email.required.error` and nothing is sent |
| Lost second factor | `btn_reset_factor_click` | `request_factor_reset` | `auth.signin.reset_factor.message`, the same for every address; only a Customer gets a link, valid for 10 minutes |
| Back | `btn_back_click` | none | From the second step to the first; from the first step of a fresh sign-in to the form the user came from, without the waiting action |
| Add a device | `btn_add_passkey_click` | `add_second_device` | The device is registered. When two are registered, every other kind of second factor is removed and the user is routed as at page load |
| Continue for now | `btn_continue_click` | none | The home screen opens; the Owner-only functions stay refused |
| Sign out | `btn_signout_click` | none (`anvil.users.logout`) | The first step shows |

Errors of this form:

- `signin_failed`, and `rate_limited` of `sign_in`: `text_message` with icon `mi:error` shows `auth.signin.failed.error`, the same for a wrong password, a locked address, an invited and a deactivated account. A wrong code shows on `txt_code` as `auth.signin.code.error`.
- `mfa_required`: no error; the second step shows.
- `rate_limited` of `request_password_reset` and `request_factor_reset`: `text_message` shows `auth.signin.reset.rate_limited.error`.
- `not_fido2` and `same_device`: `text_message` shows `auth.signin.owner_factor.no_passkey.error` or `auth.setpw.same_device.error`.
- The device cannot use a passkey, or the user stops: `text_message` shows `auth.passkey.unsupported.error` or `auth.passkey.cancelled.error`.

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
| `auth.signin.reset_factor.button.tooltip` | See how to get back in. |
| `auth.signin.reset_factor.button` | Lost your second factor? |
| `auth.signin.reset_factor.message` | Team members: ask an Owner or Manager to let you back in. Owners: sign in with your other device. Customers with an account: look for a link in your email. |
| `auth.signin.failed.error` | Email or password not accepted. Check both, or wait 15 minutes after several tries. |
| `auth.signin.code.error` | That code was not accepted. Enter the code your app shows now. |
| `auth.signin.email_sent.message` | If the address has an account, an email is on its way. |
| `auth.signin.idle.message` | You were signed out after 30 minutes without activity. Sign in again. |
| `auth.signin.fresh.message` | For your safety, sign in again to do this. |
| `auth.signin.email.required.error` | Enter your email address first. |
| `auth.signin.reset.rate_limited.error` | Too many requests. Wait 15 minutes, then try again. |
| `auth.signin.setup.message` | Setup is still in progress. Try again when the Owner has finished it. |
| `auth.signin.owner_factor.message` | Owners sign in with two devices, each a passkey or a security key. Add a device now, so that a lost one never locks you out. |
| `auth.signin.owner_factor.setup.message` | Owners sign in with two devices, each a passkey or a security key. Add a device to go on with the setup. |
| `auth.signin.owner_factor.later.button` | Continue for now |
| `auth.signin.owner_factor.later.button.tooltip` | Go on without the Owner actions. |
| `auth.signin.owner_factor.no_passkey.error` | This is not a passkey or a security key. Use another device. |
| `auth.setpw.same_device.error` | This device is already registered. Use another one. |
| `auth.setpw.passkey.button` | Use passkey or security key |
| `auth.setpw.passkey.button.tooltip` | Add this device's passkey or a security key. |
| `auth.setpw.reset_done.message` | Your password is changed. Sign in with it and your second factor. |
| `auth.passkey.unsupported.error` | This device cannot use a passkey. Use a security key, or another device. |
| `auth.passkey.cancelled.error` | The passkey was not used. Try again. |
| `auth.step.label` | Step {number} of 2 |
| `common.back.button` | Back |
| `common.back.button.tooltip` | Go back. |
| `common.loading.label` | Please wait |
| `nav.account.menu.signout` | Sign out |
| `nav.account.menu.signout.tooltip` | Leave your account on this device. |
| `help.process.signin` | Sign in |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.signin` | `account_sign_in` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-01 | The whole sign-in |

## SetPasswordForm

The emailed link signs the person in for this form only. A link that signs no one in, expired or used, hides every field and shows `auth.setpw.link.error` with `btn_signin_page`.

### 1. Form

| Item | Value |
|---|---|
| Module path | `auth.SetPasswordForm` |
| Purpose | Set a password from an emailed link and enrol the second factor (an Owner: two devices); or, from the link for a lost second factor, register a new one with the present password |
| Screen type and width | Sign-in, 400px, centred card |
| Layout | `layouts.BlankLayout` |
| Route | `/set-password`, opened from the emailed link |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_setpw` | `Card` with `CardContentContainer` | One centred card | — | — | — |
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `text_step` | `Text` | Says which of the two steps shows | body-small | — | — |
| `txt_password` | `TextBox` (outlined), `supporting_text` `auth.setpw.password.support` | `hide_text` keeps the password unreadable on screen; the supporting text states the rule | — | — | `auth.setpw.password.tooltip` |
| `txt_repeat` | `TextBox` (outlined) | `hide_text` keeps “Repeat password” unreadable on screen | — | — | `auth.setpw.repeat.tooltip` |
| `btn_save_password` | `Button` (filled) | Filled: “Set password” is the main action of the first step | — | — | `auth.setpw.submit.button.tooltip` |
| `text_factor` | `Text` | Explains the second step; for an Owner it then asks for the second device | body-medium | — | — |
| `btn_use_passkey` | `Button` (outlined) | One of the two kinds of second factor | — | — | `auth.setpw.passkey.button.tooltip` |
| `btn_use_app` | `Button` (outlined) | The other kind; hidden for an Owner | — | — | `auth.setpw.app.button.tooltip` |
| `text_qr` | `Text` | Says what to do with the picture | body-medium | — | — |
| `img_qr` | `Image` (standard), `alt_text` empty | The theme has no component that shows a picture; the text above it and the key below it say the same | — | — | — |
| `text_key` | `Text` | The same key in letters, for an authenticator app on this device | body-medium | — | — |
| `btn_copy_key` | `Button` (outlined) | Outlined: copies the key into the app | — | — | `auth.setpw.key.copy.button.tooltip` |
| `txt_code` | `TextBox` (outlined), `type` tel | One line for “6-digit code”, with the label and `error` state built in; the number keyboard comes up | — | — | `auth.setpw.code.tooltip` |
| `btn_confirm_code` | `Button` (filled) | Filled: “Confirm” is the main action of the authenticator step | — | — | `auth.setpw.confirm.button.tooltip` |
| `btn_signin_page` | `Button` (outlined) | Outlined: the way on from a link that no longer works | — | — | `auth.setpw.signin.button.tooltip` |
| `text_message` | `Text`, `live` True | Error or result, with an icon | body-medium | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| role that decides the factor choice | `users` | `role` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | none | The password step shows, or the message of a link that no longer works |
| Set password | `btn_save_password_click`, `txt_repeat_pressed_enter` | `set_password`, `get_my_account` | Saved. When `set_password` answers `second_factor_needed` true, the second step shows, with the factors the role may use. When it answers false, the account already has a second factor, and `auth.LoginForm` opens with reason `reset` |
| Use passkey | `btn_use_passkey_click` | none (Anvil Users MFA); `add_second_device` for an Owner's second device | The passkey is enrolled. For an Owner `text_factor` shows `auth.setpw.second_device.body` and the button registers the second device. Then `auth.LoginForm` opens with no reason and routes the user: the setup wizard, the setup state or the home screen |
| Opened from the link for a lost second factor | `form_show` | none | `txt_password` shows with the label `auth.setpw.current.label`, `txt_repeat` and `btn_save_password` are hidden, and the factor buttons show |
| Register the new factor | `btn_use_passkey_click`, `btn_confirm_code_click` | `replace_second_factor` | The old factor is replaced (an Owner registers two devices first) and the sign-in page opens, or the reason shows |
| Use authenticator app | `btn_use_app_click` | none (Anvil Users MFA) | The QR picture and code field show |
| Copy the key | `btn_copy_key_click` | none | The key is copied; a `Snackbar` shows `auth.setpw.key.copied.message` |
| Confirm code | `btn_confirm_code_click`, `txt_code_pressed_enter` | none (Anvil Users MFA) | The factor is enrolled and `auth.LoginForm` opens with no reason and routes the user |
| Go to sign-in | `btn_signin_page_click` | none | `auth.LoginForm` opens |

Errors of this form:

- On `txt_password`: `password_too_short` `auth.setpw.short.error`, `password_breached` `auth.setpw.breached.error`, `password_has_context_word` `auth.setpw.context.error`, `wrong_password` `account.password.wrong.error`.
- On `txt_repeat`: two passwords that differ, `auth.setpw.mismatch.error`.
- On `txt_code`: a wrong code, `auth.setpw.code.error`.
- In `text_message`: `expired` and `used` `auth.setpw.link.error`; `same_device` `auth.setpw.same_device.error`; `not_fido2` `auth.signin.owner_factor.no_passkey.error`; `two_devices_needed` `auth.setpw.second_device.body`; a device that cannot use a passkey `auth.passkey.unsupported.error`; a passkey step that the user stops `auth.passkey.cancelled.error`.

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
| `auth.setpw.title` | Set your password |
| `auth.setpw.password.tooltip` | At least 8 characters. |
| `auth.setpw.password.label` | New password |
| `auth.setpw.repeat.tooltip` | Type the same password again. |
| `auth.setpw.repeat.label` | Repeat password |
| `auth.setpw.submit.button.tooltip` | Save your password and go on. |
| `auth.setpw.submit.button` | Set password |
| `auth.setpw.factor.body` | Add a second step to your sign-in. Owners use a passkey or security key. |
| `auth.setpw.second_device.body` | Now add a second device, such as your phone or a security key. If you lose one, the other lets you in. Without both, nobody can let you back in unless the business has another Owner. |
| `auth.setpw.same_device.error` | This device is already registered. Use another one. |
| `auth.setpw.current.label` | Your password |
| `auth.setpw.passkey.button.tooltip` | Add this device's passkey or a security key. |
| `auth.setpw.passkey.button` | Use passkey or security key |
| `auth.setpw.app.button.tooltip` | Add a code from an authenticator app. |
| `auth.setpw.app.button` | Use authenticator app |
| `auth.setpw.qr.label` | Scan this with your authenticator app |
| `auth.setpw.code.tooltip` | The code your app shows after scanning. |
| `auth.setpw.code.label` | 6-digit code |
| `auth.setpw.confirm.button.tooltip` | Check the code and finish. |
| `auth.setpw.confirm.button` | Confirm |
| `auth.setpw.short.error` | Use at least 8 characters. |
| `auth.setpw.breached.error` | This password appears in known leaks. Choose another. |
| `auth.setpw.context.error` | Do not use the business name, the app name or your email in the password. |
| `auth.setpw.mismatch.error` | The two passwords differ. Type them again. |
| `auth.setpw.link.error` | This link has expired or was used. Go to sign-in and use Forgot password?, or ask the person who invited you for a new one. |
| `auth.setpw.signin.button` | Go to sign-in |
| `auth.setpw.signin.button.tooltip` | Open the sign-in page. |
| `auth.setpw.password.support` | At least 8 characters. Not the business name or your email. |
| `auth.setpw.key.label` | Or type this key into your app: |
| `auth.setpw.key.copy.button` | Copy key |
| `auth.setpw.key.copy.button.tooltip` | Copy the key. |
| `auth.setpw.key.copied.message` | Key copied. |
| `auth.setpw.code.error` | That code was not accepted. Enter the code your app shows now. |
| `account.password.wrong.error` | The current password is not right. Type it again. |
| `auth.signin.owner_factor.no_passkey.error` | This is not a passkey or a security key. Use another device. |
| `auth.passkey.unsupported.error` | This device cannot use a passkey. Use a security key, or another device. |
| `auth.passkey.cancelled.error` | The passkey was not used. Try again. |
| `auth.step.label` | Step {number} of 2 |
| `help.process.first_signin` | Set up your sign-in |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.first_signin` | `account_first_sign_in` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-01 | The first-time step from the invitation |

## UsersForm

A row never offers an action the server refuses: none on the signed-in user's own role or status, none that removes the last active Owner, and for a Manager only Admin and Staff rows and roles. “Takes bookings” is the exception: an Owner or a Manager sets it on every row, the own row included. An active person's status icon takes `theme:status-success` and an invited person's `theme:status-pending`. “Takes bookings” (`mnu_practitioner`) calls a function of f-031 and is wired with the f-031 ticket that builds it.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.UsersForm` |
| Purpose | Invite team members, change roles, deactivate and end sessions |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `users` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `btn_invite` | `Button` (filled) | Filled: “Invite team member” is the main action of the list | — | — | `users.invite.button.tooltip` |
| `btn_audit` | `Button` (outlined) | Outlined: “Audit trail” ranks below the main action (Owner only) | — | — | `users.audit.button.tooltip` |
| `dg_users` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `text_status` | `Text` with icon | A short state with a word and an icon; `icon_color` carries the status colour, which `Chip` has no property for | body-medium | — | — |
| `ibm_row` | `IconButtonMenu`, `label` `users.row.menu` | Several actions of a row without a button for each | — | — | `users.row.menu.tooltip` |
| `mnu_role` | `MenuItem` | Menu row “Change role” acts on its own row only | — | — | `users.row.role.tooltip` |
| `mnu_resend` | `MenuItem` | Menu row “Send invitation again” acts on its own row only, only while invited | — | — | `users.row.resend.tooltip` |
| `mnu_status` | `MenuItem` | Menu row “Deactivate” acts on its own row only | — | — | `users.row.status.tooltip` |
| `mnu_practitioner` | `MenuItem` with `selected`, `trailing_icon` `mi:check` while on | Shows and changes whether this person takes bookings; only where the product has bookings | — | — | `users.row.practitioner.tooltip` |
| `mnu_sessions` | `MenuItem` | Owner only | — | — | `users.row.sessions.tooltip` |
| `mnu_let_in` | `MenuItem` | Menu row “Let back in” acts on its own row only, only on an active person, never on the own row | — | — | `users.row.let_in.tooltip` |
| `dlg_invite` | `Dialog`, modal form 480px, headline `users.invite.dialog.title`, `full_screen` True on a phone | A short form that keeps the list in view | — | — | — |
| `txt_name` | `TextBox` (outlined) | One line for “Full name”, with the label and `error` state built in | — | — | `users.invite.name.tooltip` |
| `txt_email` | `TextBox` (outlined) | One line for “Email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `users.invite.email.tooltip` |
| `dd_role` | `DropdownMenu` (outlined) | “Role”: one of the roles the caller may give, picked in one field without taking screen space; its `supporting_text` says what the chosen role may do | — | — | `users.invite.role.tooltip` |
| `btn_send_invite` | `Button` (filled) | Filled: “Send invitation” is the main action of the dialog | — | — | `users.invite.send.button.tooltip` |
| `btn_cancel` | `Button` (outlined) | Outlined: closes the dialog | — | — | `common.cancel.button.tooltip` |
| `dlg_role` | `Dialog`, modal form 480px, headline `users.row.role` | Chooses the new role | — | — | — |
| `dd_new_role` | `DropdownMenu` (outlined) | “Role”: the same field as `dd_role`, showing the present role | — | — | `users.invite.role.tooltip` |
| `btn_change_role` | `Button` (filled) | Filled: “Change role” is the main action of the dialog | — | — | `users.row.role.tooltip` |
| `btn_role_cancel` | `Button` (outlined) | Outlined: closes the dialog | — | — | `common.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline the title of the action below | Asks before a change that touches a person's access | — | — | — |
| `text_confirm` | `Text` | Says what will happen, and to whom | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: carries out the action and is named for it (`users.row.deactivate`, `users.row.reactivate`, `users.row.sessions` or `users.row.let_in`), with that action's tooltip | — | — | `users.row.status.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| name, email, role, status | `users` | `full_name`, `email`, `role`, `account_status` |
| last sign-in | `users` | `last_login` |
| `mnu_practitioner` | `users` | `is_practitioner` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `list_users` | The team list. While the user is alone in it, the empty state's heading and text show above it |
| Set who takes bookings | `mnu_practitioner_click` | `save_practitioner` | The person is offered, or no longer offered, for booking |
| Invite | `btn_send_invite_click` | `invite_user` | The person is listed as invited, and a `Snackbar` shows `users.invite.sent.message`; a fresh sign-in is asked first when the role is Owner |
| Open the audit trail | `btn_audit_click` | none | `settings.AuditForm` opens |
| Send again | `mnu_resend_click` | `resend_invitation` | A new link is sent, and a `Snackbar` shows `users.invite.sent.message` |
| Open the change of role | `mnu_role_click` | none | `dlg_role` opens with the present role |
| Choose a role | `dd_role_change`, `dd_new_role_change` | none | The line of the chosen role shows under the field |
| Change role | `btn_change_role_click` | `change_role` | After a fresh sign-in the dialog closes and the new role shows |
| Close the change of role | `btn_role_cancel_click` | none | The dialog closes and nothing is saved |
| Ask first | `mnu_status_click`, `mnu_sessions_click`, `mnu_let_in_click` | none | `dlg_confirm` opens with the title and text of the action |
| Deactivate or reactivate | `btn_do_click` | `set_account_status` | The new status shows |
| End sessions | `btn_do_click` | `end_user_sessions` | The person is signed out everywhere |
| Let back in | `btn_do_click` | `let_back_in` | After a fresh sign-in the person gets a link by email; `users.let_in.sent.message` shows |
| Do nothing | `btn_do_cancel_click` | none | The dialog closes and nothing changes |
| Open the invitation | `btn_invite_click` | none | The invitation dialog opens |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

Errors of this form:

- On `txt_email`: `email_in_use` `users.invite.in_use.error`.
- On `dd_role` or `dd_new_role`: `invalid_role` `users.role.invalid.error`.
- In a `Snackbar`: `email_not_sent` `users.invite.not_sent.error` for an invitation and `users.let_in.not_sent.error` for a link; `own_account` `users.own_account.error`; `last_owner` `users.last_owner.error`; `not_invited` `users.not_invited.error`; `not_active` `users.let_in.not_active.error`; `invalid` `users.practitioner.invalid.error`. `invalid_photo` does not arise, as no photo is sent from here.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:group_add` |
| Heading | `users.empty.heading` |
| Body text | `users.empty.body` |
| Primary action | `btn_invite` |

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
| `users.invite.button.tooltip` | Send an invitation by email. |
| `users.invite.button` | Invite team member |
| `users.audit.button.tooltip` | See who did what, and when. |
| `users.audit.button` | Audit trail |
| `users.grid.name.column` | Name |
| `users.grid.email.column` | Email |
| `users.grid.role.column` | Role |
| `users.grid.status.column` | Status |
| `users.grid.last.column` | Last sign-in |
| `users.status.invited` | Invited |
| `users.status.active` | Active |
| `users.status.deactivated` | Deactivated |
| `users.row.menu.tooltip` | Actions for this person. |
| `users.row.menu` | Actions |
| `users.row.role.tooltip` | Give this person another role. |
| `users.row.role` | Change role |
| `users.row.resend.tooltip` | Send the invitation again. |
| `users.row.resend` | Send invitation again |
| `users.row.status.tooltip` | Stop or restore this person's sign-in. |
| `users.row.deactivate` | Deactivate |
| `users.row.reactivate` | Reactivate |
| `users.row.practitioner.tooltip` | Choose whether people can book this person. |
| `users.row.practitioner` | Takes bookings |
| `users.row.sessions.tooltip` | Sign this person out everywhere now. |
| `users.row.sessions` | End sessions |
| `users.row.let_in.tooltip` | Help a person who lost the second factor. |
| `users.row.let_in` | Let back in |
| `users.invite.dialog.title` | Invite team member |
| `users.invite.name.tooltip` | The person's name. |
| `users.invite.name.label` | Full name |
| `users.invite.email.tooltip` | Where the invitation goes. |
| `users.invite.email.label` | Email |
| `users.invite.role.tooltip` | What this person may do. |
| `users.invite.role.label` | Role |
| `users.invite.send.button.tooltip` | Send it now. |
| `users.invite.send.button` | Send invitation |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `role.name.owner` | Owner |
| `role.name.manager` | Manager |
| `role.name.admin` | Admin |
| `role.name.staff` | Staff |
| `users.empty.heading` | No team members yet |
| `users.empty.body` | Invite the people who work with you. |
| `users.invite.sent.message` | Invitation sent. |
| `users.invite.in_use.error` | This email already has an account. Use another email, or find the person in the team list. |
| `users.invite.not_sent.error` | Email not sent. Use Send invitation again. |
| `users.confirm.deactivate.body` | Deactivate {name}? They are signed out and cannot sign in. |
| `users.confirm.sessions.body` | Sign {name} out everywhere? |
| `users.confirm.let_in.body` | Let {name} back in? First make sure it is really {name} who asks, in person or by phone. {name} gets a link by email to register a new second factor. |
| `users.let_in.sent.message` | Link sent. It works for 10 minutes. |
| `users.last_owner.error` | The business must keep one active Owner. Make another person an Owner first. |
| `users.role.invalid.error` | You cannot give this role. Choose another role. |
| `users.own_account.error` | You cannot change your own role or status. Ask another Owner or Manager to do it. |
| `users.not_invited.error` | This person has already accepted the invitation. Reload the page. |
| `users.let_in.not_active.error` | This person is not active. Reactivate the person first. |
| `users.let_in.not_sent.error` | Email not sent. Use Let back in again. |
| `users.practitioner.invalid.error` | This was not changed. Reload the page and try again. |
| `users.confirm.deactivate.title` | Deactivate team member |
| `users.confirm.reactivate.title` | Reactivate team member |
| `users.confirm.reactivate.body` | Reactivate {name}? They can sign in again. |
| `users.confirm.sessions.title` | End sessions |
| `users.confirm.let_in.title` | Let back in |
| `role.description.owner` | Everything, including users, the Vault and money settings. |
| `role.description.manager` | Day-to-day management, and Admin and Staff users. |
| `role.description.admin` | Bookings and customers. |
| `role.description.staff` | Their own calendar and assigned records. |
| `help.process.team_invite` | Invite a team member |
| `help.process.team_roles` | Change roles and access |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.team_invite` | `team_invite` |
| `help.process.team_roles` | `team_roles` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-03 | The whole of managing the team |

## AccountForm

My booking profile (`card_booking`) is built with the ticket of f-031 that builds `save_practitioner` and shows only to a person who takes bookings. My calendar (`card_calendar`) is built with the ticket of f-031.2 and shows only where the product has f-031.2. The calendar state comes from `get_calendar_connection` (f-031), so the common account function reads no booking data.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.AccountForm` |
| Purpose | The team member's own name, phone, language, password, sign-in email and calendar |
| Screen type and width | Editor, 900px, sectioned panels |
| Layout | `layouts.AdminLayout` |
| Route | `/account` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `card_profile` | `Card` with `CardContentContainer` | Keeps everything about “Your details” together as one subject | — | — | — |
| `hdg_profile` | `Heading` | Names the “Your details” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_name` | `TextBox` (outlined) | One line for “Full name”, with the label and `error` state built in | — | — | `account.name.tooltip` |
| `txt_phone` | `TextBox` (outlined) | One line for “Phone”, with the label and `error` state built in; `type` tel gives the number keyboard | — | — | `account.phone.tooltip` |
| `dd_language` | `DropdownMenu` (outlined) | “Language”: one of the offered languages, picked in one field without taking screen space | — | — | `account.language.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `card_password` | `Card` with `CardContentContainer` | Keeps everything about “Password” together as one subject | — | — | — |
| `hdg_password` | `Heading` | Names the “Password” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_old` | `TextBox` (outlined) | `hide_text` keeps “Current password” unreadable on screen | — | — | `account.password.old.tooltip` |
| `txt_new` | `TextBox` (outlined) | `hide_text` keeps “New password” unreadable on screen | — | — | `account.password.new.tooltip` |
| `txt_new_repeat` | `TextBox` (outlined) | `hide_text` keeps “Repeat new password” unreadable on screen; a second typing catches a slip | — | — | `account.password.repeat.tooltip` |
| `btn_password` | `Button` (outlined) | Outlined: “Change password” ranks below the main action | — | — | `account.password.button.tooltip` |
| `card_devices` | `Card` with `CardContentContainer` | Keeps everything about “Sign-in devices” together as one subject; Owner only | — | — | — |
| `hdg_devices` | `Heading` | Names the “Sign-in devices” panel, as `Card` has no title of its own | title-medium | — | — |
| `text_devices` | `Text` | Explains what replacing does | body-medium | — | — |
| `btn_replace_device` | `Button` (outlined) | Outlined: “Replace my other device” ranks below the main action | — | — | `account.devices.replace.button.tooltip` |
| `card_email` | `Card` with `CardContentContainer` | Keeps everything about “Sign-in email” together as one subject | — | — | — |
| `hdg_email` | `Heading` | Names the “Sign-in email” panel, as `Card` has no title of its own | title-medium | — | — |
| `text_current_email` | `Text` | Shows the current address | body-medium | — | — |
| `txt_new_email` | `TextBox` (outlined) | One line for “New email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `account.email.new.tooltip` |
| `btn_email` | `Button` (outlined) | Outlined: “Change email” ranks below the main action | — | — | `account.email.button.tooltip` |
| `card_booking` | `Card` with `CardContentContainer` | Keeps everything about “My booking profile” together as one subject | — | — | — |
| `hdg_booking` | `Heading` | Names the “My booking profile” panel, as `Card` has no title of its own | title-medium | — | — |
| `av_photo` | `Avatar`, `image` and `user_name` | The theme's component for a person's picture; shows the initials while there is none | — | — | — |
| `fu_photo` | `FileLoader`, `file_types` `image/jpeg, image/png` | “Photo (optional)” opens the device's file chooser | — | — | `account.booking.photo.tooltip` |
| `text_photo_support` | `Text` | Says that the photo is public, and its limits, also while tooltips are off | body-small | — | — |
| `text_photo_error` | `Text` with icon `mi:error`, `icon_color` `theme:error`, `live` True | Says why a photo was refused; hidden until then | body-small | — | — |
| `txt_specialisations` | `TextBox` (outlined), `supporting_text` `account.booking.specialisations.support` | One line for “What you specialise in (optional)”, with the label and `error` state built in | — | — | `account.booking.specialisations.tooltip` |
| `txt_meeting_link` | `TextBox` (outlined) | One line for “Video meeting link (optional)”, with the label and `error` state built in | — | — | `account.booking.link.tooltip` |
| `btn_save_booking` | `Button` (outlined) | Outlined: “Save booking profile” ranks below the main action | — | — | `account.booking.save.button.tooltip` |
| `card_calendar` | `Card` with `CardContentContainer` | Keeps everything about “My calendar” together as one subject | — | — | — |
| `hdg_calendar` | `Heading` | Names the “My calendar” panel, as `Card` has no title of its own | title-medium | — | — |
| `text_calendar_state` | `Text` with icon, `live` True | Says whether the calendar is connected | body-medium | — | — |
| `btn_connect` | `Button` (outlined) | Shown while not connected | — | — | `account.calendar.connect.button.tooltip` |
| `btn_disconnect` | `Button` (text) | Shown while connected | — | — | `account.calendar.disconnect.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `account.calendar.disconnect.title` | Asks before the calendar is disconnected | — | — | — |
| `btn_do` | `Button` (filled) | Filled: “Disconnect” is the main action of the dialog | — | — | `account.calendar.disconnect.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| `txt_name`, `txt_phone`, `dd_language` | `users` | `full_name`, `phone`, `language` |
| `text_current_email` | `users` | `email`, `pending_email` |
| `text_calendar_state` | `calendar_connections` | `connected` |
| `av_photo` | `users` | `photo`, `full_name` |
| `txt_specialisations` | `users` | `specialisations` |
| `txt_meeting_link` | `users` | `meeting_link` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_my_account`, `get_offered_languages`, `get_calendar_connection` | Fields filled; the calendar state shown. A new address that is not yet confirmed shows in `text_current_email` as `account.email.pending.message` |
| Save | `btn_save_click` | `update_my_account` | Saved; the page reloads in a new language |
| Change password | `btn_password_click` | `set_password` | Saved, or the reason on the field; the session goes on |
| Replace the other device | `btn_replace_device_click` | `replace_other_device` | After a fresh sign-in the new device is registered and the lost one no longer signs in |
| Change email | `btn_email_click` | `request_email_change` | After a fresh sign-in, a link goes to the new address |
| Choose a photo | `fu_photo_change` | none | The photo shows; a file of another type or over 5 MB is refused with `account.booking.photo.error` |
| Save booking profile | `btn_save_booking_click` | `save_practitioner` | Saved and confirmed |
| Connect calendar | `btn_connect_click` | `connect_calendar` | Google's sign-in opens; on return the state shows connected |
| Ask before disconnecting | `btn_disconnect_click` | none | `dlg_confirm` opens |
| Disconnect | `btn_do_click` | `disconnect_calendar` | Access is revoked and the state shows not connected |
| Keep the calendar | `btn_do_cancel_click` | none | The dialog closes and nothing changes |

A `Snackbar` shows `account.saved.message` after a save, a new password or a saved booking profile, `account.devices.replaced.message` after a replaced device, and `account.email.sent.message` after a change of email is asked.

Errors of this form:

- On `txt_new`: `password_too_short` `auth.setpw.short.error`, `password_breached` `auth.setpw.breached.error`, `password_has_context_word` `auth.setpw.context.error`. On `txt_old`: `wrong_password` `account.password.wrong.error`. On `txt_new_repeat`: two passwords that differ, `auth.setpw.mismatch.error`.
- On the field it belongs to: `invalid_value` `common.field.invalid.error`. On `txt_new_email`: `email_taken` `account.email.taken.error`.
- In `text_photo_error`: `invalid_photo` `account.booking.photo.error`. On `txt_specialisations` and `txt_meeting_link`: `invalid` `account.booking.invalid.error`.
- In a `Snackbar`: `same_device` `auth.setpw.same_device.error`, `not_fido2` `auth.signin.owner_factor.no_passkey.error`, `oauth_failed` `account.calendar.failed.error`.

### 5. Empty State

No empty state: the form always shows the user's own account.

### 6. Access

| Role | Scope |
|---|---|
| Owner | own |
| Manager | own |
| Admin | own |
| Staff | own |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `account.title` | My account |
| `account.profile.title` | Your details |
| `account.name.tooltip` | Your name as your team sees it. |
| `account.name.label` | Full name |
| `account.phone.tooltip` | Your phone number, with country code. |
| `account.phone.label` | Phone |
| `account.language.tooltip` | The language of your screens and emails. |
| `account.language.label` | Language |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `account.password.title` | Password |
| `account.password.old.tooltip` | The password you use now. |
| `account.password.old.label` | Current password |
| `account.password.new.tooltip` | At least 8 characters. |
| `account.password.new.label` | New password |
| `account.password.button.tooltip` | Save the new password. |
| `account.password.button` | Change password |
| `account.devices.title` | Sign-in devices |
| `account.devices.body` | You sign in with two devices. If you lose one, sign in with the other and replace the lost one here. |
| `account.devices.replace.button.tooltip` | Keep the device you signed in with and register a new second one. |
| `account.devices.replace.button` | Replace my other device |
| `account.email.title` | Sign-in email |
| `account.email.new.tooltip` | A confirmation link goes to this address. |
| `account.email.new.label` | New email |
| `account.email.button.tooltip` | Send the confirmation link. |
| `account.email.button` | Change email |
| `account.booking.title` | My booking profile |
| `account.booking.photo.tooltip` | Optional. Your photo is shown publicly on the booking page. |
| `account.booking.photo.label` | Photo (optional) |
| `account.booking.specialisations.tooltip` | Shown publicly on the booking page. |
| `account.booking.specialisations.label` | What you specialise in (optional) |
| `account.booking.link.tooltip` | Used for video bookings when no Google Calendar is connected. |
| `account.booking.link.label` | Video meeting link (optional) |
| `account.booking.save.button.tooltip` | Save your booking profile. |
| `account.booking.save.button` | Save booking profile |
| `account.calendar.title` | My calendar |
| `account.calendar.connected` | Google Calendar connected |
| `account.calendar.disconnected` | Google Calendar not connected |
| `account.calendar.connect.button.tooltip` | Show your busy times and add your bookings. |
| `account.calendar.connect.button` | Connect Google Calendar |
| `account.calendar.disconnect.button.tooltip` | Stop using your Google Calendar. |
| `account.calendar.disconnect.button` | Disconnect |
| `language.name.en` | English |
| `language.name.fr` | Français |
| `language.name.de` | Deutsch |
| `language.name.es` | Español |
| `language.name.it` | Italiano |
| `account.saved.message` | Saved. |
| `account.email.sent.message` | Check the new address for the confirmation link. |
| `account.email.taken.error` | Another account uses this address. Ask for the change again in My account with a different address. |
| `account.password.wrong.error` | The current password is not right. Type it again. |
| `account.password.repeat.label` | Repeat new password |
| `account.password.repeat.tooltip` | Type the new password again. |
| `auth.setpw.short.error` | Use at least 8 characters. |
| `auth.setpw.breached.error` | This password appears in known leaks. Choose another. |
| `auth.setpw.context.error` | Do not use the business name, the app name or your email in the password. |
| `auth.setpw.mismatch.error` | The two passwords differ. Type them again. |
| `auth.setpw.same_device.error` | This device is already registered. Use another one. |
| `auth.signin.owner_factor.no_passkey.error` | This is not a passkey or a security key. Use another device. |
| `account.devices.replaced.message` | New device registered. The other one no longer signs in. |
| `account.email.pending.message` | Not yet confirmed: {email} |
| `account.booking.photo.support` | Shown publicly on the booking page. JPEG or PNG, up to 5 MB. |
| `account.booking.photo.error` | Choose a JPEG or PNG picture of up to 5 MB. |
| `account.booking.specialisations.support` | Shown publicly on the booking page. |
| `account.booking.invalid.error` | The booking profile was not saved. Check the text and the link, then try again. |
| `account.calendar.disconnect.title` | Disconnect calendar |
| `common.field.invalid.error` | This value was not accepted. Check it and try again. |
| `common.cancel.button` | Cancel |
| `common.cancel.button.tooltip` | Close without saving. |
| `account.calendar.failed.error` | Google did not connect. Try again. |
| `account.calendar.disconnect.body` | Disconnect your Google Calendar? |
| `help.process.account` | Change your details and password |
| `help.process.calendar_connect` | Connect your Google Calendar |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.account` | `account_details` |
| `help.process.calendar_connect` | `calendar_connect` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The personal settings |
| UF-21 | Connecting Google Calendar |

## AuditForm

Every kind of action, record, field and coded value shows as its phrase, never as its code. A feature that audits a further kind, field or value adds its `audit.action`, `audit.object`, `audit.field` or `audit.value` key to the text table of its own screens.

In the details, a palette shows its `palette.name` text, a language its name, a time the user's format in the business's time zone, and other text and numbers as stored.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.AuditForm` |
| Purpose | Read the audit trail still held in the instance, with filters |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/settings/audit` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `btn_back` | `Button` (outlined) | Outlined: the way back to the team list | — | — | `common.back.button.tooltip` |
| `flow_filters` | `FlowPanel` (standard) | A row of filters; the theme has no container component | — | — | — |
| `dp_from` | `DatePicker` | “From” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `audit.filter.from.tooltip` |
| `dp_to` | `DatePicker` | “To” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `audit.filter.to.tooltip` |
| `dd_user` | `DropdownMenu` (outlined) | “Person”: one of the team, picked in one field without taking screen space | — | — | `audit.filter.user.tooltip` |
| `dd_action` | `DropdownMenu` (outlined) | “Action”: one of the recorded kinds, picked in one field without taking screen space | — | — | `audit.filter.action.tooltip` |
| `dd_object` | `DropdownMenu` (outlined) | “Record type”: one of the recorded types, picked in one field without taking screen space | — | — | `audit.filter.object.tooltip` |
| `btn_clear` | `Button` (outlined) | Outlined: “Clear filters” ranks below the main action (also the empty state's action) | — | — | `common.clear_filters.button.tooltip` |
| `dg_audit` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `lnk_details` | `Link` | Opens the details of its own row; quieter than a button on every row | — | — | `audit.row.details.link.tooltip` |
| `btn_more` | `Button` (outlined) | Outlined: asks for the next 50 entries; hidden when there are no more | — | — | `common.show_more.button.tooltip` |
| `dlg_entry` | `Dialog`, modal detail 640px, headline `audit.details.title` | Shows one entry and keeps the list in view | — | — | — |
| `rp_changes` | `RepeatingPanel` (standard) | One line for each changed field | — | — | — |
| `text_change` | `Text` | The field with its value before and after | body-medium | — | — |
| `btn_entry_close` | `Button` (text) | Closes the details | — | — | `audit.details.close.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| rows | `activity_log` | `created_at`, `actor`, `user_id`, `action_type`, `object_type`, `object_id` and the record's name, read when it is shown |
| `rp_changes` | `activity_log` | `changes` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `list_audit`, `list_users` | The newest 50 entries |
| Change a filter | `dp_from_change`, `dp_to_change`, `dd_user_change`, `dd_action_change`, `dd_object_change` | `list_audit` | Filtered entries |
| Clear filters | `btn_clear_click` | `list_audit` | The newest 50 of all entries |
| Show more | `btn_more_click` | `list_audit` with the time of the last row shown | The next 50 entries follow |
| Details | `lnk_details_click` | none | `dlg_entry` opens |
| Close the details | `btn_entry_close_click` | none | The dialog closes |
| Back | `btn_back_click` | none | Settings opens on the `users` tab |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:history` |
| Heading | `audit.empty.heading` |
| Body text | `audit.empty.body` |
| Primary action | `btn_clear` |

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
| `audit.title` | Audit trail |
| `audit.filter.from.tooltip` | Show entries from this day. |
| `audit.filter.from.label` | From |
| `audit.filter.to.tooltip` | Show entries up to this day. |
| `audit.filter.to.label` | To |
| `audit.filter.user.tooltip` | Show one person's actions. |
| `audit.filter.user.label` | Person |
| `audit.filter.action.tooltip` | Show one kind of action. |
| `audit.filter.action.label` | Action |
| `audit.filter.object.tooltip` | Show one kind of record. |
| `audit.filter.object.label` | Record type |
| `common.clear_filters.button.tooltip` | Show all entries again. |
| `common.clear_filters.button` | Clear filters |
| `audit.grid.at.column` | Time |
| `audit.grid.user.column` | Who |
| `audit.grid.action.column` | Action |
| `audit.grid.object.column` | Record |
| `audit.empty.heading` | Nothing to show |
| `audit.empty.body` | No entry matches these filters. Older entries are in Settings, Data. |
| `audit.action.login` | Sign-in |
| `audit.action.logout` | Sign-out |
| `audit.action.login_failed` | Failed sign-in |
| `audit.action.login_locked` | Sign-in locked |
| `audit.action.mfa_reset` | Second factor replaced |
| `audit.action.let_back_in` | Let back in |
| `audit.action.user_invited` | Invitation |
| `audit.action.role_changed` | Role changed |
| `audit.action.user_deactivated` | Deactivated |
| `audit.action.user_reactivated` | Reactivated |
| `audit.action.sessions_ended` | Sessions ended |
| `audit.action.owner_appointed` | Owner appointed |
| `audit.action.vault_opened` | Vault opened |
| `audit.action.payment_recorded` | Payment recorded |
| `audit.action.refund_issued` | Refund issued |
| `audit.action.price_changed` | Price changed |
| `audit.action.data_exported` | Data exported |
| `audit.action.gateway_changed` | Payment gateway changed |
| `audit.action.setting_changed` | Setting changed |
| `audit.object.user` | Person |
| `audit.object.contact` | Contact |
| `audit.object.booking` | Booking |
| `audit.object.invoice` | Invoice |
| `audit.object.setting` | Setting |
| `audit.object.channel` | Channel |
| `audit.user.system` | System |
| `audit.user.ai` | AI |
| `audit.row.details.link` | Details |
| `audit.row.details.link.tooltip` | See what changed. |
| `audit.details.title` | What changed |
| `audit.details.change.message` | {field}: {before} → {after} |
| `audit.details.close.button.tooltip` | Close these details. |
| `common.close.button` | Close |
| `common.show_more.button` | Show more |
| `common.show_more.button.tooltip` | Show older entries. |
| `common.back.button` | Back |
| `common.back.button.tooltip` | Go back. |
| `audit.field.role` | Role |
| `audit.field.account_status` | Status |
| `audit.field.email` | Sign-in email |
| `audit.field.is_practitioner` | Takes bookings |
| `audit.field.palette` | Colours |
| `audit.field.app_language` | Business language |
| `audit.value.role.owner` | Owner |
| `audit.value.role.manager` | Manager |
| `audit.value.role.admin` | Admin |
| `audit.value.role.staff` | Staff |
| `audit.value.role.customer` | Customer |
| `audit.value.account_status.invited` | Invited |
| `audit.value.account_status.active` | Active |
| `audit.value.account_status.deactivated` | Deactivated |
| `audit.value.yes` | Yes |
| `audit.value.no` | No |
| `audit.value.empty` | (empty) |
| `audit.value.hidden` | Hidden |
| `help.process.audit` | Read the audit trail |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.audit` | `team_audit_trail` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-03 | The Owner reads what was done |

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
| `txt_title` | `<h1>` | The one heading of the page | headline-large | — | — |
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
