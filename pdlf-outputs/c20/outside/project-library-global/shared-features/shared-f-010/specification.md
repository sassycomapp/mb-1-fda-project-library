---
title: "shared-f-010-specification"
updated: "2026-12-27"
doc-id: "mb-ff0bdb2b"
---
# shared-f-010 — Specification

Rule numbers are those of `scope.md`.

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

1. The selector (setup step and Settings tab) shows the cards of rule 8; picking one calls `m3x_theming.set_palette` on the page as a preview.
2. Save calls `set_palette`, which stores `business_profile.palette` and `palette_updated_at`; the user's screens already show it; other users see it at their next page load.
3. Cancel restores the saved palette.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_palette` | Anyone, before or after sign-in | — | The instance's palette | — |
| `set_palette` | Owner, Manager | `palette` | — | `not_allowed`, `unknown_palette`, `demo_read_only` |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `business_profile` (f-004): `palette`, `palette_updated_at` | `get_palette` | `set_palette`; the setup wizard's `palette` step (f-003) |
| `activity_log` (f-001) | — | `set_palette` (`setting_changed`) |

## 4. Integrations

None. The theme is a dependency of App 2.

## 5. Security

- **Role scope:** as section 2.
- **Input:** only the eight palette names are accepted.
- **Audited:** a palette change.

## 6. Text and languages

The palette names, the business fits and every label of the selector exist in English, French, German, Spanish and Italian, in the user's language (f-006).

## 7. Tone of text on shared screens

Clear, calm and practical. Short, plain sentences say what happened and what to do next. Friendly, never chatty. No technical jargon, no exaggeration, no pushing.

This is the tone of the English phrase texts on the screens shared by every Mybizz product.
