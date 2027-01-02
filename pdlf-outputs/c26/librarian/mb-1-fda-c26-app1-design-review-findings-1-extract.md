---
title: "mb-1-fda-c26-app1-design-review-findings-1-extract"
doc-id: "mb-afe34088"
updated: "2027-01-02"
type: record
aliases: ["mb-afe34088"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: design review, How to read it and the findings tables on DESIGN.md and f-006 (part 1 of 5 of all findings tables)

## Passages

### 1. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > How to read it

Lines 12 to 23. How to read it

~~~~
## How to read it

- **Reviews.** Usability: the seven passes of `/plan-design-review`, rated 0 to 10 for each of the 24 features. Theme usage: every element against every component of `usage-guide.md` sections 6 and 7. David decided on 2 January 2027 that no feature goes without either. The always-available controls: UI Standards section 12. Accessibility: UI Standards section 13.
- **Review entry.** Each form lists every element, the component chosen and the better one found, or "none better", then the controls, the accessibility checks, the other checks and the answers to the points of the screen check (`check-screens.py`). Every element table shows the screen as it stands after the corrections, and an element that was changed or added names its finding. In f-010, f-006 and f-001 the lines below a table tell what the review found before the corrections, and the last line tells what holds for the parts that the corrections added.
- **Findings.** Numbered by feature (`f-010-1`); the findings on `DESIGN.md` are `D-1` and on. "Changes behaviour or access" is Yes where a person sees, hears or can do something different after the correction, or where who may use it changes. It is No only where the correction writes down what the screen already does.
- **Severity.** As the severity table of the step: High is a theme-usage finding, a broken rule of UI Standards, or a flow that cannot be completed; Medium is a usability gap that slows or confuses; Low is a refinement. Every finding whose gap breaks a rule of UI Standards is High, whatever its size. Where the findings table of a feature has no column for the rule, the rule is named here: section 2 item 4: f-048-10; section 8 item 8: f-031-14; section 8 item 10: f-003-3, f-008-5, f-008-7, f-009-8, f-013-3, f-016-4, f-018-2, f-020-3, f-026-3, f-031-28, f-046-3, f-047-4, f-048-7; section 8 item 12: f-004-5; section 10 item 4: f-031-11; section 11 item 2: f-004-3; section 13 item 1: f-031-36, f-044-8; section 13 item 2: f-031-7; section 13 item 6: f-005-5; section 13 item 11: f-003-4, f-031-40, f-048-11. A part that UI Standards 14.1 requires and a screen requirement lacks is a broken rule, and so is a text that stays English or is cut (section 6 item 1). A rule of a feature's scope, or a choice of `DESIGN.md`, that a screen does not meet while the user can still finish is a usability gap.
- **Added texts and controls.** A correction that adds a text names its phrase key and English text. A correction that adds a control also gives its tooltip: the control's key with `.tooltip`, and the sentence shown in the correction.
- **The theme.** Where a finding says "seen in the theme's source", it rests on reading the code of `m3-custom-theme`, not on a running screen.
- **Changes of the theme.** A correction written "Change `m3-custom-theme`" is made and documented in the theme before any screen requirement uses what it adds, and this run proposes it without making it ([[[default:adr-global/adr-ui-customization-approach]]](C:/dev/project-library-global/adr-global/adr-ui-customization-approach.md) > Decision; [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) > 2. Theme, rule 4; for a need that is not styling the same way applies, which is the Controller's engineering reading, not the ADR's words).
- **Checked for every form:** keyboard, focus, names of icon-only buttons, error texts, contrast, target size, motion, and state not by colour alone. Focus ring, contrast and motion come from the theme (contrast is measured by test DC-12 on the running application); an entry that names no icon-only button has none. Also checked on every form: module path and package, component prefixes (spec-nomenclature section 1.6), outlined inputs, hidden passwords and no sample data. `translate_form` and writeback bindings (UI Standards sections 6 and 10) belong to the template the form builder writes; no screen requirement contradicts them. A fault of any of these is a finding.
- **Where the skill differs from a document, the document is followed.** The skill would edit the plan, ask about each gap, make pictures and diagrams and write `TODOS.md`; under the step's fixed answers each gap is a finding and nothing is edited. The skill's own task list, copied beside this review, holds one line for each finding on `DESIGN.md`, f-010, f-006 and f-001. The skill counts Roboto as a typeface to avoid; f-010 scope rule 1 and `DESIGN.md` require it. The skill leaves pass 7 unrated; it is rated here, as the step asks, and the overall figure is the lowest of passes 1 to 6.
- **Not applicable: Anvil application.** Distribution, worktrees, test-framework detection and pull-request assumptions.
~~~~

### 2. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings on DESIGN.md

Lines 56 to 64. Findings on DESIGN.md

~~~~
## Findings on DESIGN.md

`DESIGN.md` was held against UI Standards, the f-010 scope and the theme's usage guide. Its palette choices (starting palette, starting mode, who chooses, no user mode), its typeface and its tone agree with f-010 scope rules 1 to 5, f-010 specification section 7 and usage guide sections 2 and 3. Three gaps were found.

| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
| D-1 | Choices, "Menu style" | `standard` menu style | No screen requirement, ticket or specification step applies it. The theme's default is `baseline`, so the built menus would not be as `DESIGN.md` states | usage-guide section 3 | The page load of all four layouts calls `m3x_theming.set_menu_style("standard")`, in the start-up order of f-010-17 | Medium | Yes: what the screen shows or does |
| D-2 | "Status colours" | Success and pending status | It asks for the status word beside the colour, and no icon. UI Standards asks for an icon and a text | spec-ui-standards section 13 item 6 | "The status word and an icon are always written beside the colour" | High | Yes: what the screen shows or does |
| D-3 | "Choices" | Motion | The theme's application-wide motion scheme is not recorded. The default is `expressive` (lively); the recorded tone is clear and calm | usage-guide section 4 | Record under Choices "Motion scheme: `standard`"; the page load of all four layouts calls `m3x_motion.set_scheme("standard")`, in the start-up order of f-010-17 | Low | Yes: what the screen shows or does |
~~~~

### 3. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 311 to 334. Findings of f-006

~~~~
### Findings

| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
| f-006-1 | HelpMenu, Elements | `mnu_all` | "Selected" is shown by colour and corner shape only, with no icon | spec-ui-standards section 13 item 6 | `trailing_icon` `mi:check` while selected | High | Yes: what the screen shows or does |
| f-006-2 | HelpMenu, Actions | `mnu_all` | A click on a row of a theme menu closes the menu, so the changed list is not seen | f-006 scope rule 8 | Change `m3-custom-theme`: `MenuItem` takes a `keep_open` property; `mnu_all` then sets it True, so the changed list shows | Medium | Yes: the list shows at once |
| f-006-3 | HelpMenu, Actions | `mnu_video` rows under "Show all" | Every video of the application in one unbroken list | Design hierarchy (plan-design-review pass 1) | Under "Show all", group the rows by page: a `Divider` and a disabled `MenuItem` with the page's name (the page's own title or menu-link phrase key, held in the help catalogue) head each group; the `Divider` is `div_page` and the disabled `MenuItem` is `mnu_page`, one pair for each page | Medium | Yes: what the screen shows or does |
| f-006-4 | HelpMenu, Elements | `mnu_video` | A theme menu is at most 280 px wide and cuts a long row with an ellipsis, so long process names, German most of all, are not readable. Seen in the theme's source | spec-translation section 5; f-006 scope rule 13 | Change `m3-custom-theme` so that a menu row wraps; the screen states that rows wrap | High | Yes: what the screen shows or does |
| f-006-5 | HelpMenu, Elements; applies to every theme menu and drop-down of the application | The menu rows | The rows have no menu role and take no focus; the arrow keys move a colour only, so a screen reader announces nothing. Seen in the theme's source | spec-ui-standards section 13 items 1 and 2 | Change `m3-custom-theme`: menu and menu-item roles, and focus on the highlighted row | High | Yes: what the screen shows or does |
| f-006-6 | Each form that lists a help video (requirement index); VideoPlayer, note | The "Watch" offer | No element of any screen says how a tooltip offers "Watch". The theme's plain tooltip is text only and goes when the pointer leaves, so it cannot hold it; a touch screen has no pointer to rest | f-006 scope rule 14; specification 1.3 item 3; spec-ui-standards section 3 item 1 | One rule: on a form that lists a help video, every element of that form that has a tooltip takes the theme's `m3.RichTooltip` in place of the plain tooltip, its text the element's tooltip key, `action_text` `tooltip.watch.action` and `on_action` opening `components.VideoPlayer` with the video that the requirement index lists for the form. Where the index lists two videos for a form, the second plays on the elements that carry out what its key names (for example `calendar_connect`: connecting and disconnecting a calendar) and the first on every other element. The four layouts, HelpMenu and VideoPlayer list no video; TooltipSwitch lists `tooltips_switch`, so the rule applies to `sw_tooltips`. Change `m3-custom-theme`: from the component, Tab reaches the action, Escape closes the tooltip, and a long press shows it on a touch screen | High | Yes: a Watch action on tooltips |
| f-006-7 | TooltipSwitch, Actions | `sw_tooltips` | Nothing says how the switch reaches tooltips attached in code (`m3.RichTooltip`, used on date fields and others) | spec-ui-standards section 12 items 1 and 3 | State that one shared function sets plain and rich tooltips by the switch | High | Yes: what the screen shows or does |
| f-006-8 | Every form with a tooltip | The theme's tooltip | It cannot be dismissed with Escape and vanishes when the pointer moves onto it. Seen in the theme's source | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.4.13) | Change `m3-custom-theme`: Escape hides the tooltip and it stays while the pointer is on it | High | Yes: what the screen shows or does |
| f-006-9 | TooltipSwitch, Form | Tooltips for a visitor | Nothing says whether a signed-out person, who has no saved choice, sees tooltips | spec-ui-standards section 12 items 1 and 3 | State that a visitor sees tooltips | High | Yes: what a visitor sees |
| f-006-10 | TooltipSwitch, Elements | `sw_tooltips` | The switch has no name: the word beside it is a separate component, not linked to it | spec-ui-standards section 13 items 1 and 4 | Change `m3-custom-theme`: `Switch` takes a `label` property, its name for screen readers; the screen then sets it to `tooltip.switch.label` | High | Yes: what the screen shows or does |
| f-006-11 | TooltipSwitch, Elements | `sw_tooltips` | The theme's switch is 32 px high. Seen in the theme's source | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a 48 px touch area | High | Yes: what the screen shows or does |
| f-006-12 | TooltipSwitch, Elements | `sw_tooltips` | One row stands for two components; the word and the container that holds both are not listed | spec-ui-standards section 14.1 item 2 | List three elements: the container `flow_tooltips` (`FlowPanel`), the switch `sw_tooltips` (`Switch`) and the word `text_tooltips` (`Text`) | High | No |
| f-006-13 | TooltipSwitch, Form | The app bar of the admin layout | On a phone the app bar holds the menu button, logo, business name, the word and switch, two icon buttons and the avatar; nothing says how they fit | spec-translation section 5; spec-ui-standards section 6 item 1 | Change `m3-custom-theme`: a role `app-bar-label` hides a `Text` on a compact window; `text_tooltips` then takes it, and the switch keeps its name (f-006-10). The form sets no breakpoint of its own | High | Yes: what the screen shows or does |
| f-006-14 | TooltipSwitch, Actions | `sw_tooltips_change` | Only success is stated | Interaction states (plan-design-review pass 2); spec-ui-standards section 8 item 10 | On a failed save the switch returns to its old position and a `Snackbar` shows `tooltip.switch.failed.error` "Not saved. Try again." | High | Yes: a message |
| f-006-15 | VideoPlayer, Actions | `player_host` | A subtitle track is given only with the English fallback; a video in the user's own language has no captions | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.2.2); f-006 scope rule 9 | Every help video has a caption track in its own language. `player_host` adds the `track` from `https://media.mybizz.live/help/subtitles/{language}/{video_key}.vtt`, where `{language}` is always the user's language (the language of the screen that opens the video, f-006 specification 1.1). Where the video of that language plays, the user can turn the track on; where the English file plays instead, the track of the user's language shows from the start (f-006 scope rule 9). Corrected with it: f-006 specification 1.4 item 3 | High | Yes: captions |
| f-006-16 | VideoPlayer, Elements and Actions | `player_host` | Nothing says that the video has its controls (play, pause, volume, captions), whether it starts by itself, or that it stops when the dialog closes | spec-ui-standards section 13 item 2 | State that the `video` element shows the browser's controls (`controls`), starts when the dialog opens and stops when it closes | High | Yes: playing can be controlled |
| f-006-17 | VideoPlayer, Elements | `dlg_video` | No headline, so the dialog has no name and the user is not told which video plays | spec-ui-standards section 13 item 1 | The process name as the dialog's headline | High | Yes: what the screen shows or does |
| f-006-18 | VideoPlayer, Form | `dlg_video` | 640 px is stated, no element carries the width role, and the theme's dialog is at most 560 px | spec-ui-standards section 7 item 8 | An outer `ColumnPanel` with role `width-modal-detail`, named `col_video`. Change `m3-custom-theme`: a `Dialog` that holds a `width-modal-detail` panel grows to 640 px | High | Yes: what the screen shows or does |
| f-006-19 | VideoPlayer, Actions | `form_show` | Nothing is shown when neither file loads | Interaction states (plan-design-review pass 2); spec-ui-standards section 8 item 10 | The dialog shows `text_video_error` (`Text`) with icon `mi:error`, `video.player.failed.error` "The video cannot be played now. Try again.", and the VideoPlayer row of the custom component register (`docs-local/design/app1/custom-component-register.md`) names the theme's `Text` too | High | Yes: a message |
| f-006-20 | VideoPlayer, Elements | `player_host` | The reason text is broken: a sentence ends and the next begins without a capital | docstd-screens-model, Elements | "… a plain HTML5 player; it is listed in the custom component register" | Low | No |
~~~~
