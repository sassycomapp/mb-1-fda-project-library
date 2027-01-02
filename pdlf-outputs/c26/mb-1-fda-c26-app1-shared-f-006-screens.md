---
title: "shared-f-006-screens"
status: approved
updated: "2027-01-02"
doc-id: "mb-b24badca"
type: record
aliases: ["mb-b24badca"]
---
# shared-f-006 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## TooltipSwitch

A signed-out person has no saved choice and sees the tooltips.

### 1. Form

| Item | Value |
|---|---|
| Module path | `components.TooltipSwitch` |
| Purpose | Switch the signed-in user's tooltips on or off |
| Screen type and width | Embedded in a layout |
| Layout | Inside `layouts.AdminLayout` |
| Route | None: a custom component |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `flow_tooltips` | `FlowPanel` (standard) | Holds the word and the switch in one row; the theme has no container component | — | — | — |
| `text_tooltips` | `Text` in `flow_tooltips` | Shows what the switch is for; the role hides the word on a phone, where the bar is narrow | app-bar-label | — | — |
| `sw_tooltips` | `Switch` in `flow_tooltips`, `label` `tooltip.switch.label` | An on or off state; a `Button` would not show which is set. Its `label` names it for screen readers, also where the word is hidden | — | — | `tooltip.switch.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| `sw_tooltips` | `users` | `tooltips_on` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Change the switch | `sw_tooltips_change` | `update_my_account` | One shared client function shows or hides every tooltip at once, plain and rich, without a reload. On a failed save the switch goes back to its old position and a `Snackbar` shows `tooltip.switch.failed.error` |

The switch sends only on or off, so `invalid_value` does not arise; when the save fails, the switch goes back to its old position.

### 5. Empty State

No empty state: the switch always has a value (on for a new user).

### 6. Access

| Role | Scope |
|---|---|
| Owner | own |
| Manager | own |
| Admin | own |
| Staff | own |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `tooltip.switch.tooltip` | Show or hide these short explanations. |
| `tooltip.switch.label` | Tooltips |
| `tooltip.switch.failed.error` | Not saved. Try again. |
| `help.process.tooltips` | Turn tooltips on or off |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.tooltips` | `tooltips_switch` |

Every tooltip of this form offers “Watch” (`tooltip.watch.action`), which plays the help video above in `components.VideoPlayer`, by the rule of f-006 `VideoPlayer`.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-24 | Controls the tooltips |

## HelpMenu

### 1. Form

| Item | Value |
|---|---|
| Module path | `components.HelpMenu` |
| Purpose | List the help videos of this page, or of the whole application |
| Screen type and width | Embedded menu |
| Layout | Inside every layout |
| Route | None: a custom component |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `ibm_help` | `IconButtonMenu`, `label` `help.menu.button` | An icon in the app bar that opens a list; a `ButtonMenu` would take the width of words | — | — | `help.menu.button.tooltip` |
| `div_page` | `Divider`, one before each page's group while all videos show | Parts the pages in the long list | — | — | — |
| `mnu_page` | `MenuItem`, `enabled` false, one for each page while all videos show | Heads the group with the page's name | — | — | — |
| `mnu_video` | `MenuItem`, one for each process | A menu row of the theme's own menu; a long name wraps | — | — | `help.menu.item.tooltip` |
| `mnu_all` | `MenuItem` with `selected`, `trailing_icon` `mi:check` while selected, `keep_open` True | Shows whether all videos are listed; a `Switch` cannot sit in a theme menu. The menu stays open, so the changed list is seen | — | — | `help.menu.all.tooltip` |
| `mnu_none` | `MenuItem`, `enabled` false | Says that a page has no video | — | — | — |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Choose a video | `mnu_video_click` | none | `components.VideoPlayer` opens with that video |
| Show all help videos | `mnu_all_click` | none | The list changes between this page and every page. With every page, each page's videos stand below its name, which is the phrase key the help catalogue holds for the page |

### 5. Empty State

No empty state of four parts: the menu shows the fixed catalogue, not stored data; a page without a video shows `mnu_none`.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | all |
| SignedOut | all |

### 7. Text

| Phrase key | English text |
|---|---|
| `help.menu.button.tooltip` | Watch a short video about this page. |
| `help.menu.button` | Help videos |
| `help.menu.item.tooltip` | Play this video. |
| `help.menu.all.tooltip` | List the videos of every page. |
| `help.menu.all` | Show all help videos |
| `help.menu.none` | No video for this page |

### 8. Help Videos

No process of its own, so no help video.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-24 | Opens a help video |

## VideoPlayer

On a form that lists a help video, every element of that form that has a tooltip shows it with the theme's `m3.RichTooltip` in place of the plain tooltip: its text is the element's tooltip phrase key, its `action_text` is `tooltip.watch.action`, and its `on_action` opens `components.VideoPlayer` with the help video the form lists. Where a form lists two help videos, the second plays on the elements that carry out what its key names, and the first on every other element. The four layouts, `components.HelpMenu` and `components.VideoPlayer` list no help video. `components.TooltipSwitch` lists one, so the rule applies to its `sw_tooltips`.

### 1. Form

| Item | Value |
|---|---|
| Module path | `components.VideoPlayer` |
| Purpose | Play a help video over the page, in the user's language |
| Screen type and width | Modal detail, 640px |
| Layout | A dialog over the page |
| Route | None: a custom component |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `dlg_video` | `Dialog`, its headline the process's name | Keeps the user on the page; holds focus and closes with Escape | — | — | — |
| `col_video` | `ColumnPanel` (standard) in `dlg_video` | The outer column that carries the width | width-modal-detail | — | — |
| `player_host` | Custom component: a hidden widget around the HTML5 `video` element with a `track` | The theme has no video player; f-006 specification 1.4 sets a plain HTML5 player; it is listed in the custom component register. It shows the browser's own controls (`controls`) | — | — | — |
| `text_video_error` | `Text`, `icon` `mi:error`, `live` True, hidden until needed | Says that the video cannot be played | body-medium | — | — |
| `btn_close` | `Button` (text) | Closes the player | — | — | `video.player.close.button.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Open | `form_show` | none | Starts the file of the user's language, with captions in that language that the user can turn on; where there is none, starts the English file with the subtitles of the user's language showing. When neither file loads, `text_video_error` shows `video.player.failed.error` |
| Close | `btn_close_click` | none | The video stops, the dialog closes and the page is as before |

### 5. Empty State

No empty state: the player is opened only for a catalogued video.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | all |
| SignedOut | all |

### 7. Text

| Phrase key | English text |
|---|---|
| `video.player.close.button.tooltip` | Close the video. |
| `common.close.button` | Close |
| `video.player.failed.error` | The video cannot be played now. Try again. |
| `tooltip.watch.action` | Watch |

### 8. Help Videos

No process of its own, so no help video.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-24 | Plays the video |
