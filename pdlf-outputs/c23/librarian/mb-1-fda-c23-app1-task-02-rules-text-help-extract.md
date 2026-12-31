---
title: "mb-1-fda-c23-app1-task-02-rules-text-help-extract"
doc-id: "mb-50eb702a"
updated: "2027-01-01"
type: record
aliases: ["mb-50eb702a"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 02: the rules of language, phrase keys, tone, help and ways back on the signed-out screens

## Passages

### 1. `C:\dev\project-library-global\specifications-global\spec-translation.md` > Translation

Lines 31 to 45. What is translated, phrase keys

~~~~

| Translated | Not translated |
|---|---|
| Every fixed screen text: headings, labels, buttons, menus, placeholders, tooltips, empty states, messages, errors, alerts | The client's own content: services, products, blog posts, pages, email templates the client writes |
| The public website's fixed text | Names and data entered by people |
| System emails, invoice and quote PDFs, customer statements | |
| Sample data | |
| Help videos (one version per language) | |

## 3. Phrase keys

- Every fixed text has a phrase key: lowercase words joined by dots, from general to particular, for example `booking.confirm.button`, `invoice.status.overdue`.
- A key names its place and purpose, never its English wording, so the English can change without breaking any other language.
- One key per meaning. The same English word with two meanings has two keys.

~~~~

### 2. `C:\dev\project-library-global\specifications-global\spec-translation.md` > 5. Screens

Lines 70 to 75. Room for longer languages

~~~~
## 5. Screens

- The Designer holds the phrase key as each component's visible text (text, placeholder, tooltip, title, items). It never holds words.
- Each form's `__init__` calls `translate_form(self)` after `self.init_components(**properties)`. `translate_form` walks every component of the form and replaces each phrase key with its text. Text set later in code uses `t()`.
- Server functions never return finished text for display. They return a phrase key and its values (`{"message": "booking.slot_taken", "values": {...}}`), and the browser calls `t()`.
- Layouts allow for text up to 40% longer than English: buttons and labels wrap or grow, never cut text off. Layouts are checked in German, the longest of the five.
~~~~

### 3. `C:\dev\project-library-global\specifications-global\spec-translation.md` > 7. Anvil's own screens and emails

Lines 82 to 86. Own sign-in screens; what Anvil shows in its own language

~~~~
## 7. Anvil's own screens and emails

- Anvil's built-in sign-in, sign-up and two-factor forms are English only. Every application builds its own sign-in, set-password, two-factor enrolment and two-factor login screens with Anvil's code functions (`anvil.users.login_with_email`, `anvil.users.mfa`), translated like every other screen.
- Anvil's two-factor reset page and the browser's security-key prompt are shown by Anvil and the browser in their own language.
- Anvil's Users service emails (password reset, email confirmation, two-factor reset) have one template per app, set in the editor. Each template holds all five languages, English first, in App 3, so every clone carries them and a language change needs no edit.
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-006\specification.md` > 1.1 Which language is used

Lines 15 to 28. Which language shows before sign-in

~~~~
### 1.1 Which language is used

| Text | Language |
|---|---|
| Screens of a signed-in user | `users.language` |
| Sign-in, set-password and second-factor screens before sign-in | The browser's language when offered, otherwise the business language |
| Emails to a user | `users.language`, or the business language where the user has none yet (f-001) |
| Public website, documents, sample data, emails to people without an account | `business_profile.app_language` |
| Help videos | The language of the screen that opens them |
| WhatsUp's spoken answers (f-023) | `users.language`, in the default Polly voice of that language, or the client's chosen voice where it is the business language |
| Webchat voice answers to a visitor (f-045) | The language of the reply (`messages.language`, f-048): the client's chosen voice when it is the business language, otherwise that language's default voice |
| Stripe Checkout | The language of the screen that opens it, as its `locale` (spec-translation section 8) |

A language that is no longer offered falls back to the business language, then to English.
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-006\scope.md` > Rules

Lines 36 to 50. Help videos, tooltips, Watch, way back, longer text

~~~~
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

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\DESIGN.md` > Choices

Lines 35 to 35. Logo and imagery, cited by f-001-12

~~~~
| Logo and imagery | The business's own logo, uploaded to its business profile (f-004). The application holds no imagery file of its own |
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\DESIGN.md` > Tone of text

Lines 40 to 44. Tone of text

~~~~
## Tone of text

Clear, calm and practical. Short, plain sentences say what happened and what to do next. Friendly, never chatty. No technical jargon, no exaggeration, no pushing.

This is the tone of the English phrase texts, on the screens shared by every Mybizz product and on the screens of Mybizz-FDA.
~~~~
