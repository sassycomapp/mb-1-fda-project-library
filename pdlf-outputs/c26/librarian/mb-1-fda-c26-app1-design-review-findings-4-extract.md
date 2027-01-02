---
title: "mb-1-fda-c26-app1-design-review-findings-4-extract"
doc-id: "mb-5ac264af"
updated: "2027-01-02"
type: record
aliases: ["mb-5ac264af"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: design review, the findings tables of f-001 (rest), f-004, f-002, f-016 and f-031 (part 4 of 5 of all findings tables)

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 541 to 542. Findings of f-001, the column heads, repeated

~~~~
| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 581 to 595. Findings of f-001, rows f-001-39 to the end

~~~~
| f-001-39 | LoginForm and SetPasswordForm, Elements | `txt_code` on both forms and the second step | The code field does not ask for the number keyboard, and both kinds of second factor are offered to every user | Journey (plan-design-review pass 3) | `txt_code` `type` `tel` on LoginForm and on SetPasswordForm; `sign_in`'s `mfa_required` answer names the kinds enrolled, and the second step of LoginForm shows only those. The f-001 specification section 2 entry and the access matrix entry of `sign_in` are corrected with it | Low | Yes: what the second step shows |
| f-001-40 | AccountForm, Elements, Actions and Text | `fu_photo` | A file of the wrong kind or size has no stated limit and no message | spec-ui-standards section 8 item 6; section 14.1 item 4 | `file_types` `image/jpeg, image/png`. `fu_photo_change` calls no server function and refuses a file of another type or over 5 MB; `save_practitioner` makes the same check and answers the new error `invalid_photo`. Either way `text_photo_error` (`Text` under `fu_photo`, icon `mi:error`, `icon_color` `theme:error`, hidden until a photo is refused) shows `account.booking.photo.error` "Choose a JPEG or PNG picture of up to 5 MB.", and the text and link boxes are not marked. Corrected with it: the `save_practitioner` entry of the f-031 specification section 2 and its access matrix entry | High | Yes: a check and a message |
| f-001-41 | UsersForm and AccountForm, Elements and Actions | The success messages ("Saved.", "Invitation sent.") | No component is named to show them, though the texts exist | spec-ui-standards section 3 item 1; section 14.1 item 2 | The theme's `Snackbar`, named in each action's result: `account.saved.message` (save, booking profile, password), `users.invite.sent.message` (invite, send again), `account.email.sent.message` (email change) | High | Yes: what the screen shows or does |
| f-001-42 | AccountForm, Actions and Text | `txt_new`, `txt_name`, `txt_phone`, `txt_new_email` | `set_password` errors `password_too_short`, `password_breached`, `password_has_context_word` and the `invalid_value` of `update_my_account` and `request_email_change` have no message | spec-ui-standards section 8 item 6; f-001 specification section 6 item 6 | Each field's error state: `txt_new` shows `auth.setpw.short.error`, `.breached.error` or `.context.error`; the other fields show `common.field.invalid.error` "This value was not accepted. Check it and try again." | High | Yes: a message |
| f-001-43 | UsersForm and AuditForm, Actions and Text | The invite dialog, row actions and the two lists | `not_allowed`, `invalid_role`, `own_account` and `not_invited` have no message | f-001 specification section 6 item 6; spec-ui-standards section 8 item 10 | A `Snackbar`, also when `list_users` or `list_audit` is refused: `not_allowed` `common.action.refused.error` "You cannot do this. Reload the page and try again."; `invalid_role` `users.role.invalid.error` "You cannot give this role. Choose another role."; `own_account` `users.own_account.error` "You cannot change your own role or status. Ask another Owner or Manager to do it."; `not_invited` `users.not_invited.error` "This person has already accepted the invitation. Reload the page." | High | Yes: a message |
| f-001-44 | AuditForm, Elements; every date picker and full-screen dialog of the application | `dp_from`, `dp_to` | The theme's picker shows "Date", "Select date", month and day names, "OK" and "Cancel" in English, and a full-screen dialog names its close button "Close" in English. Seen in the theme's source | spec-translation sections 2 and 5 | Change `m3-custom-theme`: `DatePicker` and the full-screen `Dialog` write their own texts in the language of the page's `lang` attribute, in the five languages; each layout's page load sets `lang`, in the start-up order of f-010-17, by the cases of f-006 specification 1.1: signed in, the `language` of `get_my_account` (`users.language`); sign-in and set-password screens before sign-in, the browser's language (`navigator.language`) when `get_offered_languages` lists it, otherwise the business language; public pages, the business language; the business language is `app_language`, which `get_public_header` also returns (f-010-17) | High | Yes: what the screen shows or does |
| f-001-45 | LoginForm, Elements and Actions | `btn_reset_factor` | The action sends an email and shows nothing, and the step the button shows on is not stated | Interaction states (plan-design-review pass 2); spec-ui-standards section 8 item 9 | `btn_reset_factor_click` then shows `auth.signin.email_sent.message` in `text_message`; state under Elements that the button shows on the second step only | High | Yes: a message |
| f-001-46 | UsersForm, AccountForm and LoginForm, Actions | `btn_change_role` (f-001-1), `btn_send_invite` (role Owner), `btn_email` | A change of role, inviting an Owner and changing the sign-in email need a sign-in within 5 minutes, and no screen gives that step, so these flows cannot be completed. A signed-in user who reaches the sign-in route is sent on to the home screen | f-001 scope rule 15; specification 1.5 step 3; UF-03, UF-04 | When `change_role`, `invite_user` or `request_email_change` answers `fresh_second_factor_needed`, the form closes its open dialog and opens `auth.LoginForm` with reason `fresh`, the form to return to and the waiting action with its values, held in the browser only. So opened, LoginForm does no routing, shows `auth.signin.fresh.message`, asks for password and second factor (`sign_in`), then opens the form it came from, whose `form_show` runs the waiting action once and shows its result. `btn_back` behaves as f-001-36 states: from the second step to the first, and from the first step to the form the user came from without running the action | High | Yes: the actions can be completed |
| f-001-47 | AccountForm and UsersForm, Actions and Text | `btn_save_booking`, `mnu_practitioner` | `save_practitioner` can answer `invalid` or `not_allowed`, and neither form has a message for them | spec-ui-standards section 8 item 6; [[[default:shared-features/shared-f-031/specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md), section 2, `save_practitioner` | On AccountForm, `invalid_photo` shows in `text_photo_error` (f-001-40); `invalid` sets the error state of `txt_specialisations` and `txt_meeting_link` with `account.booking.invalid.error` "The booking profile was not saved. Check the text and the link, then try again."; on UsersForm, `invalid` shows a `Snackbar` with `users.practitioner.invalid.error` "This was not changed. Reload the page and try again."; on both, `not_allowed` shows a `Snackbar` with `common.action.refused.error` "You cannot do this. Reload the page and try again." | High | Yes: a message |
| f-001-48 | UsersForm, Text | `users.invite.in_use.error` | "This email already has an account." does not say what to do | spec-ui-standards section 13 item 5 | "This email already has an account. Use another email, or find the person in the team list." | High | Yes: what the screen shows or does |
| f-001-49 | UsersForm, Text | `users.last_owner.error` | "The business must keep one active Owner." does not say what to do | spec-ui-standards section 13 item 5 | "The business must keep one active Owner. Make another person an Owner first." | High | Yes: what the screen shows or does |
| f-001-50 | AccountForm, Text | `account.email.taken.error` | "Another account uses this address." does not say what to do; the Confirm page of f-001-23 shows it too | spec-ui-standards section 13 item 5 | "Another account uses this address. Ask for the change again in My account with a different address." | High | Yes: what the screen shows or does |
| f-001-51 | AccountForm, Text | `account.password.wrong.error` | "The current password is not right." does not say what to do | spec-ui-standards section 13 item 5 | "The current password is not right. Type it again." | High | Yes: what the screen shows or does |
| f-001-52 | SetPasswordForm, Actions | `btn_use_passkey_click`, `btn_confirm_code_click` | Both end with "the home screen opens". The start-up routing by role and setup is stated only for LoginForm, so the first Owner, who comes in by the link, misses the setup wizard, and a Manager, Admin or Staff member invited during setup does not see "setup in progress" | architecture reference section 10; user-flows UF-02 | When enrolment succeeds, both handlers open `auth.LoginForm` with no reason, whose page load routes the signed-in user as f-001-7 sets: an Owner with setup incomplete to `onboarding.WizardForm`, another role with setup incomplete to the "setup in progress" state (f-001-8), everyone else to `queue.ActionQueueForm` | High | Yes: where a new user lands |
| f-001-53 | LoginForm, Actions and Text | `btn_signin`, `btn_verify`, `btn_passkey`, `btn_forgot` | `sign_in` can answer `rate_limited`, and a reset request can be refused as too many tries; neither has a message | f-001 specification section 6 item 6 and section 2 (`sign_in`); spec-ui-standards section 8 item 10 | Each shows in `text_message` with icon `mi:error`. For `sign_in`, `rate_limited` shows `auth.signin.failed.error` "Email or password not accepted. Check both, or wait 15 minutes after several tries.", the same as a wrong password (specification 1.4 item 2). `request_password_reset` (f-001-3) answers `rate_limited`, counted for each address typed whether or not it has an account, shown as `auth.signin.reset.rate_limited.error` "Too many requests. Wait 15 minutes, then try again.", so neither text shows whether an address has an account | High | Yes: a message |
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 684 to 693. Findings of f-004

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-004-1 | `settings.SettingsForm` | `tabs_settings` | The address names the open tab | Low | Yes |
| f-004-2 | `settings.BusinessProfileTab` | `fu_logo`, `fu_business_logo` | A refused logo says why, and the allowed kinds and size are shown | High | Yes |
| f-004-3 | `settings.SettingsForm` | `btn_return_setup` | The button back to the setup shows only to an Owner, and only while the setup is in progress | High | Yes |
| f-004-4 | `settings.BusinessProfileTab` | `profile.link.error`, `common.field.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-004-5 | `settings.SettingsForm` | every tab with a Save button | Leaving a tab or a form with typed, unsaved work asks first; the rule is UI Standards section 8 item 12 and holds on every form | High | Yes |
| f-004-6 | `settings.BusinessProfileTab` | `txt_website`, the four social links | The phone shows the keyboard for web addresses | Low | Yes |
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 735 to 743. Findings of f-002

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-002-1 | `settings.VaultForm` | `text_key`, `btn_copy_key` | The set-up key can be typed or copied | High | Yes |
| f-002-2 | `settings.VaultForm` | `dlg_confirm` | Deleting a key asks first | High | Yes |
| f-002-3 | `settings.VaultForm` | `text_message`, `txt_code` | Each refusal has its own message | High | Yes: what the screen shows or does |
| f-002-4 | `settings.VaultForm` | `dlg_value`, `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-002-5 | `settings.VaultForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 869 to 891. Findings of f-016

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-016-1 | `crm.ContactListForm` | `btn_export` | “Export” with nothing chosen exports the whole list shown | Medium | Yes |
| f-016-2 | `crm.ContactForm` | `dlg_confirm` | Deleting asks first | High | Yes |
| f-016-3 | `crm.ContactForm` | `txt_email` | A second person with the same email is refused, with a hint to merge | High | Yes: what the screen shows or does |
| f-016-4 | `crm.LeadsForm` | `tabs_stage` | A lead that changed meanwhile shows its true stage | High | Yes |
| f-016-5 | `crm.ImportForm` | `rp_mapping` | Matching columns are chosen beforehand | Low | Yes |
| f-016-6 | `crm.ImportForm` | `text_file_error` | An unreadable file says so | High | Yes: what the screen shows or does |
| f-016-7 | `crm.MergeForm` | `btn_do` | The button says “Merge”, not “Confirm” | High | Yes: what the screen shows or does |
| f-016-8 | `crm.MergeForm` | `srch_other` | The second record had no way to be chosen; now it has | High | Yes |
| f-016-9 | `crm.ContactForm` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-016-10 | `crm.ContactForm` | `sw_dnc` | The switch has its name for screen readers | High | Yes |
| f-016-11 | `crm.ContactForm` | `contact.note.empty.error`, `common.field.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-016-12 | `crm.MergeForm` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-016-13 | `crm.MergeForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-016-14 | `crm.MergeForm` | `merge.same.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-016-15 | `crm.ContactListForm` | `srch_search` | The names found show while the search field is open; on a phone that field covers the list | Medium | Yes |
| f-016-16 | `crm.ContactListForm` | `btn_download` | The export has a button to download it; before, the link had no place | High | Yes |
| f-016-17 | `crm.LeadsForm` | `text_urgent` | The urgent mark is a text with an icon; a `Chip` is a button, and this one did nothing | High | Yes |
| f-016-18 | `crm.LeadsForm` | `btn_more` | The list loads 50 leads at a time, with “Show more” | Medium | Yes |
| f-016-19 | `crm.ImportForm` | `text_result` | The counts are spoken by screen readers; a `Heading` cannot do that | High | Yes |
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 1106 to 1150. Findings of f-031

~~~~
#### Findings

| No | Screen | Element | What is true after the correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|
| f-031-1 | `services.ServicesForm` | `dd_form`, `ibtn_remove_field` | A saved set of questions can be changed, and a question removed | High | Yes |
| f-031-2 | `bookings.AvailabilityForm` | `btn_hours` on bookings.CalendarForm | No button led to this screen; the Calendar now has one | High | Yes |
| f-031-3 | `bookings.AvailabilityForm` | `ibtn_remove` | A day entered by mistake can be removed | High | Yes |
| f-031-4 | `bookings.AvailabilityForm` | `ibtn_add_hours` | A day can have a break | Medium | Yes |
| f-031-5 | `settings.BookingTab` | `ibtn_remove` | A day entered by mistake can be removed | High | Yes |
| f-031-6 | `settings.BookingTab` | `ibtn_add_hours` | A day can have a break | Medium | Yes |
| f-031-7 | `bookings.CalendarForm` | `ibtn_add` | Each empty hour has a button to book there | High | Yes |
| f-031-8 | `bookings.CalendarForm` | `grid_days` | Opens as one day on a phone | Medium | Yes |
| f-031-9 | `bookings.BookingForm` | `btn_move_save` | Changing the time had no button to finish; now it has | High | Yes |
| f-031-10 | `bookings.BookingForm` | `rg_by` | Cancelling asks who wanted it | High | Yes |
| f-031-11 | `bookings.PublicBookingForm` | `rp_slots` | A day without free times says so | High | Yes |
| f-031-12 | `bookings.PublicBookingForm` | `rp_slots` | After a clash everything typed stays | High | Yes: what the screen shows or does |
| f-031-13 | `bookings.ManageBookingForm` | `text_contact` | Once it is too late to change, the contact details show | High | Yes: what the screen shows or does |
| f-031-14 | `bookings.ManageBookingForm` | `btn_do`, `btn_do_cancel` | The buttons say “Cancel booking” and “Keep booking” | High | Yes: what the screen shows or does |
| f-031-15 | `bookings.RecurringForm` | `dlg_confirm` | Stopping a series asks first | High | Yes |
| f-031-16 | `services.ServicesForm` | `dlg_service` | The dialog has a headline and a button named for what it does | High | Yes |
| f-031-17 | `services.ServicesForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-031-18 | `services.ServicesForm` | `sw_active` | The switch has its name for screen readers | High | Yes |
| f-031-19 | `bookings.AvailabilityForm` | `sw_day`, `sw_available` | The switch has its name for screen readers | High | Yes |
| f-031-20 | `bookings.AvailabilityForm` | `availability.time.error`, `availability.date.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-031-21 | `bookings.AvailabilityForm` | Actions, List the team | The functions asked for at this point are named with the roles that may call them | High | Yes |
| f-031-22 | `settings.BookingTab` | `sw_day`, `sw_available` | The switch has its name for screen readers | High | Yes |
| f-031-23 | `settings.BookingTab` | `hours.time.error`, `hours.date.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-031-24 | `bookings.CalendarForm` | Actions, List the team | The functions asked for at this point are named with the roles that may call them | High | Yes |
| f-031-25 | `bookings.BookingForm` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-031-26 | `bookings.BookingForm` | `btn_cancel_booking` | The secondary action is an outlined button, not a text button | High | Yes |
| f-031-27 | `bookings.BookingForm` | `common.field.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-031-28 | `bookings.BookingForm` | `booking.status.error` | An action that fails has its own message, which this phrase key holds | High | Yes |
| f-031-29 | `bookings.PublicBookingForm` | `sw_zone` | The switch has its name for screen readers | High | Yes |
| f-031-30 | `bookings.PublicBookingForm` | `common.field.invalid.error` | A refused entry has its own message, which this phrase key holds | High | Yes |
| f-031-31 | `bookings.ManageBookingForm` | `dlg_confirm` | The dialog has a headline and a button named for what it does | High | Yes |
| f-031-32 | `bookings.RecurringForm` | `dlg_repeat` | The dialog has a headline and a button named for what it does | High | Yes |
| f-031-33 | `bookings.RecurringForm` | `btn_cancel` | The secondary action is an outlined button, not a text button | High | Yes |
| f-031-34 | `services.ServicesForm` | the seven number fields | The phone shows the number keyboard | Low | Yes |
| f-031-35 | `services.ServicesForm` | `text_meeting_error` | The message about a video call without a link has its place, and is spoken | High | Yes |
| f-031-36 | `services.ServicesForm` | `hdg_people` | The group of team members has its name above it | High | Yes |
| f-031-37 | `bookings.BookingForm` | `text_slots_error` | “Time just taken” and “no free times” have their place, and are spoken | High | Yes |
| f-031-38 | `bookings.PublicBookingForm` | `text_slots_error`, `text_accept_error` | The messages on the times and on the box to tick have their place, and are spoken | High | Yes |
| f-031-39 | `bookings.ManageBookingForm` | `text_slots_error`, `text_contact` | The reasons a booking was not moved have their place, and are spoken | High | Yes |
| f-031-40 | `bookings.RecurringForm` | `text_clashes` | The list of taken times has its name above it, and is spoken | High | Yes |
| f-031-41 | `bookings.PublicBookingForm` | `icard_service` | A service can be reached with Tab and chosen with Enter or Space; the theme's `InteractiveCard` heard only the mouse, as f-010-22 says. Corrected in `m3-custom-theme` | High | Yes |
~~~~
