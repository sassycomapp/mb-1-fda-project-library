---
title: "mb-1-fda-c23-app1-question-qc-elements-f-001-extract"
doc-id: "mb-26bcfc06"
updated: "2027-01-02"
type: record
aliases: ["mb-26bcfc06"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Section 2. Elements of the five forms of shared-f-001, for the QC

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 2. Elements

Lines 41 to 63. LoginForm

~~~~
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
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 2. Elements

Lines 185 to 205. SetPasswordForm

~~~~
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
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 2. Elements

Lines 319 to 347. UsersForm

~~~~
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
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 2. Elements

Lines 505 to 547. AccountForm

~~~~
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
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 2. Elements

Lines 708 to 727. AuditForm

~~~~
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
~~~~
