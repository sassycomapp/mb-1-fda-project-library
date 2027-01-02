---
title: "mb-1-fda-c26-app1-chat-reply-vault-subject-extract"
doc-id: "mb-144c8b29"
updated: "2027-01-02"
type: record
aliases: ["mb-144c8b29"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- The text on reply_in_chat and the screen a team member replies from in a website chat (shared-f-044, shared-f-048), what vault_list returns for an entry feature (shared-f-002) and what find_subject returns (shared-f-009)

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-044\scope.md` > Rules

Lines 29 to 29. Where a team member replies in a website chat

~~~~
7. A team member can reply in the chat from the inbox. Once a team member has replied, nothing in that conversation is sent without a team member's approval.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-044\specification.md` > 1.3 Contact details and follow-up (f-044.3)

Lines 44 to 44. The team reply in a chat conversation

~~~~
3. The team sees the conversation in the inbox (f-048) with the session's origin and language. A team member's reply is stored as an outbound message of the session and shown in the chat; from then on `webchat_sessions.team_replied_at` is set and f-049 sends nothing in that session without approval.
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-044\specification.md` > 2. Server functions

Lines 49 to 52. Server function reply_in_chat

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `save_webchat_settings` | Owner, Manager | Settings | Settings | `invalid_setting` |
| `reply_in_chat` | Team members | Session, text | Message | `session_closed` |
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-044\specification.md` > 3. Data flow

Lines 59 to 62. Data flow rows that name reply_in_chat

~~~~
| Data | Read | Written |
|---|---|---|
| `webchat_sessions` | The endpoints, the inbox | `start`, `send`, `details`, `reply_in_chat`, the purge task |
| `messages` (f-048) | `poll`, the inbox | f-048, f-049, `reply_in_chat` |
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-002\specification.md` > 1.5 Entries

Lines 51 to 51. What vault_list returns

~~~~
1. `vault_list` returns the registered names, each with its state: set or empty, feature, `entered_by`, `updated_at`, `updated_by`. Values are never returned.
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-002\specification.md` > 2. Server functions

Lines 77 to 78. Header of the function table

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-002\specification.md` > 2. Server functions

Lines 84 to 84. vault_list row

~~~~
| `vault_list` | Owner, Vault open | — | The entries of 1.5 | `not_allowed`, `vault_closed` |
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-009\specification.md` > 1.3 Data requests

Lines 28 to 28. What find_subject gathers and shows

~~~~
2. The Owner records a request (`record_data_request`); `find_subject` gathers the person's rows from every registration into `subject_rows` and shows them.
~~~~

### 9. `C:\dev\project-library-global\shared-features\shared-f-009\specification.md` > 2. Server functions

Lines 37 to 38. Header of the function table

~~~~
| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
~~~~

### 10. `C:\dev\project-library-global\shared-features\shared-f-009\specification.md` > 2. Server functions

Lines 41 to 41. find_subject row

~~~~
| `find_subject` | Owner | `request` | The person's rows, per table | `not_allowed` |
~~~~

## No source

- A screens.md passage of shared-f-044 or shared-f-048 that names reply_in_chat, or that names the screen for replying in a website chat Looked in: grep reply_in_chat in shared-f-044 and shared-f-048; grep reply, inbox and chat in their scope, specification and screens
