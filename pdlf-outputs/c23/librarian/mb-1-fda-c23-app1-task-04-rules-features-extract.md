---
title: "mb-1-fda-c23-app1-task-04-rules-features-extract"
doc-id: "mb-40951c5b"
updated: "2027-01-01"
type: record
aliases: ["mb-40951c5b"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 04: what f-004 and f-002 ask of their screens, with the fresh second factor and the values fixed at setup

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-004\scope.md` > Rules

Lines 23 to 35. Settings hub and business profile rules

~~~~
1. Settings is one form with one tab per subject. Each tab belongs to the feature named beside it in the tab table of `specification.md`, which holds the tab's fields, checks and actions.
2. Each product shows the tabs the tab table gives it, in the table's order.
3. A tab is shown only to the roles the table names, and every read and save is checked again on the server (f-001 rule 5). Admin, Staff and Customers have no Settings.
4. Every save writes one audit row with each changed field's value before and after (f-001); a credential is never shown or saved in a tab (f-002 rule 4).
5. While setup is in progress, a tab opened from the setup wizard shows "Return to setup" (f-003 rule 11).
6. A value fixed at setup (f-003 rule 12) is shown read-only.
7. The Feature switches tab turns off a whole area the business does not use (marketing, blog, blog comments); a switched-off area leaves the menu and the public site, and its data is kept.

### The business profile

8. The business profile holds the business's name, description, tagline, logos, contact details, address, time zone, business language (f-006), entity type, social links and accreditations.
9. The business name (2 to 100 characters), contact email (a valid address), phone (E.164), country (ISO 3166-1) and time zone (an IANA zone) are required; the setup wizard's `business_profile` step is done when they are set (f-003).
10. A logo is a PNG, JPEG or WebP file of at most 2 MB.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-004\scope.md` > Limits

Lines 46 to 47. Demo read-only; what f-004 provides

~~~~
- In a demo app the business profile is read-only (f-014 rule 7).
- Every tab other than Business profile and Feature switches is its feature's own screen; f-004 provides only the hub around it.
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 1.1 Opening Settings

Lines 17 to 19. Opening Settings and tabs

~~~~
1. Settings opens from the menu for an Owner or Manager; other roles do not see the menu item.
2. `get_settings_tabs` returns the product's tabs the user's role may see, in the order of 1.2. The form shows them with the theme's Tabs and opens the first, or the tab named in the address (for example from the setup wizard).
3. Each tab loads its own feature's screen and calls that feature's functions.
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 1.2 Tabs

Lines 25 to 29. Tab table, first rows

~~~~
| Key | Tab | Feature | Roles | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|---|---|
| `business_profile` | Business profile | f-004 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `palette` | Brand palette | f-010 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `hours` | Hours | f-031 | Owner, Manager | ✔ | ✔ | ✔ | |
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 1.2 Tabs

Lines 32 to 32. Tab legal_ack in Mybizz-FDA

~~~~
| `legal_ack` | Legal acknowledgement (view) | f-026.2 | Owner | ✔ | ✔ | ✔ | ✔ |
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 1.2 Tabs

Lines 40 to 54. Tabs, products and roles

~~~~
| `users` | Users and permissions | f-001 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `email` | Email | f-018 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `domain` | Domain | f-018 | Owner | | ✔ | ✔ | ✔ |
| `channels` | Channels and embeds | f-020.1, f-046, f-047 | Owner | ✔ | ✔ | ✔ | ✔ |
| `webchat` | Webchat | f-044 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `approval` | Approval and follow-up | f-049, f-021.1, f-048 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `voice` | Voice | f-045 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `ai` | AI key and spending | f-022.2 | Owner | ✔ | | | |
| `theme` | Theme | f-027 | Owner, Manager | | ✔ | ✔ | ✔ |
| `feature_switches` | Feature switches | f-004 | Owner | | ✔ | ✔ | ✔ |
| `legal_pages` | Legal pages | f-026.1 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `data` | Data | f-008 | Owner | ✔ | ✔ | ✔ | ✔ |
| `plan_billing` | Plan and billing | f-013 | Owner | ✔ | ✔ | ✔ | ✔ |
| `vault` | Vault | f-002 | Owner | ✔ | ✔ | ✔ | ✔ |
| `setup` | Setup | f-003 | Owner | ✔ | ✔ | ✔ | ✔ |
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 1.3 Business profile tab

Lines 58 to 61. Business profile tab behaviour

~~~~
1. The tab shows the fields of rule 8, with the required fields of rule 9 marked.
2. `update_business_profile` checks each field (rules 9 and 10), saves only the fields this tab owns, writes the audit row, and returns each refused field with its message. A changed `business_name` is pushed to Mgmt as `business_name_changed` with the new name (f-012).
3. A logo is stored in Anvil Media in `business_profile`; the public website uses `business_logo`, the admin area and documents use `logo`.
4. The check `business_profile_complete` is registered for the setup wizard's `business_profile` step (f-003).
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 2. Server functions

Lines 79 to 82. Server functions of the two forms

~~~~
| `get_settings_tabs` | Owner, Manager | — | The visible tabs of 1.2 | `not_allowed` |
| `get_business_profile` | Owner, Manager | — | The fields of rule 8 | `not_allowed` |
| `update_business_profile` | Owner, Manager | Changed fields of rule 8 | — | `not_allowed`, `field_invalid` with the field and message, `demo_read_only` |
| `upload_logo` | Owner, Manager | `which` (`logo` / `business_logo`), file | — | `not_allowed`, `file_type`, `file_too_large`, `demo_read_only` |
~~~~

### 9. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 2. Server functions

Lines 92 to 92. The bio assist is registered on the Business profile tab

~~~~
| `register_assist("bio", …)` (f-022) | At start-up | Registers the profile and bio writer on the Business profile tab ([[[default:shared-features/shared-f-022/specification]]](C:/dev/project-library-global/shared-features/shared-f-022/specification.md) 1.2) |
~~~~

### 10. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > shared-f-004 — Specification

Lines 112 to 120. Security and languages

~~~~
- **Role scope:** as the Roles column of 1.2 and section 2.
- **Fresh second factor:** none in the hub; a tab's feature asks for one where its rules need it (for example f-032's gateway change).
- **Audited:** every save, as `setting_changed`, with before and after.
- **Level 3 controls:** the payment gateway, invoicing, users and Vault tabs follow their features.
- **Uploads:** logos are checked by type from the file's content, not its name, and never served as SVG.

