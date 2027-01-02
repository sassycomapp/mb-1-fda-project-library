---
title: "shared-f-026-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-5d18452e"
type: record
aliases: ["mb-5d18452e"]
---
# shared-f-026 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## PolicyListForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `policies.PolicyListForm` |
| Purpose | The business's policies and their state |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/policies` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `btn_add` | `Button` (filled) | Filled: “New policy” is the main action | — | — | `policies.add.button.tooltip` |
| `rp_policies` | `RepeatingPanel` (standard) of `ListItem` | Name, status and version in one row each | — | — | — |
| `lnk_edit` | `Link` | Opens the editor | — | — | `policies.open.tooltip` |
| `text_state` | `Text` with icon | Draft or published, with a word and icon; `Chip` is a button, and this has no action | body-small | — | — |
| `dlg_new` | `Dialog`, modal form 480px, headline `policies.new.title` | A short choice | — | — | — |
| `dd_kind` | `DropdownMenu` (outlined) | “Policy”: one of the standard kinds, picked in one field without taking screen space | — | — | `policies.new.kind.tooltip` |
| `txt_name` | `TextBox` (outlined) | One line for “Name”, with the label and `error` state built in; shown for “My own policy” only | — | — | `policies.new.name.tooltip` |
| `btn_create` | `Button` (filled) | Filled: “Create” is the main action of the dialog | — | — | `policies.create.button.tooltip` |
| `btn_cancel` | `Button` (outlined) | Outlined: closes without doing anything | — | — | `common.cancel.button.tooltip` |
| `btn_delete` | `Button` (text) | Text button: “Delete” is a side action, kept quiet (drafts only) | — | — | `policies.delete.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `policies.delete.title` | Asks before a draft is deleted | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: “Delete” is the main action of the dialog | — | — | `policies.delete.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| rows | `policies` | `name`, `policy_key`, `slug`, `version`, `is_published`, `published_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `list_policies` | The policies |
| Create | `btn_create_click` | `create_policy` | The editor opens |
| Edit | `lnk_edit_click` | none | `policies.PolicyEditorForm` opens |
| Ask before deleting | `btn_delete_click` | none | `dlg_confirm` opens |
| Delete | `btn_do_click` | `delete_policy` | Removed |
| Keep the draft | `btn_do_cancel_click` | none | The dialog closes and nothing changes |
| Start a policy | `btn_add_click` | none | The dialog opens |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

Errors of this form:

- On `dd_kind`: `exists` `policies.exists.error`. On `txt_name`: `invalid` `policies.name.error`.
- In a `Snackbar`: `published` `policies.published.error`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:policy` |
| Heading | `policies.empty.heading` |
| Body text | `policies.empty.body` |
| Primary action | `btn_add` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `policies.title` | Policies |
| `policies.add.button.tooltip` | Start a new policy. |
| `policies.add.button` | New policy |
| `policies.open.tooltip` | Edit this policy. |
| `policies.open` | Edit |
| `policy.state.draft` | Draft |
| `policy.state.published` | Published |
| `policies.new.title` | New policy |
| `policies.new.kind.tooltip` | A standard policy or your own. |
| `policies.new.kind.label` | Policy |
| `policies.new.name.tooltip` | The name shown to customers. |
| `policies.new.name.label` | Name |
| `policies.create.button.tooltip` | Create the policy. |
| `policies.create.button` | Create |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `policies.delete.button.tooltip` | Remove this draft. |
| `policies.delete.button` | Delete |
| `policy.kind.privacy` | Privacy Policy |
| `policy.kind.terms` | Terms and Conditions |
| `policy.kind.custom` | My own policy |
| `policies.empty.heading` | No policies yet |
| `policies.empty.body` | Publish a Privacy Policy to turn on your web form and chat. |
| `policies.exists.error` | You already have this policy. Open it from the list. |
| `policies.published.error` | Unpublish it first. |
| `help.process.policy_create` | Create a policy |
| `policies.delete.title` | Delete draft |
| `policies.delete.body` | Delete the draft {name}? This cannot be undone. |
| `policies.name.error` | Enter a name. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.policy_create` | `policies_create` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The legal pages |
| UF-02 | The wizard's legal step |

## PolicyEditorForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `policies.PolicyEditorForm` |
| Purpose | Write a policy from clauses and publish it |
| Screen type and width | Editor, 900px |
| Layout | `layouts.AdminLayout` |
| Route | `/policies/{policy_id}` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title: the policy's name | headline-large | — | — |
| `btn_publish` | `Button` (filled) | Filled: “Publish” is the main action | — | — | `policy.publish.button.tooltip` |
| `btn_unpublish` | `Button` (text) | Text button: “Unpublish” is a side action, kept quiet | — | — | `policy.unpublish.button.tooltip` |
| `text_state` | `Text` | Version and publish date | body-small | — | — |
| `rp_clauses` | `RepeatingPanel` (standard) of `Card` | Each clause has a title, text and actions | — | — | — |
| `txt_clause_title` | `TextBox` (outlined) | One line for “Title”, with the label and `error` state built in | — | — | `clause.title.tooltip` |
| `txt_clause_text` | `TextArea` (outlined) | “Text” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `clause.text.tooltip` |
| `sw_active` | `Switch`, `label` `clause.active.label`, beside a `Text` | An on or off setting; the `Text` shows its name and the `label` gives it to screen readers | — | — | `clause.active.tooltip` |
| `ibtn_up` | `IconButton`, `label` `clause.up.button` | Moves a clause up | — | — | `clause.up.tooltip` |
| `ibtn_down` | `IconButton`, `label` `clause.down.button` | Moves a clause down | — | — | `clause.down.tooltip` |
| `btn_save_clause` | `Button` (outlined) | Outlined: “Save clause” ranks below the main action | — | — | `clause.save.button.tooltip` |
| `btn_delete_clause` | `Button` (text) | Text button: “Delete” is a side action, kept quiet (destructive) | — | — | `clause.delete.button.tooltip` |
| `assist_explain` | `components.AssistButton` | Explains the chosen clause in plain words | — | — | — |
| `card_suggested` | `Card` with `CardContentContainer` | Keeps everything about “Suggested clauses” together as one subject | — | — | — |
| `hdg_suggested` | `Heading` | Names the “Suggested clauses” panel, as `Card` has no title of its own | title-medium | — | — |
| `rp_suggested` | `RepeatingPanel` (standard) of `ListItem` | Each suggestion with its title | — | — | — |
| `btn_add_suggested` | `Button` (outlined) | Outlined: “Add” ranks below the main action | — | — | `clause.add_suggested.button.tooltip` |
| `btn_add_own` | `Button` (text) | Text button: “Write my own” is a side action, kept quiet | — | — | `clause.add_own.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline the button text of the action | Confirms publishing and deleting | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: carries out the action and is named for it (`policy.publish.button`, `policy.unpublish.button` or `clause.delete.button`), with that action's tooltip | — | — | `policy.publish.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| state | `policies` | `version`, `published_at`, `is_published` |
| clauses | `policy_clauses` | `title`, `text`, `is_active`, `sort_order` |
| suggestions | `clause_library` | `title`, `text`, `sort_order` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_policy_editor` | Clauses and suggestions |
| Add suggested | `btn_add_suggested_click` | `add_suggested_clause` | Copied, values filled in |
| Save or write own | `btn_save_clause_click`, `btn_add_own_click` | `save_clause` | Saved |
| Include | `sw_active_change` | `set_clause_active` | Saved |
| Move | `ibtn_up_click`, `ibtn_down_click` | `reorder_clauses` | New order |
| Ask first | `btn_delete_clause_click`, `btn_publish_click`, `btn_unpublish_click` | none | `dlg_confirm` opens with the text of the action |
| Delete | `btn_do_click` | `delete_clause` | The clause is removed |
| Publish | `btn_do_click` | `publish_policy` | The new version is public; `policy.published.message` shows |
| Unpublish | `btn_do_click` | `unpublish_policy` | The page is taken down; `policy.unpublished.message` shows |
| Do nothing | `btn_do_cancel_click` | none | The dialog closes and nothing changes |

Errors of this form:

- On `txt_clause_title` or `txt_clause_text`: `invalid` `clause.invalid.error`.
- In a `Snackbar`: `empty_policy` `policy.empty.error`, `storage_failed` `policy.storage.error`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:article` |
| Heading | `clause.empty.heading` |
| Body text | `clause.empty.body` |
| Primary action | `btn_add_own` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `policy.editor.title` | Edit policy |
| `policy.publish.button.tooltip` | Show this text on your public page. |
| `policy.publish.button` | Publish |
| `policy.unpublish.button.tooltip` | Take the public page down. |
| `policy.unpublish.button` | Unpublish |
| `clause.title.tooltip` | The heading of this clause. |
| `clause.title.label` | Title |
| `clause.text.tooltip` | The wording customers read. |
| `clause.text.label` | Text |
| `clause.active.tooltip` | Turn off to leave it out. |
| `clause.active.label` | Include |
| `clause.up.tooltip` | Move up. |
| `clause.up.button` | Move up |
| `clause.down.tooltip` | Move down. |
| `clause.down.button` | Move down |
| `clause.save.button.tooltip` | Save this clause. |
| `clause.save.button` | Save clause |
| `clause.delete.button.tooltip` | Remove this clause. |
| `clause.delete.button` | Delete |
| `clause.suggested.title` | Suggested clauses |
| `clause.add_suggested.button.tooltip` | Copy this clause into your policy. |
| `clause.add_suggested.button` | Add |
| `clause.add_own.button.tooltip` | Add an empty clause. |
| `clause.add_own.button` | Write my own |
| `clause.empty.heading` | No clauses yet |
| `clause.empty.body` | Add a suggested clause or write your own. |
| `policy.empty.error` | Add at least one clause before publishing. |
| `policy.storage.error` | Not published. Try again in a few minutes. |
| `policy.publish.body` | Publish this text? It replaces the public page. |
| `policy.published.message` | Published. |
| `help.process.policy_edit` | Write and publish a policy |
| `policy.unpublish.body` | Take this page down? Your web form and chat stop while no Privacy Policy is published. |
| `policy.unpublished.message` | The page is taken down. |
| `clause.delete.body` | Delete the clause {title}? This cannot be undone. |
| `clause.invalid.error` | Give the clause a title and a text. |
| `common.cancel.button` | Cancel |
| `common.cancel.button.tooltip` | Close without saving. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.policy_edit` | `policies_publish` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The legal pages |
| UF-02 | The wizard's legal step |

## PolicyForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `public_pages.PolicyForm` |
| Purpose | Show one published policy to anyone |
| Screen type and width | Public page, 900px |
| Layout | `layouts.CustomerLayout` |
| Route | `/legal/{slug}` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title: the policy's name; `public.policy.title` until it has loaded | headline-large | — | — |
| `text_version` | `Text` | Version date | body-small | — | — |
| `rt_policy` | `RichText` (standard) | Formatting comes from the content (UI Standards section 3); the theme has no rich text component | — | — | — |
| `btn_home` | `Button` (outlined) | The empty state's action | — | — | `public.policy.book.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| `rt_policy`, `text_version` | `policies` | `published_html`, `published_at`, `name` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_policy_page` | The published text; a policy that is not published or not there shows the empty state |
| Book a time | `btn_home_click` | none | `bookings.PublicBookingForm` opens |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:article` |
| Heading | `public.policy.empty.heading` |
| Body text | `public.policy.empty.body` |
| Primary action | `btn_home` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | all |
| SignedOut | all |

