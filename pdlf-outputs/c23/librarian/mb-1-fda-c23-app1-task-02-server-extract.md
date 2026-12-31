---
title: "mb-1-fda-c23-app1-task-02-server-extract"
doc-id: "mb-287976aa"
updated: "2027-01-01"
type: record
aliases: ["mb-287976aa"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 02: the server behaviour, access entries, acceptance tests and Anvil functions behind LoginForm

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-001\specification.md` > 1. Behaviour

Lines 15 to 40. Users settings and account states

~~~~
### 1.1 Anvil Users service settings

Held in `anvil.yaml`, in the Users service entry (`/runtime/services/anvil/users.yml`), and written by Claude with the `anvil-yaml` skill; David does only the Resolve step in Anvil. Only the Users service email templates are set in the Anvil editor ([[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md), section 7).

| Setting | Value | Rule |
|---|---|---|
| `use_email` | `true`: email and password | 10 |
| `allow_signup` | `false` | 6 |
| `confirm_email` | `true` | 8 |
| `allow_remember_me` | `false` | 14 |
| `require_mfa` | `true`; authenticator apps and security keys (FIDO2); two-factor reset by email allowed | 10, 12 |
| `mfa_timeout_days` | `0`: the second factor is never remembered | 14 |
| `require_secure_passwords` | `true` | 9 |
| `use_token`, `use_google`, `use_facebook`, `use_microsoft`, `use_saml` | `false` | Limits |
| `user_table` | `users` | — |

The sign-in, set-password and second-factor screens are the application's own, so they show the user's language (f-006); Anvil's built-in sign-in forms are not used.

### 1.2 Account states

`invited` → `active` ↔ `deactivated`.

1. **invited:** the row exists with `enabled` false; the set-password link has been sent.
2. **active:** the user has set a password, confirmed the email and enrolled a second factor; `enabled` true.
3. **deactivated:** `enabled` false and `sessions_valid_after` set to now. Reactivation sets `active` and `enabled` true; the user signs in again.

~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-001\specification.md` > 1. Behaviour

Lines 49 to 61. Signing in and every server call

~~~~

1. The user enters email and password, then the second factor. The form calls `sign_in`, which makes the check of step 2, calls `anvil.users.login_with_email` on the server and keeps the sign-in time of 1.5 step 2; a session that did not come through `sign_in` or `set_password` holds no sign-in time and is refused by every server function, so calling the Users service directly from a browser gains nothing.
2. Before the attempt, the server checks `rate_limits` (f-009) for `signin:{email}`. A locked address is refused with the same message as a wrong password, so the message never reveals whether the address exists.
3. A failed attempt adds one to the counter and writes `login_failed`. The fifth failure within 15 minutes sets `reset_time` 15 minutes ahead, writes `login_locked` and emails the user (rule 13).
4. A success clears the counter and writes `login`. A team member lands on the product's home screen (the Dashboard, or the action queue of f-049 where the product makes it the home screen); a Customer lands in the customer portal (f-025).
5. For an Owner, the server checks that only FIDO2 factors are enrolled; otherwise every Owner-only function is refused to that Owner, who is shown how to remove the other factor (rule 11).

### 1.5 Every server call

1. The decorator reads `anvil.users.get_user()`. No user, or a role not allowed, or a missing permission flag: the call raises `not_allowed` and writes nothing (rule 5).
2. The session is refused, and the user signed out, when this session's sign-in time, kept in `anvil.server.session` at sign-in, is earlier than `sessions_valid_after` (rules 17 and 18), or when the last activity time the decorator keeps in `anvil.server.session` is more than 30 minutes old (rule 14); otherwise the decorator sets that time to now. This works the same on Anvil's hosted service and the App Server. After signing in again the user returns to the same form.
3. A function marked as needing a fresh second factor is refused unless this session's sign-in time is within the last 5 minutes; the screen asks the user to sign in again with password and second factor, then repeats the action (rule 15).

~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-001\specification.md` > 2. Server functions

Lines 91 to 92. Head of the server function table

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-001\specification.md` > 2. Server functions

Lines 99 to 100. set_password (the reset link), get_my_account

~~~~
| `set_password` | The user signed in through the set-password link, or any signed-in user changing a password | `new_password`; `old_password` when changing | — | `password_too_short`, `password_breached`, `password_has_context_word`, `wrong_password` |
| `get_my_account` | Any signed-in user | — | Own name, phone, language, tooltips, preferences | — |
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-001\specification.md` > 2. Server functions

Lines 105 to 105. sign_in

~~~~
| `sign_in` | Anyone | Email, password, second factor | The landing page, or the reason refused | `signin_failed`, `mfa_required`, `rate_limited` |
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-001\specification.md` > 6. Text and languages

Lines 146 to 157. Messages in five languages, a screen message for every error code

~~~~
## 6. Text and languages

Every message below exists in English, French, German, Spanish and Italian, and is sent in the recipient's `language`, or in the application's language (f-006) where the user has none yet:

1. Welcome email to the first Owner, with the set-password link.
2. Invitation email to a team member, with the set-password link.
3. Set-password email to a new Customer.
4. Sign-in locked notice.
5. Owner appointment notice, to every Owner.
6. The screen messages for every error code of section 2.

Anvil's own emails (email confirmation, second-factor reset) use one template each, holding all five languages, English first ([[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md), section 7).
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 42 to 53. set_password, get_my_account

~~~~
  set_password:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: new_password; old_password when changing
    returns: "\u2014"
  get_my_account:
    module: server_code/server_auth/users.py
    scope: {Owner: own, Manager: own, Admin: own, Staff: own, Customer: none, SignedOut: none}
    step_up: false
    returns: [full_name, phone, language, tooltips_on, preferences, role, is_practitioner, photo, specialisations, meeting_link]
    changes: "\u2014"
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 246 to 251. get_offered_languages

~~~~
  get_offered_languages:
    module: server_code/server_shared/language.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    returns: [code, name]
    changes: "\u2014"
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1338 to 1343. sign_in

~~~~
  sign_in:
    module: server_code/server_auth/users.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: "\u2014"
    returns: "The landing page, or the reason refused"
~~~~

### 10. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1350 to 1355. get_public_header

~~~~
  get_public_header:
    module: server_code/server_settings/settings.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: all, Customer: all, SignedOut: all}
    step_up: false
    changes: "\u2014"
    returns: [business_name, logo, business_logo, contact_email, phone, address]
