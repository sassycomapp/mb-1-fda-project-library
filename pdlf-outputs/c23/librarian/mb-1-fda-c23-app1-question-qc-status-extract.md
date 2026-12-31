---
title: "mb-1-fda-c23-app1-question-qc-status-extract"
doc-id: "mb-35b2758a"
updated: "2026-12-31"
type: record
aliases: ["mb-35b2758a"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC inspection, Step 23 task 1, app1: (5) how UsersForm shows a user status, and which forms use status-success or status-pending

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > UsersForm

Lines 213 to 213. UsersForm status colours

~~~~
A row never offers an action the server refuses: none on the signed-in user's own role or status, none that removes the last active Owner, and for a Manager only Admin and Staff rows and roles. An active person's status icon takes `theme:status-success` and an invited person's `theme:status-pending`. “Takes bookings” (`mnu_practitioner`) calls a function of f-031 and is wired with the f-031 ticket that builds it.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 2. Elements

Lines 231 to 232. The grid and the status element

~~~~
| `dg_users` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `text_status` | `Text` with icon | A short state with a word and an icon; `icon_color` carries the status colour, which `Chip` has no property for | body-medium | — | — |
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 2. Elements

Lines 235 to 236. Menu rows that depend on or change status

~~~~
| `mnu_resend` | `MenuItem` | Menu row “Send invitation again” acts on its own row only, only while invited | — | — | `users.row.resend.tooltip` |
| `mnu_status` | `MenuItem` | Menu row “Deactivate” acts on its own row only | — | — | `users.row.status.tooltip` |
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 3. Data

Lines 249 to 251. Status data row

~~~~
| Element | Table | Column |
|---|---|---|
| name, email, role, status | `users` | `full_name`, `email`, `role`, `account_status` |
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 4. Actions

Lines 264 to 264. Status change action

~~~~
| Deactivate or reactivate | `mnu_status_click` | `set_account_status` | Status changes after confirmation |
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 7. Text

Lines 300 to 304. Status column and status words

~~~~
| `users.grid.status.column` | Status |
| `users.grid.last.column` | Last sign-in |
| `users.status.invited` | Invited |
| `users.status.active` | Active |
| `users.status.deactivated` | Deactivated |
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-001\screens.md` > 7. Text

Lines 311 to 313. Deactivate and reactivate text

~~~~
| `users.row.status.tooltip` | Stop or restore this person's sign-in. |
| `users.row.deactivate` | Deactivate |
| `users.row.reactivate` | Reactivate |
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-002\screens.md` > VaultForm

Lines 15 to 15. VaultForm uses both status roles

~~~~
The icon of the "Set" state takes `theme:status-success` and that of "Not set" `theme:status-pending`.
~~~~

### 9. `C:\dev\project-library-global\shared-features\shared-f-031\screens.md` > CalendarForm

Lines 419 to 419. CalendarForm uses both status roles

~~~~
Staff see only their own bookings and no team member choice. The status icon takes `theme:status-pending` for a pending booking and `theme:status-success` for a confirmed or completed one; the status word and icon are always shown.
~~~~

### 10. `C:\dev\project-library-global\shared-features\shared-f-031\screens.md` > BookingForm

Lines 536 to 536. BookingForm uses both status roles

~~~~
Only the actions the status allows are shown. The status icon takes `theme:status-pending` for a pending booking and `theme:status-success` for a confirmed or completed one; the status word and icon are always shown.
~~~~

### 11. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 7. Colour, Roles and Layout

Lines 102 to 108. The fixed status colour roles

~~~~
3. Three status colours are fixed for every Mybizz application, the same in every palette, and used by role name only:

   | Role | Meaning | Value |
   |---|---|---|
   | `status-success` | Success, completed | `#2DB52D` |
   | `status-pending` | Pending, unresolved | `#FF6600` |
   | `status-error` | Failure | the theme's `error` role |
~~~~
