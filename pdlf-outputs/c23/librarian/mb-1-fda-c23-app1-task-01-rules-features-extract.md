---
title: "mb-1-fda-c23-app1-task-01-rules-features-extract"
doc-id: "mb-5e8ba7b4"
updated: "2026-12-31"
type: record
aliases: ["mb-5e8ba7b4"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 01: the rules and behaviour of f-010 and f-006

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-010\scope.md` > shared-f-010 — Scope

Lines 19 to 34. f-010 rules: palettes, mode, contrast, status, selector

~~~~
## Rules

1. Every screen is built with `m3-custom-theme` (package `m3`) only. Every colour, type size, spacing, shape, elevation and motion value comes from the theme; no form holds its own; the type family is Roboto ([[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md); [[[default:adr-global/adr-ui-customization-approach]]](C:/dev/project-library-global/adr-global/adr-ui-customization-approach.md)).
2. The palettes are the theme's eight: `default`, `professional_blue`, `warm_coral`, `calm_teal`, `sophisticated_purple`, `sky_blue`, `forest_green`, `desert_rose`. Each is a complete Material 3 colour scheme in light and dark; every colour value lives in the theme.
3. In a client instance, the application shows the client's palette (`business_profile.palette`, f-004), `professional_blue` until the client chooses. The Owner chooses it in the setup wizard's `palette` step (f-003) where the product has one, and the Owner or a Manager changes it on the Settings Brand palette tab (f-004) at any time.
4. The palette applies to every screen of the instance: the admin area, the public website, the customer portal, and the web form and webchat placed on the client's own website.
5. Light or dark mode follows the device on every screen; there is no user setting ([[[default:shared-features/shared-f-010/decisions/adr-dark-mode]]](C:/dev/project-library-global/shared-features/shared-f-010/decisions/adr-dark-mode.md)).
6. Every text and control colour pair reaches WCAG 2.2 AA contrast in light and dark mode in every palette (test DC-12).
7. The three status colours are fixed in every palette (spec-ui-standards section 7), and a status is always shown with its word as well as its colour.
8. The palette selector shows, for each palette, its swatch, a filled and an outlined button, a card, a heading and a link, and the kind of business it suits; choosing a palette previews it across the screen before it is saved.
9. The admin area (compact) and the public website (generous) are two uses of the one design system, through the theme's own components and settings, never through CSS of their own.

## Limits

- The theme itself, its tokens and its palettes' colour values are `m3-custom-theme`'s.
- The public website's header style is f-027's; a page layout that one feature describes is that feature's own; the `layouts` package is otherwise f-010's.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-010\specification.md` > shared-f-010 — Specification

Lines 13 to 45. f-010 behaviour and server functions

~~~~
## 1. Behaviour

### 1.1 The palettes

| Palette | Suits | Effect |
|---|---|---|
| Professional Blue (the starting palette) | Consultants, clinics, therapists | Trust, professionalism, stability |
| Warm Coral | Salons, spas, lifestyle, beauty | Warmth, creativity, approachability |
| Calm Teal | Fitness, wellness, physiotherapy, health services | Health, balance, growth |
| Sophisticated Purple | Executive coaching, premium consulting, high-end services | Premium, refined, exclusive |
| Sky Blue | IT support, online tutors, digital and remote services | Fresh, open, modern |
| Forest Green | Gardeners, trades, outdoor and sustainability services, financial advisers | Growth, nature, dependability |
| Desert Rose | Aestheticians, make-up artists, photographers, event planners | Elegant, warm, personal |
| Default | Businesses that want the plain Material 3 look | Neutral, standard |

### 1.2 Applying the palette and mode

1. The startup form of every layout calls `m3x_theming.apply_saved()` first, so the browser's last palette shows at once with no flash; then `m3x_theming.set_palette(palette)` with the value from `get_palette`, and `m3x_theming.set_mode("system")`, which applies the palette's dark scheme whenever the device prefers dark and switches when the device setting changes.
2. The web form and webchat embeds receive the palette with their configuration and apply it the same way.

### 1.3 Choosing a palette

1. The selector (the setup step where the product has one, and the Settings tab) shows the cards of rule 8; picking one calls `m3x_theming.set_palette` on the page as a preview.
2. Save calls `set_palette`, which stores `business_profile.palette` and `palette_updated_at`; the user's screens already show it; other users see it at their next page load.
3. Cancel restores the saved palette.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_palette` | Anyone, before or after sign-in | — | The instance's palette | — |
| `set_palette` | Owner, Manager | `palette` | — | `not_allowed`, `unknown_palette`, `demo_read_only` |

~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-010\specification.md` > shared-f-010 — Specification

Lines 57 to 72. f-010 security, text and tone

~~~~
## 5. Security

- **Role scope:** as section 2.
- **Input:** only the eight palette names are accepted.
- **Audited:** a palette change.

## 6. Text and languages

The palette names, the business fits and every label of the selector exist in English, French, German, Spanish and Italian, in the user's language (f-006).

## 7. Tone of text on shared screens

Clear, calm and practical. Short, plain sentences say what happened and what to do next. Friendly, never chatty. No technical jargon, no exaggeration, no pushing.

This is the tone of the English phrase texts on the screens shared by every Mybizz product.

~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-006\scope.md` > shared-f-006 — Scope

Lines 26 to 57. f-006 rules: languages, help, tooltips, ease of use, limits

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

## Limits

- The Help button, support tickets and feedback belong to f-007.
- The language of AI replies to a customer belongs to f-048.
- Producing the help videos is Mybizz's film work, outside the applications.

~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-006\specification.md` > shared-f-006 — Specification

Lines 13 to 57. f-006 behaviour and server functions

~~~~
## 1. Behaviour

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

### 1.2 Changing a language

1. A user changes their language in their own account (`update_my_account`, f-001); the application reloads in that language.
2. The Owner or a Manager changes the business language on the Business profile tab (f-004) with `set_app_language`; the public website and every later document and email use it. Users keep their own language.
3. Both accept only an offered language (`get_offered_languages`).

### 1.3 Tooltips

1. Each actionable component carries its tooltip as a phrase key in the Designer.
2. The layout forms read `users.tooltips_on` once at sign-in; the switch calls `update_my_account` and shows or hides every tooltip at once, without a reload.
3. Where a component's process has a help video, the tooltip also offers "Watch" (rule 9).

### 1.4 Help video menu and pop-up

1. The help catalogue (`shared/help/catalogue.py` in App 2) lists, for each page, its processes: the process's phrase key and its video key.
2. The menu lists the current page's processes; its switch lists every page's.
3. The pop-up plays `https://media.mybizz.live/help/{language}/{video_key}.mp4` in f-006's own player, a plain HTML5 `video` element with a `track` for subtitles. Where that file does not exist, it plays the `en` file with `https://media.mybizz.live/help/subtitles/{language}/{video_key}.vtt`.
4. The bucket is Mybizz's own Cloudflare R2 bucket, public for reading only; no cookie-setting Cloudflare feature is enabled on `media.mybizz.live`.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_offered_languages` | Anyone, before or after sign-in | — | The offered language codes with their names | — |
| `set_app_language` | Owner, Manager | `language` | — | `not_allowed`, `language_not_offered`, `demo_read_only` |

`update_my_account` (f-001) saves `language` and `tooltips_on`, accepting only an offered language.

~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-010\decisions\adr-dark-mode.md` > Dark Mode

Lines 19 to 29. Light and dark follow the device

~~~~
## Decision

**Every Mybizz application supports dark mode from its first release.** Dark mode comes from the palettes of `m3-custom-theme`. A form holds no colour scheme, colour value or media query of its own.

## Consequences

- Every colour in a form comes from the theme's colour roles, as [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) sets out.
- The test suite's form scan rejects a colour value written in a form template.
- An application's choice of palette is recorded in its own design documentation; the light and dark values belong to the theme.
- Every form is checked in light and dark mode before its feature is signed off.

~~~~
