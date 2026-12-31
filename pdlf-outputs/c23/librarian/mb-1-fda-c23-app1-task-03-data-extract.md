---
title: "mb-1-fda-c23-app1-task-03-data-extract"
doc-id: "mb-5cab0a53"
updated: "2027-01-01"
type: record
aliases: ["mb-5cab0a53"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 03: the columns VaultForm shows and the access matrix for the form and its functions

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\application-schema.md` > Mybizz-FDA — Application Schema

Lines 76 to 109. vault and vault_codes

~~~~
## `vault`

**Part:** common

**Feature:** f-002

| Column | Type | Notes |
|---|---|---|
| `name` | string | Unique; a registered name (below) |
| `value` | string | Encrypted |
| `feature` | string | The feature that registered the name, e.g. `f-032` |
| `entered_by` | string | `owner` or `instance` |
| `created_at` | datetime |  |
| `updated_at` | datetime | Starts the one-year age of an `owner` entry |
| `updated_by` | link → users | Empty when `entered_by` is `instance` |
| `age_warned_at` | datetime | Last age warning sent; empty when none |

## `vault_codes`

**Part:** common

**Feature:** f-002

| Column | Type | Notes |
|---|---|---|
| `user` | link → users | Unique; an Owner |
| `secret` | string | The authenticator's base32 secret, encrypted |
| `enrolled_at` | datetime |  |
| `last_step` | number | Time step of the last accepted code; a code of that step or earlier is refused |
| `reset_token_hash` | string | SHA-256 of the pending reset link's token; empty when none |
| `reset_expires_at` | datetime | 10 minutes after the reset email |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 78 to 137. Vault functions

~~~~
  vault_status:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: Enrolled or not; locked until; open until
  vault_start_enrolment:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: "\u2014"
    returns: otpauth:// address
  vault_confirm_enrolment:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: code
    returns: "\u2014"
  vault_open:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: code
    returns: "\u2014"
  vault_close:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: "\u2014"
    returns: "\u2014"
  vault_list:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    returns: [name, saved_at, age]
    changes: "\u2014"
  vault_save:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: name, value
    returns: "\u2014"
  vault_delete:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: name
    returns: "\u2014"
  vault_request_code_reset:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: true
    changes: "\u2014"
    returns: "\u2014"
  vault_complete_code_reset:
    module: server_code/server_vault/vault.py
    scope: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
    step_up: false
    changes: token
    returns: "\u2014"
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1485 to 1485. VaultForm

~~~~
  settings.VaultForm: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1537 to 1553. Settings tabs by role

~~~~
settings_tabs:
  business_profile: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  palette: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  hours: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  legal_ack: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  users: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  email: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  channels: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  webchat: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  approval: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  voice: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  ai: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  legal_pages: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
  data: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  plan_billing: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  vault: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
  setup: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}
~~~~