## 6. Text and languages

Every tab name, field label, tooltip, help video and message of f-004 exists in English, French, German, Spanish and Italian, in the user's language. The business name, description and tagline are the client's own text and are not translated.
~~~~

### 11. `C:\dev\project-library-global\shared-features\shared-f-006\specification.md` > 1.2 Changing a language

Lines 33 to 34. Changing the business language

~~~~
2. The Owner or a Manager changes the business language on the Business profile tab (f-004) with `set_app_language`; the public website and every later document and email use it. Users keep their own language.
3. Both accept only an offered language (`get_offered_languages`).
~~~~

### 12. `C:\dev\project-library-global\shared-features\shared-f-003\scope.md` > The wizard (f-003.2)

Lines 38 to 39. Return to setup and fixed values

~~~~
11. A step that sets a Settings value opens that Settings tab, which shows "Return to setup" until the wizard is complete.
12. Values that are fixed once confirmed (f-034's tax country and currency, f-026's acknowledgement) are confirmed in their step and never changed afterwards.
~~~~

### 13. `C:\dev\project-library-global\shared-features\shared-f-002\scope.md` > What the Vault holds

Lines 23 to 26. What the Vault holds

~~~~
1. The Vault holds the client's keys: every credential the Owner enters for the client's own account at an outside service, and the secrets the instance itself receives for those accounts (for example a Stripe webhook signing secret).
2. Credentials Mybizz creates for the instance (the management token, the event push token, the AWS keys for email and the R2 storage keys) are platform credentials. They are held in the instance's settings on the application server, never in the Vault, and the Owner never sees or changes them (decision 25).
3. Every Vault entry has a registered name. A feature that keeps a credential registers its names in `shared-f-002-schema.md`, marked with its feature number. The Vault refuses any other name.
4. A credential is stored nowhere else: never in a settings table, in code, in a document, in a log or in an error message. Every function that saves a settings table refuses a credential field, and every function that returns settings returns `***` for a credential that is set.
~~~~

