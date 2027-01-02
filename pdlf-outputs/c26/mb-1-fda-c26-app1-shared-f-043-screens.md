---
title: "shared-f-043-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-a0ed6ccf"
type: record
aliases: ["mb-a0ed6ccf"]
---
# shared-f-043 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## KnowledgeForm

Admin and Staff propose drafts; the Preview tab is for Owner and Manager.

### 1. Form

| Item | Value |
|---|---|
| Module path | `knowledge.KnowledgeForm` |
| Purpose | The approved questions, answers and saved replies the AI and the team use |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/knowledge` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `tabs_kind` | `Tabs` | Three views of one subject. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `knowledge.tabs.tooltip` |
| `btn_add` | `Button` (filled) | Filled: “Add” is the main action | — | — | `knowledge.add.button.tooltip` |
| `srch_items` | `SearchBar` | Finds by words. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `knowledge.search.tooltip` |
| `dd_status` | `DropdownMenu` (outlined) | “Status”: one of three states, picked in one field without taking screen space | — | — | `knowledge.status.tooltip` |
| `dg_items` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `lnk_item` | `Link` | Opens an item | — | — | `knowledge.open.tooltip` |
| `dlg_item` | `Dialog`, modal form 480px, headline `knowledge.add.title` for a new item, else `knowledge.editor.title` | A short editor over the list | — | — | — |
| `txt_title` | `TextBox` (outlined) | One line for “Question or title”, with the label and `error` state built in | — | — | `knowledge.question.tooltip` |
| `txt_answer` | `TextArea` (outlined) | “Answer” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `knowledge.answer.tooltip` |
| `txt_category` | `TextBox` (outlined) | One line for “Category”, with the label and `error` state built in | — | — | `knowledge.category.tooltip` |
| `cb_channels` | `Checkbox`, one for each channel; saved replies only | Several may be chosen | — | — | `knowledge.channels.tooltip` |
| `assist_faq` | `components.AssistButton` | Drafts questions from your profile and services | — | — | — |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `btn_approve` | `Button` (outlined) | Outlined: “Approve” ranks below the main action (Owner and Manager) | — | — | `knowledge.approve.button.tooltip` |
| `btn_archive` | `Button` (text) | Text button: “Archive” is a side action, kept quiet (Owner and Manager) | — | — | `knowledge.archive.button.tooltip` |
| `btn_cancel` | `Button` (outlined) | Outlined: closes without doing anything | — | — | `common.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `knowledge.archive.button` | Asks before an item goes out of use; it takes the place of `dlg_item` | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: the main action of the dialog, named for what it does | — | — | `knowledge.archive.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `common.cancel.button.tooltip` |
| `txt_sample` | `TextArea` (outlined) | “A customer question” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `knowledge.sample.tooltip` |
| `btn_preview` | `Button` (outlined) | Outlined: “Show” ranks below the main action on the Preview tab | — | — | `knowledge.preview.button.tooltip` |
| `rp_pack` | `RepeatingPanel` (standard) of `Card` | Profile, services, answers and free times as the AI sees them | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| questions | `faqs` | `question`, `answer`, `category`, `status`, `source` |
| saved replies | `saved_replies` | `title`, `body`, `channels`, `category`, `status`, `use_count` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load, tab, filter | `form_show`, `tabs_kind_change`, `dd_status_change`, `srch_items_change`, `srch_items_search` | `list_faqs`, `list_saved_replies` | The list. The titles found are the search field's `suggestions`, which a phone shows while the field is open |
| Save | `btn_save_click` | `save_faq`, `save_saved_reply` | Saved as draft, or approved for Owner and Manager |
| Approve | `btn_approve_click` | `approve_faq`, `approve_saved_reply` | Approved |
| Ask before archiving | `btn_archive_click` | none | `dlg_confirm` opens |
| Archive | `btn_do_click` | `archive_faq`, `archive_saved_reply` | Archived |
| Keep the item | `btn_do_cancel_click` | none | The first dialog shows again |
| Preview | `btn_preview_click` | `preview_knowledge` | The pack |
| Add an item | `btn_add_click` | none | The dialog opens empty |
| Open an item | `lnk_item_click` | none | The dialog opens with that item |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

Errors of this form:

- On `txt_answer`: `too_long` `knowledge.too_long.error`.
- In a `Snackbar`: `limit_reached` `knowledge.limit.error`; after a save `knowledge.saved.message`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:menu_book` |
| Heading | `knowledge.empty.heading` |
| Body text | `knowledge.empty.body` |
| Primary action | `btn_add` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `knowledge.title` | Knowledge |
| `knowledge.tabs.tooltip` | Choose questions, saved replies or the preview. |
| `knowledge.tab.faqs` | Questions |
| `knowledge.tab.replies` | Saved replies |
| `knowledge.tab.preview` | Preview |
| `knowledge.add.button.tooltip` | Write a new item. |
| `knowledge.add.button` | Add |
| `knowledge.search.tooltip` | Search the list. |
| `knowledge.search` | Search |
| `knowledge.status.tooltip` | Filter by status. |
| `knowledge.status.label` | Status |
| `knowledge.grid.title.column` | Question or title |
| `knowledge.grid.category.column` | Category |
| `knowledge.grid.status.column` | Status |
| `knowledge.grid.used.column` | Used |
| `knowledge.open.tooltip` | Open this item. |
| `knowledge.editor.title` | Edit |
| `knowledge.question.tooltip` | What the item answers. |
| `knowledge.question.label` | Question or title |
| `knowledge.answer.tooltip` | At most 2,000 characters. |
| `knowledge.answer.label` | Answer |
| `knowledge.category.tooltip` | Groups similar items. |
| `knowledge.category.label` | Category |
| `knowledge.channels.tooltip` | Where this reply may be used. |
| `channel.email` | Email |
| `channel.webchat` | Website chat |
| `channel.whatsapp` | WhatsApp |
| `channel.sms` | SMS |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `knowledge.approve.button.tooltip` | Let the AI and team use it. |
| `knowledge.approve.button` | Approve |
| `knowledge.archive.button.tooltip` | Stop using this item. |
| `knowledge.archive.button` | Archive |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `knowledge.sample.tooltip` | See what the AI would know. |
| `knowledge.sample.label` | A customer question |
| `knowledge.preview.button.tooltip` | Show what the AI is given. |
| `knowledge.preview.button` | Show |
| `knowledge.empty.heading` | Nothing here yet |
| `knowledge.empty.body` | Add the questions customers ask most. |
| `knowledge.too_long.error` | Use at most 2,000 characters. |
| `knowledge.limit.error` | The list is full. Archive some items first. |
| `knowledge.saved.message` | Saved. |
| `knowledge.state.draft` | Draft |
| `knowledge.state.approved` | Approved |
| `knowledge.state.archived` | Archived |
| `help.process.faq` | Add questions and answers |
| `help.process.saved_reply` | Write saved replies |
| `knowledge.add.title` | New item |
| `knowledge.archive.body` | Stop using this item? The AI and the team no longer see it. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.faq` | `knowledge_faqs` |
| `help.process.saved_reply` | `knowledge_replies` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-22 | Questions, replies and approval |
