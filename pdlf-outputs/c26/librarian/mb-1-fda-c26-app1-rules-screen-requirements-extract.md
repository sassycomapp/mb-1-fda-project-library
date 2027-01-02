---
title: "mb-1-fda-c26-app1-rules-screen-requirements-extract"
doc-id: "mb-3ffc7cdb"
updated: "2027-01-02"
type: record
aliases: ["mb-3ffc7cdb"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: the model of a screens.md, which forms are written, the screen rules of Step 22, languages, help and tooltips, and the design system of Mybizz-FDA

## Passages

### 1. `C:\dev\project-library-global\docs-standard-global\docstd-screens-model.md` > Screens Model — Standard

Lines 9 to 87. The model UI Standards 14.1 names

~~~~
# Screens Model — Standard

The model of a feature's `screens.md`, the screen requirements of the feature's forms ([[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md), section 10; [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md), section 14.1). Copy the part below the line into the feature folder as `screens.md`, give it the feature's title, and repeat the form section once for every form the feature owns.

---

```markdown
---
title: "{feature-folder}-screens"
status: draft
updated: "YYYY-MM-DD"
---
# {feature-folder} — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## (FORM-NAME)

### 1. Form

| Item | Value |
|---|---|
| Module path | `(package path).(FORM-NAME)` |
| Purpose | |
| Screen type and width | |
| Layout | |
| Route | |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|

### 3. Data

| Element | Table | Column |
|---|---|---|

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|

### 5. Empty State

| Part | Content |
|---|---|
| Icon | |
| Heading | |
| Body text | |
| Primary action | |

### 6. Access

| Role | Scope |
|---|---|
| Owner | |
| Manager | |
| Admin | |
| Staff | |
| Customer | |
| SignedOut | |

### 7. Text

| Phrase key | English text |
|---|---|

### 8. Help Videos

| Process | Help video |
|---|---|

### 9. User Flows

| Flow | Part this form plays |
|---|---|
```

~~~~

### 2. `C:\pdlf\app-factory\phase-c-design-and-plan\c22-config.md` > Step 22 — Screen Requirements: Configuration

Lines 49 to 85. Which forms are written, screen rules, component choice

~~~~
## Which forms are written

| The form | What Step 22 does | State in the index |
|---|---|---|
| Has no screen requirement, or only an unapproved one | Writes it in the `screens.md` of the feature that owns the form | `new` |
| Shared, approved in the shared `screens.md`, and fits this product | Reuses it as it is: adds it to the requirement index and the access matrix, and writes nothing else | `reused` |
| Shared, but this product needs it differently | Writes the difference in the `screens.md` of the product's adaptation folder `{slug}-f-nnn-a\`; the shared file is not touched | `new` |
| Approved, and this run changes what it holds | Changes that form's section only. A change to a shared screen is a global change: the receipt lists the applications the feature register gives the feature that are already built | `changed` |
| Approved in the product's own `screens.md`, and unchanged | Adds it to the index and the access matrix | `reused` |

A `screens.md` that gains or changes a form is `status: draft` until Step 26 approves it. Only forms with state `new` or `changed` go to Steps 23 and 26. A page the server serves is not a form: the index names it under its table, with its address, ticket, feature and state, and a `new` or `changed` page goes to Steps 23 and 26 with its feature.

## Rules for the screens

| Item | Rule |
|---|---|
| Layout | Every page form sits on a layout form of the `layouts` package |
| Tables and columns | As `application-schema.md` names them |
| Event handlers | `<component name>_<event>`, with the component prefix from the nomenclature |
| One owner | Each form belongs to exactly one feature; the forms of a ticket are written together, in the tickets' build order |
| Theme reading | Sections 6 and 7 of `usage-guide.md`, which name every component, are supplied to every task that chooses or places components; so are the entries in `base-inventory.md` of the components it uses. A component's own file is supplied when that component is chosen or compared |
| Access matrix after `concept-locked` | Entries for the forms, server functions and settings tabs the tickets and their feature folders name may still be added |

## For Mgmt

| Item | For Mgmt |
|---|---|
| Roles | Owner and Staff only, and SignedOut. Every other role has the scope `none` |
| App language | English only, help videos included. Texts still use phrase keys |

## Component choice

| Element served by | Rule |
|---|---|
| A theme component that fits the element's purpose | The theme component that serves it best, with the reason it serves better than the other candidates |
| No theme component | An Anvil standard component in `approved_components`, with the reason no theme component serves |
| Neither | Stop and ask David; never a banned or unlisted component |
~~~~

### 3. `C:\pdlf\app-factory\phase-c-design-and-plan\c22-reference.md` > 3. The screen requirements

Lines 22 to 38. How each section is written

~~~~
## 3. The screen requirements

Work one feature at a time, marking each finished form `Written` in the index ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Long Steps and Resuming). For each feature, first read its `scope.md`, `specification.md`, `tests.md` and `screens.md`, with its adaptation.

5. For each form with state `new` or `changed`, write its screen requirement from the model `docstd-screens-model`, as the form's section in the `screens.md` that holds it, with the file's `status: draft`:
   1. Section 1: module path, purpose, screen type and width from the UI standards section 7, layout form, route.
   2. Section 2: every element, with the component chosen by the component choice rule, the reason it serves better than the other candidates, its role, its `wrap_on` and its tooltip phrase key. Use only properties, events and values the theme's documentation gives.
   3. Section 3: the table and column each element shows.
   4. Section 4: every action, with its event handler, the server function its ticket names and the result.
   5. Section 5: the empty state's four parts.
   6. Section 6: the scope of every role of the access matrix.
   7. Section 7: every phrase key with its English text, in the tone `DESIGN.md` sets.
   8. Section 8: every process on the form and its help video.
   9. Section 9: every user flow the form takes part in.
6. Where the documents do not settle a point, ask David, with your recommended answer. Never guess a component, property, column or function.
7. Add to `access-matrix.yaml`, in the form the matrix already has, every entry it lacks: each form, reused ones included, keyed by module path, with the scopes of its section 6; each server function and each settings tab the tickets and their feature folders name, with the scopes and fields the specification gives.
8. In the index, give each form the names of its help videos.
~~~~

### 4. `C:\dev\project-library-global\specifications-global\spec-translation.md` > 1. Languages

Lines 15 to 28. The five languages

~~~~
## 1. Languages

| Code | Language | Variant | Gateway locale |
|---|---|---|---|
| `en` | English | United Kingdom | `en-GB` / `en_GB` |
| `fr` | French | France | `fr` / `fr_FR` |
| `es` | Spanish | Spain | `es` / `es_ES` |
| `de` | German | Germany | `de` / `de_DE` |
| `it` | Italian | Italy | `it` / `it_IT` |

- The business language (`business_profile.app_language`) sets the public website, documents, sample data and emails to people without an account; each user's screens, emails and help videos follow that user's own language (`users.language`). The chat window's own texts follow the visitor's browser language where it is offered (f-044 rule 3). Which language each text uses is in [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) and its specification section 1.1 (decision 26).
- English is the source language. A language is offered only when every phrase key exists in it.
- No right-to-left language is offered.
- Gateway locale: Stripe takes the first form.
~~~~

### 5. `C:\dev\project-library-global\specifications-global\spec-translation.md` > 3. Phrase keys

Lines 40 to 44. Form of a phrase key

~~~~
## 3. Phrase keys

- Every fixed text has a phrase key: lowercase words joined by dots, from general to particular, for example `booking.confirm.button`, `invoice.status.overdue`.
- A key names its place and purpose, never its English wording, so the English can change without breaking any other language.
- One key per meaning. The same English word with two meanings has two keys.
~~~~

### 6. `C:\dev\project-library-global\specifications-global\spec-translation.md` > 5. Screens

Lines 70 to 75. Screen rules for languages

~~~~
## 5. Screens

- The Designer holds the phrase key as each component's visible text (text, placeholder, tooltip, title, items). It never holds words.
- Each form's `__init__` calls `translate_form(self)` after `self.init_components(**properties)`. `translate_form` walks every component of the form and replaces each phrase key with its text. Text set later in code uses `t()`.
- Server functions never return finished text for display. They return a phrase key and its values (`{"message": "booking.slot_taken", "values": {...}}`), and the browser calls `t()`.
- Layouts allow for text up to 40% longer than English: buttons and labels wrap or grow, never cut text off. Layouts are checked in German, the longest of the five.
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-006\scope.md` > Rules

Lines 26 to 50. Languages, help, tooltips, ease of use

~~~~
## Rules

### Languages

1. The languages are English, French, German, Spanish (Spain) and Italian, as [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) section 1 sets them out. No other language is offered.
2. The business language (`business_profile.app_language`) is chosen in the setup wizard's `language` step (f-003) and changed on the Settings Business profile tab (f-004). It sets the language of the public website, invoices, quotes, statements and other documents, sample data, and emails to people without an account.
3. Each user reads the application in their own language (`users.language`, f-001; decision 26). A team member starts in the business language; a Customer who registers starts in the browser's language when that language is offered, otherwise in the business language. The user changes it in their own account. Screens, emails to that user, help videos and WhatsUp's spoken answers (f-023) follow it. Webchat voice (f-045) speaks each reply in the language the reply is written in (f-048). The client's chosen voice (`natural_voice_name`, f-045) speaks the business language; every other language uses one default Amazon Polly neural voice of that language, named in f-023's specification.
4. A language is offered only when every phrase key exists in it and the tests of spec-translation section 11 pass.
5. Every fixed text is a phrase key, translated as spec-translation sections 3 to 7 set out; server functions return phrase keys with their values, never finished text. The client's own content is not translated.

### Help

6. Pages show the always-available controls of [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) section 12: the help video menu on every page, the tooltips switch for every signed-in user, and the dashboard link for team members only.
7. Every actionable component has a tooltip, which shows while the user's tooltips switch (`users.tooltips_on`, f-001) is on. The switch is on for a new user.
8. The help video menu lists the help video of every process on the page, with a switch to list every help video of the application.
9. A help video plays in a pop-up, f-006's own plain HTML5 video player with a subtitle track, in the user's language. Where that language's version does not yet exist, the English version plays with subtitles in the user's language.
10. Help videos are Mybizz's own, held once per language in Mybizz's media bucket at `media.mybizz.live` and played as direct video files; they set no cookies. Every instance plays the same files, so a new or corrected video reaches every client at once.
11. Each page's processes and the help video of each are named in the page's screen requirements, and every listed video exists in English before the page is released.
14. A tooltip says in one or two plain sentences what the component does. Where its process has a help video, the tooltip also offers Watch, which plays that video in the pop-up over the page, so the user learns exactly where the question arises.
15. Team members and Customers each have their own tooltips switch. It changes nothing for any other user.

### Ease of use

12. Every workflow follows the natural order of the task, and no page leaves a user without guidance or a way back.
13. Layouts allow text up to 40% longer than English and are checked in German, the longest of the five.
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\DESIGN.md` > Mybizz-FDA — DESIGN

Lines 8 to 49. Design system of the application

~~~~
# Mybizz-FDA — DESIGN

The design system of Mybizz-FDA. It is built on **`m3-custom-theme`** (package `m3`), the Material 3 theme built on Anvil's Material 3 theme, and applies to every Mybizz-FDA screen.

## The law of this document

1. **Nothing departs from `m3-custom-theme`.** The theme rules appearance: colours, fonts, spacing, shapes, elevation, state layers, motion and its own components.
2. **This document records choices, never values.** Every value lives in the theme, exposed as design tokens and colour and type roles.
3. Every form meets [[[default:specifications-global/spec-ui-standards|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md).
4. Every element uses the theme component that serves it best, chosen from the whole inventory (UI Standards section 3).
5. Not used: `Label`, `HtmlTemplate`, `HtmlPanel`, Anvil Extras, and any component outside the theme and the application's `approved_components`.
6. Where a technical fact here differs from `mb-1-fda-architecture-reference.md`, the architecture reference is correct.

## What a person remembers

Nothing waits unnoticed: what needs the team is on the first screen, one click from done.

## Choices

| Choice | Mybizz-FDA |
|---|---|
| Design system | Material Design 3 through `m3-custom-theme` |
| Typography | Roboto throughout |
| Starting palette | `professional_blue`, until the business chooses another of the theme's eight |
| Starting mode | `system`: light or dark as the device is set |
| User choice | The Owner or a Manager chooses the palette for the whole business; no user chooses a mode |
| Menu style | `standard` |
| Motion scheme | `standard` |
| Logo and imagery | The business's own logo, uploaded to its business profile (f-004). The application holds no imagery file of its own |
| Tone of text | As below |

Palette and mode follow [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) rules 3, 4 and 5.

## Tone of text

Clear, calm and practical. Short, plain sentences say what happened and what to do next. Friendly, never chatty. No technical jargon, no exaggeration, no pushing.

This is the tone of the English phrase texts, on the screens shared by every Mybizz product and on the screens of Mybizz-FDA.

## Status colours

The success and pending colours are an added signal only. The status word and an icon are always written beside them, and the word and every control take the theme's text and control colour roles.
~~~~