### 14. `C:\dev\project-library-global\shared-features\shared-f-002\scope.md` > Rules

Lines 35 to 50. Opening, entries and Vault codes

~~~~
7. Only an Owner opens the Vault. Each opening needs a fresh second factor (f-001 rule 15) and a code from that Owner's own authenticator app. A code is accepted once only.
8. The Vault stays open for 5 minutes after the Owner's last action in it, then closes. Leaving the Vault or signing out closes it at once. Nothing remembers an earlier opening.
9. Five wrong codes in a row lock the Vault for that Owner for 15 minutes.
10. Every opening, every lock, and every change to an entry or to a Vault code emails every active Owner, writes an audit row (f-001), and is pushed to Mgmt as an event (f-012). No email, row or event ever holds a value.
11. On the first day of each month, every active Owner receives a summary of the previous month's openings, locks and changes, so the pattern is reviewed and not only each event.

### Entries

12. In the open Vault an Owner sees each entry's name, the feature that uses it, when it was last changed and by whom. A value is never shown again once saved.
13. An Owner adds, replaces or deletes an entry. A feature may check a value before it is saved (for example f-032 accepts only a Stripe restricted key of the right mode).
14. An entry the Owner entered reaches its maximum age after one year. From 14 days before, the Owner is emailed until the entry is replaced.

### Vault codes

15. Each Owner enrols an authenticator app on that Owner's first opening of the Vault, from a QR code, confirmed with one code.
16. An Owner who loses the authenticator resets the Vault code alone: after a fresh sign-in, the Owner asks for a reset, and an emailed single-use link, valid for 10 minutes, clears that Owner's Vault code. No entry is read or changed. The next opening enrols a new authenticator.
~~~~

### 15. `C:\dev\project-library-global\shared-features\shared-f-002\scope.md` > Limits

Lines 59 to 59. Demo read-only

~~~~
- Demo instances keep the Vault read-only (f-014).
~~~~

### 16. `C:\dev\project-library-global\shared-features\shared-f-002\specification.md` > 1. Behaviour

Lines 29 to 54. Opening, enrolling, resetting, entries

~~~~
### 1.2 Opening the Vault

1. The Owner chooses Vault in Settings. If the Owner's last second factor is older than 5 minutes, the instance asks for it again (f-001, specification 1.5).
2. With no `vault_codes` row for the Owner, the instance starts enrolment (1.3).
3. Otherwise the Owner enters the 6-digit code. `vault_open` checks the lock counter `vault:{user row id}` (f-009), then the code with `pyotp`, accepting the current time step or the one before, and only a step later than `last_step`.
4. A wrong code adds one to the counter; the fifth locks the Vault for that Owner for 15 minutes, and 1.6 runs with `vault_locked`.
5. A right code clears the counter, stores the step in `last_step`, sets `vault_open_until` in `anvil.server.session` to 5 minutes ahead, and 1.6 runs with `vault_opened`.
6. Every Vault function checks `vault_open_until` and moves it 5 minutes ahead. A function called after that time fails with `vault_closed`. `vault_close`, leaving the Vault form and signing out clear it.

### 1.3 Enrolling a Vault code

1. `vault_start_enrolment` creates a base32 secret with `pyotp`, keeps it in `anvil.server.session`, and returns the `otpauth://` address the form shows as a QR code, labelled with the business name and the Owner's email.
2. `vault_confirm_enrolment` checks one code against it, then writes the `vault_codes` row with the secret encrypted, and 1.6 runs with `vault_code_enrolled`. The Vault is then open, as in 1.2 step 5.

### 1.4 Resetting a Vault code

