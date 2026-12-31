---
title: "mb-1-fda-c23-app1-task-03-rules-features-extract"
doc-id: "mb-67fde581"
updated: "2027-01-01"
type: record
aliases: ["mb-67fde581"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 03: what f-002 asks of its screen VaultForm, with the fresh second factor

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-002\scope.md` > What the Vault holds

Lines 23 to 26. What the Vault holds

~~~~
1. The Vault holds the client's keys: every credential the Owner enters for the client's own account at an outside service, and the secrets the instance itself receives for those accounts (for example a Stripe webhook signing secret).
2. Credentials Mybizz creates for the instance (the management token, the event push token, the AWS keys for email and the R2 storage keys) are platform credentials. They are held in the instance's settings on the application server, never in the Vault, and the Owner never sees or changes them (decision 25).
3. Every Vault entry has a registered name. A feature that keeps a credential registers its names in `shared-f-002-schema.md`, marked with its feature number. The Vault refuses any other name.
4. A credential is stored nowhere else: never in a settings table, in code, in a document, in a log or in an error message. Every function that saves a settings table refuses a credential field, and every function that returns settings returns `***` for a credential that is set.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-002\scope.md` > Rules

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

### 3. `C:\dev\project-library-global\shared-features\shared-f-002\scope.md` > Limits

Lines 59 to 59. Demo read-only

~~~~
- Demo instances keep the Vault read-only (f-014).
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-002\specification.md` > 1. Behaviour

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

### 5. `C:\dev\project-library-global\shared-features\shared-f-002\specification.md` > 2. Server functions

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

### 6. `C:\dev\project-library-global\shared-features\shared-f-002\specification.md` > 5. Security

Lines 124 to 127. Security

~~~~
- **Role scope:** Owner only for every function in section 2; every function carries f-001's decorator.
- **Fresh second factor:** `vault_open`, enrolment and `vault_request_code_reset` (f-001 rule 15).
- **Audited:** every event of 1.6, with the Owner, address, time and entry name, never a value.
- **Level 3 controls:** the Vault is an administration and payment path (`ts-method.md` section 1): FIDO2 sign-in for every Owner (f-001), a fresh second factor and a single-use authenticator code on every opening, a 5-minute open window, a lock after 5 wrong codes, every event emailed to every Owner and pushed to Mgmt, and encryption with a key held outside the database.
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-002\specification.md` > 6. Text and languages

Lines 140 to 140. Entry names and their translated description

~~~~
Vault entry names are fixed identifiers and are not translated; each is shown with its translated description from the registering feature.
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-001\specification.md` > 1.5 Every server call

Lines 60 to 60. How a screen asks for the fresh second factor

~~~~
3. A function marked as needing a fresh second factor is refused unless this session's sign-in time is within the last 5 minutes; the screen asks the user to sign in again with password and second factor, then repeats the action (rule 15).
~~~~
