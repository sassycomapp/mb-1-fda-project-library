---
title: "mb-1-fda-c23-app1-question-qc-keyboard-rules-extract"
doc-id: "mb-387c4a74"
updated: "2027-01-02"
type: record
aliases: ["mb-387c4a74"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 23, app1: UI Standards section 13 on keyboard use, finding f-010-22 and the bookings.PublicBookingForm entry of the design review

## Passages

### 1. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 13. Accessibility

Lines 193 to 195. WCAG level, keyboard completion and visible focus

~~~~
1. Every form meets WCAG 2.2 AA.
2. Every flow can be completed by keyboard, in a logical order, and keyboard focus is always visible.
3. A dialog or sidesheet holds keyboard focus until it closes, and Escape closes it.
~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 200 to 200. Finding f-010-22

~~~~
| f-010-22 | ThemeTab, Elements | `icard_palette` | The theme's `InteractiveCard` takes no keyboard focus and has no selected state, so the palette cannot be chosen by keyboard and nothing marks the one in use. Seen in the theme's source | spec-ui-standards section 13 items 2 and 6; section 3 item 1 | A `Card` `card_palette` for each palette with a `RadioButton` `rb_palette` carrying its name (its `value` the palette's code) and the card's tooltip, all inside one `RadioGroupPanel` `rg_palettes` around `rp_palettes`; the handler `rg_palettes_change` calls no server function and previews the chosen palette with `m3x_theming.set_palette`. `rg_palettes` shows the saved palette as selected at page load and after Cancel. `icard_palette`, `hdg_palette_name` and `icard_palette_click` go | High | Yes: what the screen shows or does |
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > bookings.PublicBookingForm

Lines 756 to 762. bookings.PublicBookingForm keeps InteractiveCard

~~~~
#### bookings.PublicBookingForm

| Element | Component chosen | Better one found |
|---|---|---|
| `hdg_title`, `hdg_done` | `Heading` | None better (`Text` is not found as a heading by screen readers; `TopAppBar` belongs to the layout) |
| `rp_services` | `RepeatingPanel` (standard) of `InteractiveCard` | None better (`ListItem` has no room for the description and price) |
| `icard_service` | `InteractiveCard` | None better (`Card` cannot be clicked; `ListItem` has no room for the description and price) |
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > bookings.PublicBookingForm

Lines 778 to 779. Its statement on keyboard use

~~~~
- **Controls:** It sits on the customer layout, which holds the help videos. Each part that can be used has its tooltip key.
- **Accessibility:** every part is reached and used by keyboard, in the order of the table; names of icon-only buttons: none on this form; switches with their `label`: `sw_zone`; spoken when they appear: `text_slots_error`, `text_accept_error`, and the Snackbar. Focus, motion, touch area and contrast come from the theme. No state shows by colour alone.
~~~~