1. A signed-in Owner with a fresh second factor calls `vault_request_code_reset`. The instance creates a random 32-byte token, stores its SHA-256 and an expiry 10 minutes ahead, and emails the link to that Owner's own address only.
2. The link calls `vault_complete_code_reset` with the token. A matching, unexpired token deletes that Owner's `vault_codes` row; no `vault` row is read or changed. 1.6 runs with `vault_code_reset`.
3. A token is used once; a second request replaces the first.

### 1.5 Entries

1. `vault_list` returns the registered names, each with its state: set or empty, feature, `entered_by`, `updated_at`, `updated_by`. Values are never returned.
2. `vault_save` takes a registered name entered by `owner` and a value, runs the registering feature's check if it has one, encrypts the value and writes the row. 1.6 runs with `vault_entry_saved`.
3. `vault_delete` removes an `owner` row after the Owner confirms a message naming the feature that stops working. 1.6 runs with `vault_entry_deleted`.
4. An `instance` entry is written and removed only by its feature, through `set_vault_secret_system` and `delete_vault_secret_system`; the audit row names the actor `system`.
~~~~

### 17. `C:\dev\project-library-global\shared-features\shared-f-002\specification.md` > 2. Server functions

Lines 75 to 88. Server functions and error codes

~~~~
## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `vault_status` | Owner | — | Enrolled or not; locked until; open until | `not_allowed` |
| `vault_start_enrolment` | Owner, fresh second factor | — | `otpauth://` address | `not_allowed`, `fresh_second_factor_needed`, `already_enrolled`, `demo_read_only` |
| `vault_confirm_enrolment` | Owner, fresh second factor | `code` | — | `not_allowed`, `fresh_second_factor_needed`, `wrong_code`, `no_enrolment_started` |
| `vault_open` | Owner, fresh second factor | `code` | — | `not_allowed`, `fresh_second_factor_needed`, `not_enrolled`, `wrong_code`, `locked` |
| `vault_close` | Owner | — | — | — |
| `vault_list` | Owner, Vault open | — | The entries of 1.5 | `not_allowed`, `vault_closed` |
| `vault_save` | Owner, Vault open | `name`, `value` | — | `not_allowed`, `vault_closed`, `unknown_name`, `not_owner_entry`, `value_refused`, `demo_read_only` |
| `vault_delete` | Owner, Vault open | `name` | — | `not_allowed`, `vault_closed`, `unknown_name`, `not_owner_entry`, `demo_read_only` |
| `vault_request_code_reset` | Owner, fresh second factor | — | — | `not_allowed`, `fresh_second_factor_needed`, `not_enrolled`, `email_not_sent` |
| `vault_complete_code_reset` | The signed-in Owner the link was sent to | `token` | — | `link_invalid`, `link_expired` |
~~~~

### 18. `C:\dev\project-library-global\shared-features\shared-f-002\specification.md` > 5. Security

Lines 124 to 127. Security

~~~~
- **Role scope:** Owner only for every function in section 2; every function carries f-001's decorator.
- **Fresh second factor:** `vault_open`, enrolment and `vault_request_code_reset` (f-001 rule 15).
- **Audited:** every event of 1.6, with the Owner, address, time and entry name, never a value.
- **Level 3 controls:** the Vault is an administration and payment path (`ts-method.md` section 1): FIDO2 sign-in for every Owner (f-001), a fresh second factor and a single-use authenticator code on every opening, a 5-minute open window, a lock after 5 wrong codes, every event emailed to every Owner and pushed to Mgmt, and encryption with a key held outside the database.
~~~~

### 19. `C:\dev\project-library-global\shared-features\shared-f-002\specification.md` > 6. Text and languages

Lines 140 to 140. Entry names and their translated description

~~~~
Vault entry names are fixed identifiers and are not translated; each is shown with its translated description from the registering feature.
~~~~

### 20. `C:\dev\project-library-global\shared-features\shared-f-001\specification.md` > 1.5 Every server call

Lines 60 to 60. How a screen asks for the fresh second factor

~~~~
3. A function marked as needing a fresh second factor is refused unless this session's sign-in time is within the last 5 minutes; the screen asks the user to sign in again with password and second factor, then repeats the action (rule 15).
~~~~
