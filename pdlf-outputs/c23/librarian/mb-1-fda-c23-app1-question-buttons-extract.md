---
title: "mb-1-fda-c23-app1-question-buttons-extract"
doc-id: "mb-7f72af4f"
updated: "2026-12-30"
type: record
aliases: ["mb-7f72af4f"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- What are the rules for the size and number of buttons on a screen, and for the text of a button?

## Passages

### 1. [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) > 8. Controls and Text Styles

Lines 133 to 133. Number of filled buttons and which appearance

~~~~
1. A screen has at most one filled button, for its primary action. Secondary actions use outlined buttons; low-emphasis actions use text buttons.
~~~~

### 2. [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) > 13. Accessibility

Lines 184 to 184. Minimum touch size and spacing

~~~~
8. Every touch target is at least 44 by 44 pixels, with at least 8 pixels between neighbouring targets.
~~~~

### 3. C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\Button.md > 2. Anatomy (M3 specification)

Lines 11 to 17. The sizes the theme offers, with heights

~~~~
| Size | Height | Padding at each side | Icon | Icon to label | Square corner | Pressed corner | Outline | Label |
|---|---|---|---|---|---|---|---|---|
| xsmall | 32 px | 16 px | 20 px | 8 px | 12 px | 8 px | 1 px | Label large |
| small | 40 px | 16 px | 20 px | 8 px | 12 px | 8 px | 1 px | Label large |
| medium | 56 px | 24 px | 24 px | 8 px | 16 px | 12 px | 1 px | Title medium |
| large | 96 px | 48 px | 32 px | 12 px | 28 px | 16 px | 2 px | Headline small |
| xlarge | 136 px | 64 px | 40 px | 16 px | 28 px | 16 px | 3 px | Headline large |
~~~~

### 4. C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\Button.md > 4. API (added properties)

Lines 36 to 36. Default size

~~~~
| `size` | enum | `'standard'` | `standard` (the base button), `xsmall`, `small`, `medium`, `large` or `xlarge`. |
~~~~

### 5. [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) > 6. Text

Lines 94 to 96. Button text is a phrase key with English text

~~~~
1. Every visible text in a form template is a phrase key, never words, as [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) sets out.
2. Every form's `__init__` calls `translate_form(self)` once the form's components exist.
3. Every phrase key a form uses exists in `en.py` with its English text.
~~~~

### 6. [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) > 3. Phrase keys

Lines 42 to 44. How the key of a button text is formed

~~~~
- Every fixed text has a phrase key: lowercase words joined by dots, from general to particular, for example `booking.confirm.button`, `invoice.status.overdue`.
- A key names its place and purpose, never its English wording, so the English can change without breaking any other language.
- One key per meaning. The same English word with two meanings has two keys.
~~~~

### 7. [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) > 5. Screens

Lines 75 to 75. Room for longer languages; never cut off

~~~~
- Layouts allow for text up to 40% longer than English: buttons and labels wrap or grow, never cut text off. Layouts are checked in German, the longest of the five.
~~~~

### 8. [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) > Tone of text

Lines 42 to 44. Tone of English phrase texts in Mybizz-FDA

~~~~
Clear, calm and practical. Short, plain sentences say what happened and what to do next. Friendly, never chatty. No technical jargon, no exaggeration, no pushing.

This is the tone of the English phrase texts, on the screens shared by every Mybizz product and on the screens of Mybizz-FDA.
~~~~

### 9. [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) > 12. Always-Available Controls

Lines 169 to 169. Every button has a tooltip

~~~~
3. Every actionable component has a tooltip. The tooltip is a phrase key, and it shows only while the user has tooltips switched on.
~~~~

### 10. [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) > 13. Accessibility

Lines 180 to 180. A button with an icon and no text has a name

~~~~
4. Every icon-only button has a name.
~~~~

### 11. [[[default:specifications-global/spec-anvil-spec-table]]](C:/dev/project-library-global/specifications-global/spec-anvil-spec-table.md) > 2.3 Button Hierarchy

Lines 170 to 176. One side of the conflict on the Cancel button

~~~~
### 2.3 Button Hierarchy

| Level | Appearance / Role | Use |
|---|---|---|
| Primary | Filled | One primary action per screen |
| Secondary | Outlined | Cancel, Back, less prominent actions |
| Tertiary | Text | Low-emphasis actions |
~~~~

### 12. [[[default:shared-features/shared-f-048/screens]]](C:/dev/project-library-global/shared-features/shared-f-048/screens.md) > 2. Elements

Lines 162 to 162. Other side of the conflict on the Cancel button

~~~~
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |
~~~~

## Conflicts

- [[[default:specifications-global/spec-anvil-spec-table]]](C:/dev/project-library-global/specifications-global/spec-anvil-spec-table.md) > 2.3 Button Hierarchy and [[[default:shared-features/shared-f-048/screens]]](C:/dev/project-library-global/shared-features/shared-f-048/screens.md) > 2. Elements: The table gives Cancel and Back the outlined appearance; the screen requirement makes Cancel a text button

## Considered and left out

- [[[mb-1-fda-project-library:pdlf-outputs/c23/mb-1-fda-c23-app1-design-review]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-outputs/c23/mb-1-fda-c23-app1-design-review.md): A record, not a rule. Its finding f-010-11 says the theme draws standard Button and IconButton 40 px high with no larger touch area, against the 44 px rule
- [[[mb-3-cs-project-library:docs-local/design]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/DESIGN.md): Only for Mybizz-CS

## No source

- A maximum number of buttons on a screen, other than at most one filled button Looked in: catalogue: button size and number per screen; catalogue: button group number of buttons, with records; grep of project-library-global; GBrain search
- Which theme button size a screen uses Looked in: catalogue: button size shape theme, with records; UI Standards; mb-1-fda DESIGN.md; GBrain search
- A rule on the length, wording form or capitalisation of a button text Looked in: catalogue: button text label wording; catalogue: button label verb sentence case; spec-translation; mb-1-fda DESIGN.md; GBrain search
