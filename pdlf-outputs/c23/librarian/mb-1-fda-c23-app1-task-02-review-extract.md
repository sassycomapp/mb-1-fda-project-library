---
title: "mb-1-fda-c23-app1-task-02-review-extract"
doc-id: "mb-634144c6"
updated: "2027-01-01"
type: record
aliases: ["mb-634144c6"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 02: what the three earlier verdicts found on LoginForm (the correction of each), and what the finished part of the design review says that reaches it

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-1-verdict.yaml`

Lines 31 to 31. Round 1, f-001-7

~~~~
      Now: "A page load action that routes, shows the two messages and remembers the place" names no event handler, no server function and no condition, and get_wizard is for the Owner only, so nothing says how a Manager, Admin or Staff page load learns that setup is incomplete. After: the handler, the function or functions it calls, and the condition for each route of architecture reference section 10 and for each message are stated.
~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-1-verdict.yaml`

Lines 39 to 39. Round 1, the fresh sign-in

~~~~
      Now: changing a role, inviting an Owner and changing the sign-in email need a sign-in within 5 minutes, and no screen or finding gives that step. f-001-7 opens the sign-in form only for an ended session, repeats no action, and a signed-in user on the sign-in route is sent on to the home screen (architecture reference section 10). After: a High finding states how UsersForm and AccountForm ask the signed-in user to sign in again, what shows, and how the action is then repeated; the UF-03 and UF-04 rows say so; the task list file has its line.
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-1-verdict.yaml`

Lines 87 to 87. Round 1, f-001-3 and 7: changes behaviour

~~~~
      Now: all four say "No", though f-001-3 replaces the reset email with a new function anyone may call that also sends links to invited accounts, f-001-7 adds routing and a return to the same place, f-001-37 adds a 50-row limit and a Show more button, and f-006-6 adds a Watch action to tooltips. After: each says "Yes" and what changes.
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-1-verdict.yaml`

Lines 95 to 95. Round 1, f-001-3, 8, 39: specification and matrix entries

~~~~
      Now: these corrections add a function or change what a function takes or returns (request_password_reset, sign_in, get_my_account, list_audit, get_published_policies), and none says that the feature specification and the access matrix must change with it, so the corrected screens would disagree with both. After: each such finding names the specification entry and the access matrix entry to be corrected with it.
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-1-verdict.yaml`

Lines 103 to 103. Round 1, f-001-39: number keyboard

~~~~
      Now: the number keyboard is asked for txt_code on LoginForm only; SetPasswordForm's txt_code, the same 6-digit field, has the same gap. After: the finding names both forms.
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-2-verdict.yaml`

Lines 7 to 7. Round 2, f-001-3: password reset

~~~~
      Now: request_password_reset sends a set-password link to any account, and the finding does not say what the second step of SetPasswordForm does for an account that already has a second factor, whether set_password through this link gives a sign-in time, or what a deactivated account receives. Nothing in the correction stops whoever holds the mailbox from setting a new password, enrolling a factor and being signed in without the existing factor. After: a reset of an account that has a second factor enrols none and gives no signed-in session without that factor, a deactivated account gets no link, and the finding names the screen behaviour and the f-001 specification and access matrix entries that change for it.
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-2-verdict.yaml`

Lines 15 to 15. Round 2, f-006-6: Watch on every component

~~~~
      Now: "These elements, and no others" give Watch to one or two components of each process, so other components of the same process offer none, for example LoginForm btn_password, btn_verify and btn_forgot, SetPasswordForm btn_confirm_code, UsersForm btn_send_invite, mnu_role and mnu_status, AccountForm btn_password and btn_email, and the AuditForm filters. After: every actionable component whose process has a help video offers Watch, picked by names or by one rule that leaves no choice, with the video stated where a form has two.
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-2-verdict.yaml`

Lines 47 to 47. Round 2, f-001-9 and 7: the Owner with the wrong factor

~~~~
      Now: f-001-9 shows its message and btn_add_passkey on LoginForm after the Owner's sign-in, while f-001-7 routes every successful sign-in away from LoginForm, so the two cannot both be applied. f-001-9 also names no handler and no way for the form to know the factor kind (sign_in answers with the landing page or the reason refused). After: the two findings agree where such an Owner is after signing in, and f-001-9 names how the form learns the case, the button's action, and the f-001 specification and access matrix entries that change for it.
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-3-verdict.yaml`

Lines 7 to 7. Round 3, f-001-9 and 7: Continue for now

~~~~
      Now: btn_continue_click "routes by f-001-7", and f-001-7 keeps the form on LoginForm in the f-001-9 state whenever owner_factor_needed is true, on page load and after sign-in. Continue for now therefore never leaves the screen. While setup is incomplete, the Owner's route is also the wizard, whose functions are Owner-only and refused to this Owner. After: f-001-7 and f-001-9 agree that the button leaves the state, and the finding names where this Owner goes, with setup complete and with setup incomplete.
~~~~

### 10. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-3-verdict.yaml`

Lines 15 to 15. Round 3, f-001-9: remove_other_factors

~~~~
      Now: remove_other_factors is given as "Owner, own account" and removes every factor that is not FIDO2. No condition requires that a FIDO2 factor is enrolled, so a direct call can leave the account with a password only. Its caller is also an Owner to whom rule 11 refuses every Owner-only function while the other factor is enrolled, and nothing says how this function stands to that. After: the function removes nothing unless the server finds a FIDO2 factor on the caller's account, and it can be called by the Owner it is meant for without contradicting rule 11.
~~~~

### 11. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-3-verdict.yaml`

Lines 31 to 31. Round 3, f-001-3: set_password when signed in

~~~~
      Now: f-001-3 says that for any account with a second factor set_password "saves the password, keeps no sign-in time, signs the session out and answers false". Every account has a second factor, and AccountForm calls the same function, so each change of password in My account would sign the user out, while f-001-41 shows "Saved.". After: the sign-out applies only to a password set through the set-password link; a signed-in change keeps the session and shows its result.
~~~~

### 12. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-3-verdict.yaml`

Lines 39 to 39. Round 3, f-001-3 and 7: reset message

~~~~
      Now: f-001-3 says LoginForm shows the message, but the page load of f-001-7 knows only the reasons fresh and idle, so LoginForm cannot learn that a password was just reset. After: the page load states how LoginForm learns this and what it then shows.
~~~~

### 13. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-3-verdict.yaml`

Lines 47 to 47. Round 3, f-001-36 and 46: btn_back

~~~~
      Now: f-001-36 shows btn_back on the second step only and returns to the first step; f-001-46 says that in a fresh sign-in btn_back returns to the form the user came from. The one button has two actions on the same step, and the first step of a fresh sign-in has no way back. After: the two findings state one behaviour of btn_back for each state of LoginForm, and every state of a fresh sign-in has a way back.
~~~~

### 14. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-3-verdict.yaml`

Lines 55 to 55. Round 3, rate_limited

~~~~
      Now: sign_in can answer rate_limited, and neither the screen requirements nor the review gives a message for it; the word does not occur in the review. The reset request of f-001-3 is also rate limited and states no result when refused. After: a finding gives each of these refusals its phrase key, English text and place on the screen, without showing whether an address has an account.
~~~~

### 15. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\tasks\mb-1-fda-c23-app1-task-01-round-3-verdict.yaml`

Lines 95 to 95. Round 3, f-001-16: the two rules that differ

~~~~
      Now: the proposed correction keeps the sign-in card with a step label and writes new wording into UI Standards 8 item 7. As the rule stands the corrected screen breaks it, and no step of this run changes that rule. After: the finding states the two rules that differ for sign-in as a fault of the rule, reported for decision, and proposes no new rule text; its screen correction is marked as depending on that decision.
~~~~

### 16. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 187 to 188. f-010-11 target size, f-010-12 empty navigation slot

~~~~
| f-010-11 | Every form with a standard `Button` or `IconButton` | Buttons | The theme draws them 40 px high, with no larger touch area. Seen in the theme's source | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a 48 px touch area on standard buttons and icon buttons | High | No |
| f-010-12 | CustomerLayout, BlankLayout, ErrorLayout, Form | `layout_shell` with an empty `navigation` slot | The theme keeps a 360 px drawer column from 980 px width even when it holds nothing, and shows a menu button that opens an empty drawer below that. Sign-in and public pages sit off centre. Seen in the theme's source | spec-ui-standards section 7 item 8 (centred card) | Change `m3-custom-theme`: a layout with an empty navigation slot shows no drawer and no menu button | High | No |
~~~~

### 17. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 193 to 193. f-010-17: page load and language of the sign-in screens

~~~~
| f-010-17 | All four layouts, Actions | Page load | No layout states the order that shows the saved palette with no flash: `apply_saved` first. ErrorLayout has no page load, so the saved palette and the device's mode are not applied when the error page is the first page; CustomerLayout's page load names the palette and not the mode. No layout sets the page's `lang` attribute, so a screen reader can read the page as the wrong language | f-010 scope rules 4 and 5; f-010 specification 1.2; spec-ui-standards section 13 item 1 (WCAG 2.2, 3.1.1); f-006 specification 1.1 | The page load of each of the four layouts runs these start-up calls in this order: 1 `m3x_theming.apply_saved()`; 2 `m3x_theming.set_menu_style("standard")` (D-1); 3 `m3x_motion.set_scheme("standard")` (D-3); 4 `m3x_theming.set_palette` with the value of `get_palette`; 5 `m3x_theming.set_mode("system")`; 6 the page's `lang` attribute is set, by the cases of f-006 specification 1.1: on CustomerLayout, the public pages, the business language; on AdminLayout, BlankLayout and ErrorLayout, for a signed-in user (`get_my_account` answers), the `language` it returns; signed out on BlankLayout, which frames the sign-in and set-password screens, the browser's language (`anvil.js.window.navigator.language`, its first two letters) when `get_offered_languages` lists it, otherwise the business language; signed out on ErrorLayout, the business language; a language no longer offered falls back to the business language, then to `en`. The business language is `app_language`, which `get_public_header` also returns. So the page load of each of the four layouts also calls `get_offered_languages`, and those of BlankLayout and ErrorLayout also call `get_public_header` and, only when a user is signed in, `get_my_account`. Corrected with it: the `get_public_header` entry of the f-004 specification section 2 and its access matrix entry. ErrorLayout gets a page load | High | Yes: the business's colours show |
~~~~

### 18. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 211 to 211. f-010-35, stands as recorded

~~~~
| f-010-35 | All four layouts, Elements | The top app bar (slots `app_bar_title`, `app_bar_links`, `slot_4`, `slot_2`) | The theme hides the top app bar and shows it only on narrow windows: at 980 px and narrower under `NavigationDrawerLayout`, at 600 px and narrower under `NavigationRailLayout` with the modal drawer. So on a desktop no layout shows the help videos, and the admin layout shows no tooltips switch, Dashboard button, account menu with Sign out, business name or logo. Seen in the theme's source | spec-ui-standards section 12 items 1 and 2; f-006 scope rules 6 and 12 | Change `m3-custom-theme`: both layouts show the top app bar, with its title and links slots, at every window width. On wide windows it stands above the content, beside the drawer or rail, and the content begins below it; its menu button shows only where the drawer or rail is collapsed, and never with an empty navigation slot (f-010-12). The places are then: AdminLayout, `img_logo` and `text_business_name` in `slot_4`, and `tooltip_switch`, `help_menu`, `ibtn_dashboard` and `avm_account` in `slot_2`; CustomerLayout, `img_business_logo` and `text_business_name` in `app_bar_title`, `help_menu` in `app_bar_links`; BlankLayout and ErrorLayout, `help_menu` in `app_bar_links` | High | Yes: the controls, name and logo show on wide windows |
~~~~

### 19. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 299 to 299. f-006-6: the Watch offer on forms that list a help video

~~~~
| f-006-6 | Each form that lists a help video (requirement index); VideoPlayer, note | The "Watch" offer | No element of any screen says how a tooltip offers "Watch". The theme's plain tooltip is text only and goes when the pointer leaves, so it cannot hold it; a touch screen has no pointer to rest | f-006 scope rule 14; specification 1.3 item 3; spec-ui-standards section 3 item 1 | One rule: on a form that lists a help video, every element of that form that has a tooltip takes the theme's `m3.RichTooltip` in place of the plain tooltip, its text the element's tooltip key, `action_text` `tooltip.watch.action` and `on_action` opening `components.VideoPlayer` with the video that the requirement index lists for the form. Where the index lists two videos for a form, the second plays on the elements that carry out what its key names (for example `calendar_connect`: connecting and disconnecting a calendar) and the first on every other element. The four layouts, HelpMenu and VideoPlayer list no video; TooltipSwitch lists `tooltips_switch`, so the rule applies to `sw_tooltips`. Change `m3-custom-theme`: from the component, Tab reaches the action, Escape closes the tooltip, and a long press shows it on a touch screen | High | Yes: a Watch action on tooltips |
~~~~

### 20. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Always-available controls on every layout

Lines 232 to 239. Which controls each layout holds

~~~~
### Always-available controls on every layout

The table gives each layout once f-010-35 is corrected. As the theme stands, the app bar that holds these controls shows only on narrow windows, so on a wide window none of them is there.

| Layout | Who sees it | Help videos | Tooltips switch | Dashboard |
|---|---|---|---|---|
| Admin | Owner, Manager, Admin, Staff | Yes | Yes | Yes; the dashboard has its Return button (`btn_return`, f-005) |
| Customer | Everyone | Yes | No: the application has no customer sign-in | No |
~~~~
