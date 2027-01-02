---
title: "mb-1-fda-c23-app1-question-qc-server-pages-extract"
doc-id: "mb-58be0adc"
updated: "2027-01-02"
type: record
aliases: ["mb-58be0adc"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 23 app1: the headings of every screen section in f-020 and f-044 screens.md and the requirement-index lines for their server-served pages

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-020\screens.md` > Page: EnquiryForm

Lines 13 to 23. Section heading and page name of the enquiry page

~~~~
## Page: EnquiryForm

The form is off until a Privacy Policy is published, and shows "Temporarily unavailable" while public pages are closed. There is no marketing consent box: the product sends no marketing (D18).

A server-served page, not an Anvil form: it is built from these requirements as plain HTML, coloured from the saved palette, so it uses native HTML elements in place of theme components.

### 1. Form

| Item | Value |
|---|---|
| Page name | `capture.EnquiryForm` |
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-020\screens.md` > ChannelsTab

Lines 114 to 118. The other screen section of f-020: ChannelsTab

~~~~
## ChannelsTab

### 1. Form

| Item | Value |
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-044\screens.md` > Page: ChatWidgetForm

Lines 13 to 23. Section heading and page name of the chat page

~~~~
## Page: ChatWidgetForm

Window texts follow the browser language when it is one of the five. It meets WCAG 2.2 AA: full keyboard use and new messages announced. The opening greeting is the business's own text.

A server-served page, not an Anvil form: it is built from these requirements as plain HTML, coloured from the saved palette, so it uses native HTML elements in place of theme components.

### 1. Form

| Item | Value |
|---|---|
| Page name | `webchat.ChatWidgetForm` |
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-044\screens.md` > WebchatTab

Lines 150 to 154. The other screen section of f-044: WebchatTab

~~~~
## WebchatTab

### 1. Form

| Item | Value |
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Mybizz-FDA App 1: screen requirement index

Lines 57 to 58. Index rows of the two tabs

~~~~
| 43 | settings.ChannelsTab | 27 | f-020 | [[[default:shared-features/shared-f-020/screens]]](C:/dev/project-library-global/shared-features/shared-f-020/screens.md) | new | settings_channels | yes |
| 44 | settings.WebchatTab | 30 | f-044 | [[[default:shared-features/shared-f-044/screens]]](C:/dev/project-library-global/shared-features/shared-f-044/screens.md) | new | settings_webchat | yes |
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Forms in `client_code` that no ticket names

Lines 77 to 77. The only index line for the server-served pages

~~~~
Server-served pages, which are not forms and have their screen requirements with their feature: the confirm page of a new sign-in email `/_/api/account/confirm-email` (ticket 06, f-001), the enquiry form page `/_/embed/form` (ticket 27, f-020) and the chat page `/_/embed/chat` (tickets 30 and 31, f-044).
~~~~

## No source

- An index table row, or the names capture.EnquiryForm or webchat.ChatWidgetForm, in the requirement index Looked in: grep of the requirement index for f-020, f-044, capture., webchat.
