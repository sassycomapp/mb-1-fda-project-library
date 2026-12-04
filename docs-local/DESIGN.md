---
title: "DESIGN"
doc-id: "mb-cd5602e7"
updated: "2026-12-04"
---
# Mybizz FDA — DESIGN

The design system of Mybizz FDA. It is built on **`m3-custom-theme`** (package `m3`), the Material 3 theme built on Anvil's Material 3 theme, and applies to every Mybizz FDA screen.

## The law of this document

1. **Nothing departs from `m3-custom-theme`.** The theme rules appearance: colours, fonts, spacing, shapes, elevation, state layers, motion and its own components.
2. **This document records choices, never values.** Every value lives in the theme, exposed as design tokens and colour and type roles.
3. **Anvil canonical built-in components are not departures.** Where the theme provides a component, the theme's component is used; where it does not, Anvil's canonical built-in component is used and the theme styles it.
4. Every form meets [[[default:specifications-global/spec-ui-standards|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md).
5. Where a technical fact here differs from `mb-1-fda-architecture-reference.md`, the architecture reference is correct.

## Choices

- **Design system:** Material Design 3 through `m3-custom-theme`.
- **Default palette:** Professional Blue, on mybizz.live and in every Mybizz FDA screen.
- **Client palette:** a client may choose any of the eight theme palettes (Default, Professional Blue, Warm Coral, Calm Teal, Sophisticated Purple, Sky Blue, Forest Green and Desert Rose), each in light and dark.
- **Mode:** light or dark follows the device.
- **Typography:** Roboto throughout.
