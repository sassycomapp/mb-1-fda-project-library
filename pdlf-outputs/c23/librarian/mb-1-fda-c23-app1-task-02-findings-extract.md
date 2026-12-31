---
title: "mb-1-fda-c23-app1-task-02-findings-extract"
doc-id: "mb-02169ad7"
updated: "2027-01-01"
type: record
aliases: ["mb-02169ad7"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 02: the findings of the written f-001 review that stand on auth.LoginForm, alone or with another form

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review-f-001-as-written.md` > Findings

Lines 157 to 158. Head of the table

~~~~
| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review-f-001-as-written.md` > Findings

Lines 161 to 161. f-001-3

~~~~
| f-001-3 | LoginForm, Actions; SetPasswordForm, Purpose | `btn_forgot` | It sends Anvil's own reset email. Nothing leads that link to `auth.SetPasswordForm`, so the application's password rules, language and sign-in time are passed by | f-001 specification 1.1 and section 2 (`set_password`); scope rule 9; spec-translation section 7 | `btn_forgot_click` calls a new server function `request_password_reset(email)` (anyone, rate limited), which returns the message `auth.signin.email_sent.message` for every address it accepts (refused as too many tries: f-001-53) and sends the application's own single-use set-password link to an active or invited account only; a deactivated account gets no link. `set_password` also answers `second_factor_needed`. The server tells the two uses apart by the session, never by what the browser says. For a password set through the set-password link on an account that already has a second factor, it saves the password, keeps no sign-in time, signs the session out and answers false: SetPasswordForm then enrols nothing and opens `auth.LoginForm` with reason `reset`, whose page load shows `auth.setpw.reset_done.message` "Your password is changed. Sign in with it and your second factor." (f-001-7). Through the link on an account with no second factor it answers true and SetPasswordForm goes on to enrolment, so someone who set a password but enrolled none can finish. A signed-in change (AccountForm `btn_password`, with `old_password`) keeps the session and its sign-in time, and shows `account.saved.message` (f-001-41). Corrected with it: f-001 specification sections 1.4 item 1 (which session holds a sign-in time) and 2 (`set_password`, and the new `request_password_reset`), and the access matrix entries of both | High | Yes: the application's own reset link, also to invited accounts |
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review-f-001-as-written.md` > Findings

Lines 164 to 170. f-001-6 to 12

~~~~
| f-001-6 | SetPasswordForm, Text; LoginForm, Elements | `txt_code`, `btn_confirm_code` | The set-up step has no message for a wrong code; at sign-in the code error is not on the field | spec-ui-standards section 8 item 6 | `txt_code`'s error state with the message in its supporting text on both forms: `auth.signin.code.error` at sign-in, `auth.setpw.code.error` "That code was not accepted. Enter the code your app shows now." at set-up | High | Yes: a message |
| f-001-7 | LoginForm, Actions | Page load | None stated: nothing applies the start-up routing, shows the idle or fresh-sign-in message, or returns the user to the same place; a refused idle call would show only the general error | architecture reference section 10; f-001 specification 1.5 items 2 and 3; spec-ui-standards section 14.1 item 4 | Action "Page load", handler `form_show`. Opened with reason `fresh`: f-001-46. Opened with reason `reset` (by SetPasswordForm after a password set on an account with a second factor, f-001-3): the sign-in fields show with `auth.setpw.reset_done.message` in `text_message`, and no `get_my_account` call. Opened with reason `idle`: `auth.signin.idle.message` shows, and after sign-in the form it came from opens. Otherwise it calls `get_my_account`: refused with `not_allowed` (no valid session), the sign-in fields show; `owner_factor_needed` true, the form stays and shows the state of f-001-9; `setup_complete` false and role `owner`, `onboarding.WizardForm` opens; `setup_complete` false and another role, the state of f-001-8 shows; else `queue.ActionQueueForm` opens. A successful sign-in applies the same conditions to the answer of `sign_in`, the `owner_factor_needed` one first also where there is a form to return to; only with no form to return to do the others route. A shared client function opens this form with reason `idle` and the current form when a server call raises `not_allowed` and `anvil.users.get_user()` then returns no user. `get_my_account` also returns `setup_complete`; its f-001 specification section 2 entry and access matrix entry are corrected with it | High | Yes: routing and a return to the same place |
| f-001-8 | LoginForm, Actions | The landing page | Manager, Admin and Staff who sign in before setup is complete have no "setup in progress" page | architecture reference section 10 | When `sign_in` returns that setup is not finished, a state with `auth.signin.setup.message` "Setup is still in progress. Try again when the Owner has finished it." and `btn_signout` (outlined, `nav.account.menu.signout`, its tooltip). `sign_in` also returns `setup_complete`; its f-001 specification section 2 entry and access matrix entry are corrected with it | High | Yes: what these roles see |
| f-001-9 | LoginForm, Elements and Actions | The Owner's second factor | An Owner who holds a factor that is not a passkey or security key is refused every Owner action, and no screen shows how to remove it | f-001 scope rule 11; specification 1.4 item 5 | `sign_in` and `get_my_account` also answer `owner_factor_needed` (true for an Owner with any factor that is not FIDO2). While it is true, LoginForm stays after sign-in (f-001-7) and shows this state with `btn_add_passkey` (outlined, `auth.setpw.passkey.button`, tooltip `auth.setpw.passkey.button.tooltip`). With setup complete the text is `auth.signin.owner_factor.message` "Owners use a passkey or security key. Add one now in place of your authenticator app." and there is `btn_continue` (text, `auth.signin.owner_factor.later.button` "Continue for now", tooltip "Go on without the Owner actions."); `btn_continue_click` calls no server function and opens `queue.ActionQueueForm`, the Owner-only functions staying refused. With setup incomplete the wizard's functions are Owner-only and so refused to this Owner: the text is `auth.signin.owner_factor.setup.message` "Owners use a passkey or security key. Add one to set up the business.", there is no `btn_continue`, and `btn_signout` (outlined, `nav.account.menu.signout`, its tooltip) is the way out. `btn_add_passkey_click` enrols the passkey (Anvil Users MFA), then calls a new server function `remove_other_factors`, then routes by f-001-7. `remove_other_factors` acts only for a signed-in Owner on the Owner's own account, and removes nothing unless the server finds a FIDO2 factor on that account (otherwise `no_fido2_factor`, shown in `text_message` as `auth.signin.owner_factor.no_passkey.error` "No passkey or security key was found. Add one first."). It is the repair that specification 1.4 item 5 asks for, so it is not one of the Owner-only functions rule 11 refuses, and its specification entry says so. Corrected with it: f-001 specification sections 1.4 item 5 and 2 (`sign_in`, `get_my_account`, the new `remove_other_factors`), and the access matrix entries of the three | High | Yes: a way to repair |
| f-001-10 | LoginForm and SetPasswordForm, Text | `btn_passkey`, `btn_use_passkey` | No message when the device cannot use a passkey, or the user cancels. An Owner then is not told why or what to do | Interaction states (plan-design-review pass 2) | `text_message` shows `auth.passkey.unsupported.error` "This device cannot use a passkey. Use a security key, or another device." or `auth.passkey.cancelled.error` "The passkey was not used. Try again." | Medium | Yes: a message |
| f-001-11 | LoginForm, Actions | `btn_forgot` with an empty email field | Nothing is said | spec-ui-standards section 8 item 6 | `txt_email`'s error state with `auth.signin.email.required.error` "Enter your email address first." | High | Yes: a message |
| f-001-12 | LoginForm, Elements | `card_signin` | No business name or logo: the user cannot see whose sign-in it is | Journey and trust (plan-design-review passes 1 and 3); `DESIGN.md`, "Logo and imagery" | Above the title, `img_logo` (`Image`, `business_profile.logo`, `height` 40) and `text_business_name` (`business_profile.business_name`), filled by `get_public_header` at page load | Medium | No |
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review-f-001-as-written.md` > Findings

Lines 172 to 176. f-001-14 to 18

~~~~
| f-001-14 | Every form with a result or error `Text` | `text_message` and the like | A message that appears is not announced to a screen reader. Seen in the theme's source | spec-ui-standards section 13 item 1 (WCAG 2.2, 4.1.3) | Change `m3-custom-theme`: `Text` takes a `live` property that makes it a status message. The screens then set it True on `text_message` (LoginForm, SetPasswordForm), `text_body` (ErrorLayout), the video player's failure `Text` (f-006-19), `text_photo_error` (f-001-40) and `text_calendar_state` | High | No |
| f-001-15 | LoginForm, Elements | `load_wait` | The indicator's name for screen readers is the theme's English "Loading" | spec-translation sections 2 and 5 | `label` `common.loading.label` "Please wait" | High | No |
| f-001-16 | SetPasswordForm and LoginForm, Elements | The two steps | Nothing says there is a second step. A fault of the rule, reported for decision: UI Standards 8 item 7 puts a guided multi-step task in the layout's side sheet and calls the server once, at the last step, while 7 item 8 gives sign-in a centred card, and a sign-in in two steps calls the server at each step | spec-ui-standards section 8 item 7; section 7 item 8 | Depends on that decision: if sign-in steps stay on their card, add `text_step` with `auth.step.label` "Step {number} of 2" | High | Yes: the step is shown |
| f-001-17 | LoginForm and SetPasswordForm, Actions | The inputs | The Enter key does not submit a step | Journey (plan-design-review pass 3) | `pressed_enter` of the last input runs the step's button | Low | Yes: Enter submits |
| f-001-18 | LoginForm and SetPasswordForm, Form and Elements | `card_signin`, `card_setpw` | 400 px is stated, but no element carries the width role | spec-ui-standards section 7 item 8 | An outer `ColumnPanel` with role `width-sign-in` | High | No |
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review-f-001-as-written.md` > Findings

Lines 194 to 194. f-001-36

~~~~
| f-001-36 | LoginForm and AuditForm, Elements | The second step; the audit page | No control leads back | f-006 scope rule 12 | `btn_back` (outlined), `common.back.button` "Back", tooltip "Go back.". On LoginForm: on every second step, a fresh sign-in's included, it returns to the first step; on the first step of a fresh sign-in it returns to the form the user came from and runs nothing (f-001-46); no other state shows it. On the audit page it opens the Settings users tab | Medium | Yes: a way back |
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review-f-001-as-written.md` > Findings

Lines 196 to 197. f-001-38, 39

~~~~
| f-001-38 | LoginForm, Text | `auth.signin.failed.error` | Nothing says that a deactivated or invited account gets this same message | sec-authentication-session, Implementation Guidance | State under Text that `auth.signin.failed.error` is also shown for a deactivated or invited account | Low | No |
| f-001-39 | LoginForm and SetPasswordForm, Elements | `txt_code` on both forms and the second step | The code field does not ask for the number keyboard, and both kinds of second factor are offered to every user | Journey (plan-design-review pass 3) | `txt_code` `type` `tel` on LoginForm and on SetPasswordForm; `sign_in`'s `mfa_required` answer names the kinds enrolled, and the second step of LoginForm shows only those. The f-001 specification section 2 entry and the access matrix entry of `sign_in` are corrected with it | Low | Yes: what the second step shows |
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review-f-001-as-written.md` > Findings

Lines 203 to 204. f-001-45, 46

~~~~
| f-001-45 | LoginForm, Elements and Actions | `btn_reset_factor` | The action sends an email and shows nothing, and the step the button shows on is not stated | Interaction states (plan-design-review pass 2) | `btn_reset_factor_click` then shows `auth.signin.email_sent.message` in `text_message`; state under Elements that the button shows on the second step only | Medium | Yes: a message |
| f-001-46 | UsersForm, AccountForm and LoginForm, Actions | `btn_change_role` (f-001-1), `btn_send_invite` (role Owner), `btn_email` | A change of role, inviting an Owner and changing the sign-in email need a sign-in within 5 minutes, and no screen gives that step, so these flows cannot be completed. A signed-in user who reaches the sign-in route is sent on to the home screen | f-001 scope rule 15; specification 1.5 step 3; UF-03, UF-04 | When `change_role`, `invite_user` or `request_email_change` answers `fresh_second_factor_needed`, the form closes its open dialog and opens `auth.LoginForm` with reason `fresh`, the form to return to and the waiting action with its values, held in the browser only. So opened, LoginForm does no routing, shows `auth.signin.fresh.message`, asks for password and second factor (`sign_in`), then opens the form it came from, whose `form_show` runs the waiting action once and shows its result. `btn_back` behaves as f-001-36 states: from the second step to the first, and from the first step to the form the user came from without running the action | High | Yes: the actions can be completed |
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review-f-001-as-written.md` > Findings

Lines 211 to 211. f-001-53

~~~~
| f-001-53 | LoginForm, Actions and Text | `btn_signin`, `btn_verify`, `btn_passkey`, `btn_forgot` | `sign_in` can answer `rate_limited`, and a reset request can be refused as too many tries; neither has a message | f-001 specification section 6 item 6 and section 2 (`sign_in`) | Each shows in `text_message` with icon `mi:error`. For `sign_in`, `rate_limited` shows `auth.signin.failed.error` "Email or password not accepted. Check both, or wait 15 minutes after several tries.", the same as a wrong password (specification 1.4 item 2). `request_password_reset` (f-001-3) answers `rate_limited`, counted for each address typed whether or not it has an account, shown as `auth.signin.reset.rate_limited.error` "Too many requests. Wait 15 minutes, then try again.", so neither text shows whether an address has an account | Medium | Yes: a message |
~~~~
