---
title: "shared-f-045-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-2d9fdf74"
type: record
aliases: ["mb-2d9fdf74"]
---
# shared-f-045 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## VoiceTab

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.VoiceTab` |
| Purpose | Switch voice on for the chat and choose the voice |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `voice` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `sw_voice` | `Switch`, `label` `voice.enabled.label`, beside a `Text` | An on or off setting; the `Text` shows its name and the `label` gives it to screen readers | — | — | `voice.enabled.tooltip` |
| `dd_voice` | `DropdownMenu` (outlined) | “Voice”: one of the voices of your language, picked in one field without taking screen space | — | — | `voice.name.tooltip` |
| `ibtn_sample` | `IconButton`, `label` `voice.sample.button` | Plays a sample | — | — | `voice.sample.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| settings | `config` | `key`, `value` (`webchat_voice_enabled`, `natural_voice_name`) |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_voice_settings` | Current values |
| Sample | `ibtn_sample_click` | `play_voice_sample` | A sample plays, or AI is paused |
| Save | `btn_save_click` | `save_voice_settings` | Saved |

Errors of this form:

- On `dd_voice`: `invalid_voice` `common.field.invalid.error`.
- In a `Snackbar`: `capped` `voice.capped.message`; after a save `voice.saved.message`.

### 5. Empty State

No empty state: the form asks for input and lists no data.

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
| `voice.enabled.tooltip` | Adds a microphone to the chat. |
| `voice.enabled.label` | Let visitors speak |
| `voice.name.tooltip` | Which voice reads replies. |
| `voice.name.label` | Voice |
| `voice.sample.tooltip` | Hear this voice. |
| `voice.sample.button` | Play sample |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `voice.capped.message` | Samples are paused until next month. |
| `voice.saved.message` | Saved. |
| `help.process.voice` | Set up voice |
| `common.field.invalid.error` | This value was not accepted. Check it and try again. |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.voice` | `settings_voice` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The Voice tab |