### 7. Text

| Phrase key | English text |
|---|---|
| `public.policy.title` | Policy |
| `public.policy.updated` | Updated {date} |
| `public.policy.book.button.tooltip` | Go to the booking page. |
| `public.policy.book.button` | Book a time |
| `public.policy.empty.heading` | This page is not available |
| `public.policy.empty.body` | The document may have been withdrawn. |
| `help.process.policy_read` | Read our policies |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.policy_read` | `public_policy` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-13 | Read before accepting |

## LegalPagesTab

It lists the same policies as `policies.PolicyListForm` and opens the same editor.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.LegalPagesTab` |
| Purpose | The legal pages inside Settings: status and the way to the editor |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `legal_pages` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `btn_add` | `Button` (filled) | Filled: “New policy” is the main action | — | — | `policies.add.button.tooltip` |
| `rp_policies` | `RepeatingPanel` (standard) of `ListItem` | Name, status and version in one row each | — | — | — |
| `lnk_edit` | `Link` | Opens the editor | — | — | `policies.open.tooltip` |
| `text_state` | `Text` with icon | Draft or published, with a word and icon; `Chip` is a button, and this has no action | body-small | — | — |
| `dlg_new` | `Dialog`, modal form 480px, headline `policies.new.title` | A short choice | — | — | — |
| `dd_kind` | `DropdownMenu` (outlined) | “Policy”: one of the standard kinds, picked in one field without taking screen space | — | — | `policies.new.kind.tooltip` |
| `txt_name` | `TextBox` (outlined) | One line for “Name”, with the label and `error` state built in; shown for “My own policy” only | — | — | `policies.new.name.tooltip` |
| `btn_create` | `Button` (filled) | Filled: “Create” is the main action of the dialog | — | — | `policies.create.button.tooltip` |
| `btn_cancel` | `Button` (outlined) | Outlined: closes without doing anything | — | — | `common.cancel.button.tooltip` |
| `btn_delete` | `Button` (text) | Text button: “Delete” is a side action, kept quiet (drafts only) | — | — | `policies.delete.button.tooltip` |
| `dlg_confirm` | `Dialog`, headline `policies.delete.title` | Asks before a draft is deleted | — | — | — |
| `text_confirm` | `Text` | Says what will happen | body-medium | — | — |
| `btn_do` | `Button` (filled) | Filled: “Delete” is the main action of the dialog | — | — | `policies.delete.button.tooltip` |
| `btn_do_cancel` | `Button` (outlined) | Outlined: closes the dialog and changes nothing | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| rows | `policies` | `name`, `policy_key`, `slug`, `version`, `is_published`, `published_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `list_policies` | The policies |
| Create | `btn_create_click` | `create_policy` | The editor opens |
| Edit | `lnk_edit_click` | none | `policies.PolicyEditorForm` opens |
| Ask before deleting | `btn_delete_click` | none | `dlg_confirm` opens |
| Delete | `btn_do_click` | `delete_policy` | Removed |
| Keep the draft | `btn_do_cancel_click` | none | The dialog closes and nothing changes |
| Start a policy | `btn_add_click` | none | The dialog opens |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

Errors of this form:

- On `dd_kind`: `exists` `policies.exists.error`. On `txt_name`: `invalid` `policies.name.error`.
- In a `Snackbar`: `published` `policies.published.error`.

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:policy` |
| Heading | `policies.empty.heading` |
| Body text | `policies.empty.body` |
| Primary action | `btn_add` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `policies.add.button.tooltip` | Start a new policy. |
| `policies.add.button` | New policy |
| `policies.open.tooltip` | Edit this policy. |
| `policies.open` | Edit |
| `policy.state.draft` | Draft |
| `policy.state.published` | Published |
| `policies.new.title` | New policy |
| `policies.new.kind.tooltip` | A standard policy or your own. |
| `policies.new.kind.label` | Policy |
| `policies.new.name.tooltip` | The name shown to customers. |
| `policies.new.name.label` | Name |
| `policies.create.button.tooltip` | Create the policy. |
| `policies.create.button` | Create |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `policies.delete.button.tooltip` | Remove this draft. |
| `policies.delete.button` | Delete |
| `policy.kind.privacy` | Privacy Policy |
| `policy.kind.terms` | Terms and Conditions |
| `policy.kind.custom` | My own policy |
| `policies.empty.heading` | No policies yet |
| `policies.empty.body` | Publish a Privacy Policy to turn on your web form and chat. |
| `policies.exists.error` | You already have this policy. Open it from the list. |
| `policies.published.error` | Unpublish it first. |
| `help.process.policy_create` | Create a policy |
| `policies.delete.title` | Delete draft |
| `policies.delete.body` | Delete the draft {name}? This cannot be undone. |
| `policies.name.error` | Enter a name. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.policy_create` | `policies_create` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The legal pages |
| UF-02 | The wizard's legal step |

## LegalAckTab

The acknowledgement itself is given in the setup wizard.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.LegalAckTab` |
| Purpose | The Owner's recorded acknowledgement of legal responsibility, read-only |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `legal_ack` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `li_legal` | `ListItem` | The policy acknowledgement and its date | — | — | — |
| `li_data` | `ListItem` | The data statement and its date | — | — | — |
| `text_statement` | `Text` | What was acknowledged | body-medium | — | — |
| `btn_setup` | `Button` (outlined) | The empty state's action | — | — | `ack.setup.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| both rows | `business_profile` | `legal_ack_accepted`, `legal_ack_accepted_at`, `data_governance_ack_accepted`, `data_governance_ack_accepted_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_legal_acknowledgement` | The record |
| Go to setup | `btn_setup_click` | none | `onboarding.WizardForm` opens |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:verified_user` |
| Heading | `ack.empty.heading` |
| Body text | `ack.empty.body` |
| Primary action | `btn_setup` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | none |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `ack.legal` | Responsibility for policies acknowledged |
| `ack.data` | Data statement acknowledged |
| `ack.statement.body` | Your business is responsible for its own policies and legal duties. Mybizz holds only what it needs to run your account; your business's data stays in your own system. |
| `ack.setup.button.tooltip` | Finish the legal step. |
| `ack.setup.button` | Go to setup |
| `ack.empty.heading` | Not acknowledged yet |
| `ack.empty.body` | The setup steps include this. |
| `help.process.legal_ack` | What you acknowledged |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.legal_ack` | `settings_legal_ack` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-02 | Shows what setup recorded |
