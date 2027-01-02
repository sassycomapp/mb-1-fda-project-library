---
title: "mb-1-fda-c26-app1-wizard-rules-extract"
doc-id: "mb-7fddb786"
updated: "2027-01-02"
type: record
aliases: ["mb-7fddb786"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1, onboarding.WizardForm (f-003): scope.md rules 7 to 11, specification.md 1.2 to 1.4; which wizard steps have fields of their own on the wizard screen, and whether each step has its own help video

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-003\scope.md` > The wizard (f-003.2)

Lines 34 to 38. Rules 7 to 11

~~~~
7. The Owner's first sign-in opens the wizard. Only an Owner uses it.
8. The wizard runs the steps of its product, in the order of the step table in `specification.md`. Each step belongs to the feature named beside it, which holds the step's data and its check.
9. A step is done when its feature's check passes, or skipped where the table allows a skip. Each step saves when it is done; an Owner who leaves returns to the first step not done.
10. Every step has a help video and a tooltip (f-006). The wizard shows its progress throughout and allows going back to any earlier step.
11. A step that sets a Settings value opens that Settings tab, which shows "Return to setup" until the wizard is complete.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 1.2 The wizard (f-003.2)

Lines 25 to 33. Section 1.2, the wizard

~~~~
### 1.2 The wizard (f-003.2)

1. New client creates one `onboarding_steps` row, `state` `open`, for each step of the product in 1.4, and sets `business_profile.onboarding_status` to `in_progress`.
2. While `onboarding_status` is `in_progress`, every Owner sign-in opens the wizard at the first step not `done` or `skipped`. Other team members see a page saying setup is under way.
3. Each step shows its title, a short text, its help video and an action: a form shown in the wizard, or a button that opens the Settings tab with "Return to setup" (rule 11).
4. "Done" calls `complete_step`, which runs the owning feature's check. A check that passes sets the step `done`; one that fails returns the feature's message and the step stays `open`.
5. "Skip" is offered only on a step marked skippable in 1.4; it sets the step `skipped`. A skipped step stays in the progress list and can be completed later.
6. When every required step is `done`, `complete_step` sets `onboarding_status` to `completed` and `onboarding_completed_at`, pushes `onboarding_completed` to Mgmt, in the platform applications starts f-019 `load_ready_made`, f-022 `first_website_text` and f-015 `load_sample_set`, and opens the finish screen of 1.4.
7. After completion, Settings → Setup shows the steps with their states; an Owner may reopen any step that is not fixed (rule 12).
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 1.3 Going live

Lines 35 to 39. Section 1.3, going live

~~~~
### 1.3 Going live

1. While `onboarding_status` is `in_progress`, every public page answers with a holding page in the application's language, and every channel, booking and order entry point refuses the public with "This business is getting ready".
2. A signed-in Owner's own tests go through (for example `mb-1-fda`'s test enquiry).
3. On completion every entry point opens at once.
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 1.4 Steps

Lines 41 to 67. Section 1.4, the whole step table and the finish screen

~~~~
### 1.4 Steps

The order of the table is the order of the wizard. R: required. S: skippable. Empty: the product has no such step.

| Key | Step | Feature | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|---|
| `language` | App language | f-006 | R | R | R | R |
| `business_profile` | Business profile | f-004 | R | R | R | R |
| `tone` | Tone of voice and signature | f-043 | R | | | |
| `services` | Services, "from" prices and qualifying questions | f-043 | R | | | |
| `lead_rules` | Lead rules: qualified, urgent, politely declined | f-048 | R | | | |
| `team` | Team members and their calendars | f-031 | S | | | |
| `channels` | Channel connections | f-018.1, f-044, f-046, f-047 | R | | | |
| `storage` | Storage check | f-008 | R | | | |
| `approval` | Approval policy and the one-to-one pledge | f-049 | R | R | R | R |
| `follow_up` | Follow-up rules | f-021.1 | R | | | |
| `palette` | Brand palette | f-003.3, f-010 | | S | S | S |
| `tax_country` | Tax country and system currency | f-034 | | R | R | R |
| `sells_to` | Who the shop sells to | f-037 | | | | R |
| `legal` | Legal acknowledgement; the Clause Builder is offered, and no policy has to be published | f-026.2 | R | R | R | R |
| `payment_gateway` | Payment gateway | f-003.3, f-032 | | R | R | R |
| `domain` | Email for the client's domain: forwarding or domain mailboxes | f-003.3, f-018.1, f-018.3 | | R | R | R |
| `website_code` | Lead capture line for the client's website | f-020.1 | S | | | |
| `contact_import` | Import existing contacts | f-016 | S | S | S | S |
| `ai_line` | AI key and monthly spending ceiling | f-022.2 | R | | | |

Finish screen: `mb-1-fda` runs a test enquiry through the web form channel end to end and shows the channel status, booking link, first AI draft, the contact created and the follow-up status. The platform applications load the sample business of the client's trade, then open the Dashboard with the sample data banner (f-015 specification 1.2).
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-003\scope.md` > Limits

Lines 61 to 61. Whose the fields of a step are

~~~~
- Each step's own fields, texts and checks belong to the feature named in the step table, not to f-003.
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 6. Text and languages

Lines 146 to 146. Wizard texts and help videos in five languages

~~~~
The registration page, the closed page, the registration emails and the Cloudflare guide videos exist in English, French, German, Spanish and Italian, in the language the visitor chooses. Every wizard text, help video, holding page and finish screen exists in the five languages, in the language chosen in the `language` step. Each step's own texts are its feature's.
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-003\screens.md` > WizardForm

Lines 15 to 15. WizardForm: help video and tooltip of each step, Settings button

~~~~
Each step has its own help video and tooltip, taken from the feature it belongs to. A step that sets a Settings value has a button that opens that tab with "Return to setup". The legal step cannot be changed after it is confirmed.
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-003\screens.md` > 2. Elements

Lines 29 to 41. Elements of the wizard screen, with col_step and btn_open_tab

~~~~
| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `lpi_progress` | `LinearProgressIndicator` | Progress through the steps | — | — | — |
| `rp_steps` | `RepeatingPanel` (standard) of `ListItem` | Every step with its state; an earlier step can be opened | — | — | — |
| `li_step` | `ListItem`, `clickable` | One step with its state; a click opens an earlier step. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `wizard.step.tooltip` |
| `col_step` | `ColumnPanel` (standard) holding the step's own fields, or `btn_open_tab` | Each step belongs to its feature | — | mobile | — |
| `text_step_error` | `Text` with icon `mi:error`, `live` True | Says what the step still needs; hidden until then | body-medium | — | — |
| `text_live` | `Text`, `live` True | Says that the business is live, `wizard.live.message`, at the head of the finish screen | body-large | — | — |
| `btn_open_tab` | `Button` (outlined) | Outlined: “Open settings” ranks below the main action (on a step that sets a Settings value) | — | — | `wizard.open_tab.button.tooltip` |
| `btn_next` | `Button` (filled) | Filled: “Save and continue” is the main action | — | — | `wizard.next.button.tooltip` |
| `btn_back` | `Button` (text) | Text button: “Back” is a side action, kept quiet | — | — | `wizard.back.button.tooltip` |
| `btn_skip` | `Button` (text) | On steps that may be skipped | — | — | `wizard.skip.button.tooltip` |
~~~~

### 9. `C:\dev\project-library-global\shared-features\shared-f-003\screens.md` > 8. Help Videos

Lines 141 to 147. The help video the screen requirement lists

~~~~
### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.setup` | `wizard_overview` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.
~~~~

### 10. `C:\dev\project-library-global\shared-features\shared-f-003\tests.md` > shared-f-003 — Acceptance tests

Lines 29 to 29. Test of rule 10 on each step

~~~~
| f-003-AT-15 | Each step | Open it in each of the five languages | A help video, a tooltip and the progress indicator show, in that language | 10 | LG |
~~~~

### 11. `C:\dev\project-library-global\shared-features\shared-f-006\scope.md` > Help

Lines 43 to 44. Where a page names its help videos; Watch in tooltips

~~~~
11. Each page's processes and the help video of each are named in the page's screen requirements, and every listed video exists in English before the page is released.
14. A tooltip says in one or two plain sentences what the component does. Where its process has a help video, the tooltip also offers Watch, which plays that video in the pop-up over the page, so the user learns exactly where the question arises.
~~~~

### 12. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Mybizz-FDA App 1: screen requirement index

Lines 70 to 70. Index row of onboarding.WizardForm with its help video

~~~~
| 56 | onboarding.WizardForm | 40 | f-003 | [[[default:shared-features/shared-f-003/screens]]](C:/dev/project-library-global/shared-features/shared-f-003/screens.md) | new | wizard_overview | yes |
~~~~

### 13. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Setting up

Lines 19 to 19. UF-02, the Mybizz-FDA wizard flow

~~~~
| UF-02 Set up the business (CF-2) | Owner | Wizard at first sign-in: language, business profile, AI helper, tone, services, lead rules, team and calendars, channels, storage, approval, follow-up, legal, website code, contact import; optional steps can be skipped and resumed (40) | The instance is live |
~~~~

## Conflicts

- `C:\dev\project-library-global\shared-features\shared-f-003\screens.md` > WizardForm and `C:\dev\project-library-global\shared-features\shared-f-003\screens.md` > 8. Help Videos: Line 15 says each step has its own help video; section 8 lists one video, wizard_overview, for the form
- `C:\dev\project-library-global\shared-features\shared-f-003\specification.md` > 1.4 Steps and `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Setting up: The step table puts ai_line last; UF-02 puts the AI helper third

## No source

- A video key for the help video of each wizard step Looked in: f-003 scope, specification, screens, tests; f-006 scope and specification; requirement-index row of onboarding.WizardForm
