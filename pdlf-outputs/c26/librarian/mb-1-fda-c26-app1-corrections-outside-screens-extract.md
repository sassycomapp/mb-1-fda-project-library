---
title: "mb-1-fda-c26-app1-corrections-outside-screens-extract"
doc-id: "mb-1aff5396"
updated: "2027-01-02"
type: record
aliases: ["mb-1aff5396"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: the specification entries and the component register that the design review corrections outside the screen requirements changed

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 2. Server functions

Lines 89 to 90. f-003 function table, column heads

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 2. Server functions

Lines 99 to 99. f-010-5: get_wizard

~~~~
| `get_wizard` | Owner | — | Steps of the product with states, the current step, `onboarding_status` | `not_allowed` |
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 2. Server functions

Lines 77 to 78. f-004 function table, column heads

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 2. Server functions

Lines 85 to 85. f-010-17: get_public_header

~~~~
| `get_public_header` | Anyone | — | `business_name`, `logo`, `business_logo`, `contact_email`, `phone`, `address`, `app_language` | — |
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-006\specification.md` > 1.1 Which language is used

Lines 15 to 28. f-010-17 and f-001-44: the language cases the corrections name

~~~~
### 1.1 Which language is used

| Text | Language |
|---|---|
| Screens of a signed-in user | `users.language` |
| Sign-in, set-password and second-factor screens before sign-in | The browser's language when offered, otherwise the business language |
| Emails to a user | `users.language`, or the business language where the user has none yet (f-001) |
| Public website, documents, sample data, emails to people without an account | `business_profile.app_language` |
| Help videos | The language of the screen that opens them |
| WhatsUp's spoken answers (f-023) | `users.language`, in the default Polly voice of that language, or the client's chosen voice where it is the business language |
| Webchat voice answers to a visitor (f-045) | The language of the reply (`messages.language`, f-048): the client's chosen voice when it is the business language, otherwise that language's default voice |
| Stripe Checkout | The language of the screen that opens it, as its `locale` (spec-translation section 8) |

A language that is no longer offered falls back to the business language, then to English.
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-006\specification.md` > 1.4 Help video menu and pop-up

Lines 45 to 50. f-006-15: captions

~~~~
### 1.4 Help video menu and pop-up

1. The help catalogue (`shared/help/catalogue.py` in App 2) lists, for each page, its processes: the process's phrase key and its video key.
2. The menu lists the current page's processes; its switch lists every page's.
3. The pop-up plays `https://media.mybizz.live/help/{language}/{video_key}.mp4` in f-006's own player, a plain HTML5 `video` element with a `track` from `https://media.mybizz.live/help/subtitles/{language}/{video_key}.vtt`, where `{language}` is always the user's language. Every help video has a caption track in its own language, which the user can turn on. Where the video of the user's language does not exist, the `en` file plays and the track shows from the start.
4. The bucket is Mybizz's own Cloudflare R2 bucket, public for reading only; no cookie-setting Cloudflare feature is enabled on `media.mybizz.live`.
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-026\specification.md` > 2. Server functions

Lines 70 to 71. f-026 function table, column heads

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-026\specification.md` > 2. Server functions

Lines 79 to 79. f-010-31: get_published_policies

~~~~
| `get_published_policies` | Anyone | — | `kind`, `title` and `slug` of each published policy | — |
~~~~

### 9. `C:\dev\project-library-global\shared-features\shared-f-031\specification.md` > 2. Server functions

Lines 114 to 115. f-031 function table, column heads

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
~~~~

### 10. `C:\dev\project-library-global\shared-features\shared-f-031\specification.md` > 2. Server functions

Lines 128 to 128. f-001-40 and f-001-47: save_practitioner

~~~~
| `save_practitioner` | Owner, Manager for `is_practitioner`; each team member for their own photo, specialisations and `meeting_link` | `user_id`, fields | — | `not_allowed`, `invalid`, `invalid_photo` |
~~~~

### 11. `C:\dev\project-library-global\shared-features\shared-f-016\specification.md` > 2. Server functions

Lines 60 to 61. f-016 function table, column heads

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
~~~~

### 12. `C:\dev\project-library-global\shared-features\shared-f-016\specification.md` > 2. Server functions

Lines 72 to 72. list_leads

~~~~
| `list_leads` | Owner, Manager, Admin; Staff their own | Stage, assignee, `cursor` | 50 leads at a time, the newest first | `not_allowed` |
~~~~

### 13. `C:\dev\project-library-global\shared-features\shared-f-048\specification.md` > 2. Server functions

Lines 65 to 66. f-048 function table, column heads

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
~~~~

### 14. `C:\dev\project-library-global\shared-features\shared-f-048\specification.md` > 2. Server functions

Lines 67 to 67. list_inbox

~~~~
| `list_inbox` | Owner, Manager, Admin; Staff for the contacts of f-016 rule 7 and for enquiries assigned to them or to no one | Filters (channel, status, classification), `cursor` | 50 threads at a time, the newest first | — |
~~~~

### 15. `C:\dev\project-library-global\shared-features\shared-f-001\specification.md` > 1.4 Signing in

Lines 49 to 55. f-001-3 and f-001-9: corrected items 1 and 5

~~~~
### 1.4 Signing in

1. The user enters email and password, then the second factor. The form calls `sign_in`, which makes the check of step 2, calls `anvil.users.login_with_email` on the server and keeps the sign-in time of 1.5 step 2; a session that did not come through `sign_in` or `set_password` holds no sign-in time and is refused by every server function, so calling the Users service directly from a browser gains nothing.
2. Before the attempt, the server checks `rate_limits` (f-009) for `signin:{email}`. A locked address is refused with the same message as a wrong password, so the message never reveals whether the address exists.
3. A failed attempt adds one to the counter and writes `login_failed`. The fifth failure within 15 minutes sets `reset_time` 15 minutes ahead, writes `login_locked` and emails the user (rule 13).
4. A success clears the counter and writes `login`. A team member lands on the product's home screen (the Dashboard, or the action queue of f-049 where the product makes it the home screen); a Customer lands in the customer portal (f-025).
5. For an Owner, the server checks that at least two FIDO2 devices and no other kind of factor are enrolled; otherwise every Owner-only function is refused to that Owner, who is shown how to register the second device or remove the other factor (rule 11). Registering the second device is not itself an Owner-only function, but it needs a fresh second factor (1.5 step 3), so that an open session alone can never add a device; when the second device is registered, every other kind of factor is removed in the same transaction. `sign_in` and `get_my_account` answer `owner_factor_needed` while either is missing. The session keeps which device signed in, for 1.10 item 3.
~~~~

### 16. `C:\dev\project-library-global\shared-features\shared-f-001\specification.md` > 2. Server functions

Lines 106 to 141. f-001-3, 7, 8, 9, 30, 34, 37, 39: the corrected entries

~~~~
## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_users` | Owner, Manager | — | Team members: name, email, role, status, last sign-in | `not_allowed` |
| `invite_user` | Owner (any role; fresh second factor when `role` is `owner`); Manager for `admin`, `staff` | `email`, `full_name`, `role` | The new user's row id | `not_allowed`, `fresh_second_factor_needed`, `email_in_use`, `invalid_role`, `email_not_sent` |
| `resend_invitation` | Owner; Manager for Admin and Staff | `user_id` | — | `not_allowed`, `not_invited` |
| `change_role` | Owner (any role); Manager between `admin` and `staff` | `user_id`, `role` | — | `not_allowed`, `fresh_second_factor_needed`, `own_account`, `invalid_role`, `last_owner` |
| `set_account_status` | Owner; Manager for Admin and Staff | `user_id`, `status` | — | `not_allowed`, `own_account`, `last_owner` |
| `end_user_sessions` | Owner | `user_id` | — | `not_allowed` |
| `let_back_in` | Owner (any other team member); Manager for Admin and Staff; fresh second factor | `user_id` | — | `not_allowed`, `fresh_second_factor_needed`, `own_account`, `not_active`, `email_not_sent` |
| `replace_second_factor` | Anyone with the link | `token`, `password`, the new factor (an Owner: two) | — | `expired`, `used`, `wrong_password`, `rate_limited`, `two_devices_needed` |
| `add_second_device` | Owner, own account, with fewer than two FIDO2 devices; fresh second factor | The new device | `owner_factor_needed` | `not_allowed`, `fresh_second_factor_needed`, `not_fido2`, `same_device` |
| `replace_other_device` | Owner, own account, fresh second factor | The new device | — | `not_allowed`, `fresh_second_factor_needed`, `not_fido2`, `same_device` |
| `request_factor_reset` | Anyone; a link goes to active Customers only | `email` | The same answer for every address | `rate_limited` |
| `request_password_reset` | Anyone; a link goes to invited and active accounts only | `email` | The same answer for every address | `rate_limited` |
| `set_password` | The user signed in through the set-password link, or any signed-in user changing a password | `new_password`; `old_password` when changing | `second_factor_needed` | `password_too_short`, `password_breached`, `password_has_context_word`, `wrong_password` |
| `get_my_account` | Any signed-in user | — | Own name, phone, language, tooltips, preferences, `role`, `email`, `pending_email`, `owner_factor_needed`, `setup_complete` | — |
| `update_my_account` | Any signed-in user | `full_name`, `phone`, `language`, `tooltips_on` | — | `invalid_value` |
| `request_email_change` | Any signed-in user, own account, fresh second factor | `new_email` | — | `fresh_second_factor_needed`, `email_taken`, `invalid_value` |
| `confirm_email_change` | Anyone with the link | `token` | — | `not_found`, `expired`, `used`, `email_taken` |
| `list_audit` | Owner | filters: dates, user, action, object; `before`, the time of the last row shown | The next 50 audit rows still in the instance, newest first, each with the record's name and `changes` | `not_allowed` |
| `sign_in` | Anyone | Email, password, second factor | The landing page with `owner_factor_needed` and `setup_complete`, or the reason refused; `mfa_required` names the kinds of factor the account has | `signin_failed`, `mfa_required`, `rate_limited` |
| `list_team_members` | Team members | — | `id`, `full_name`, `is_practitioner` | `not_allowed` |

Server-only functions, not callable from the browser:

| Function | Used by | Does |
|---|---|---|
| `require_role(*roles)`, `require_permission(flag)` | Every feature | The decorators of 1.5 |
| `require_fresh_second_factor` | Every feature with an action of rule 15 | The check of 1.5, step 3 |
| `create_customer_account(contact_id, browser_language)` | f-025, `mb-2-subs` f-051 | Creates a Customer account as in 1.3 |
| `create_owner_account(email, full_name)` | Mgmt's New client action, through the management endpoint (f-012) | Creates the first Owner account as in 1.3 |
| `write_audit(...)` | Every feature | Writes one `activity_log` row |
| `latest_team_sign_in()` | The heartbeat (f-012) | The latest `last_login` of any team member |
| `owner_emails()` | The event push to Mgmt (f-012) | The emails of every active Owner |
~~~~

### 17. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\custom-component-register.md`

Lines 1 to 18. f-006-19: the component register, whole

~~~~
---
title: "mb-1-fda app1: custom component register"
updated: "2026-12-28"
doc-id: "mb-34ad49f8"
type: project
aliases: ["mb-34ad49f8"]
---

# Custom component register: app1

The custom components the application may hold (UI Standards section 3, items 5, 7 and 8). Each is an Anvil form under `client_code/components`, and its screen requirement is in the named feature.

| Component | Used by | Built from | Feature |
|---|---|---|---|
| `components.TooltipSwitch` | The app bar of `layouts.AdminLayout` | Theme components | f-006 |
| `components.HelpMenu` | Every layout's app bar | Theme components | f-006 |
| `components.VideoPlayer` | `components.HelpMenu` and the help page | Theme `Dialog`, `Text` and `Button`, and one hidden widget around the browser's `video` element with a `track`, which the theme does not provide | f-006 |
| `components.AssistButton` | Every form that offers an AI assist | Theme components | f-022 |
~~~~