~~~~

### 11. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 2. Server functions

Lines 85 to 85. get_public_header, cited by f-001-12

~~~~
| `get_public_header` | Anyone | — | `business_name`, `logo`, `business_logo`, `contact_email`, `phone`, `address` | — |
~~~~

### 12. `C:\dev\project-library-global\anvil-docs\users\logging-in-using-code.md` > Password reset

Lines 34 to 40. Anvil password reset email

~~~~
### Password reset

To reset a user’s password, call `anvil.users.send_password_reset_email()`. If the specified email address is in the Users table, Anvil will send them an email with a link where they can set a new password for their account.

```python
anvil.users.send_password_reset_email("abc@example.com")
```
~~~~

### 13. `C:\dev\project-library-global\anvil-docs\users\logging-in-using-code.md` > Get FIDO login

Lines 152 to 157. Passkey availability and passkey sign-in

~~~~
```python
# Checking FIDO is available in the apps environment
anvil.users.mfa.webauthn.is_webauthn_available()
```

Once you have checked the environment, you can authorise the user with FIDO login. Collect the user’s email and password and pass them to `anvil.users.mfa.get_fido_mfa_login()`. If successful, `get_fido_mfa_login()` returns an MFA Login object you can pass to `login_with_email()`.
~~~~

### 14. `C:\dev\project-library-global\anvil-docs\users\two-factor-authentication.md` > Allow two-factor reset by email

Lines 40 to 44. Anvil second-factor reset by email

~~~~
### Allow two-factor reset by email

Firstly, you can allow users to manage their second factor of authentication. To enable this simply tick the ‘Allow two-factor reset by email’ option in the Users Service. A reset link will then be visible in the Two-Factor Authentication window when users log in.

When resetting their second factor authentication, users will receive an email with a link to a reset form, the link expires in ten minutes. The reset form requires the user to provide their password and authenticate by using either their hardware token or authenticator app. You can [configure this email from the Users service](configuring-emails).
~~~~

## Conflicts

- `C:\dev\project-library-global\anvil-docs\users\two-factor-authentication.md` > Allow two-factor reset by email and `C:\dev\project-library-global\shared-features\shared-f-001\scope.md` > Rules: The manual says the reset form requires the password and authentication with the hardware token or authenticator app; rule 12 says a user who lost a second factor resets it with the emailed link and the password. The manual does not say whether it means the old factor or the new one
- `C:\dev\project-library-global\shared-features\shared-f-001\specification.md` > 2. Server functions and `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`: get_my_account: the specification allows any signed-in user and returns name, phone, language, tooltips, preferences; the access matrix gives Customer none and returns also role and the booking fields
