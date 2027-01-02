---
title: "DESIGN"
doc-id: "mb-cd5602e7"
updated: "2027-01-02"
type: project
aliases: ["mb-cd5602e7"]
---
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
