---
title: "mb-1-fda-c23-app1-task-05-extract"
doc-id: "mb-eab9f62c"
updated: "2027-01-01"
type: record
aliases: ["mb-eab9f62c"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Task: 23 mb-1-fda app1 --ticket 12 --ticket 13 --ticket 14 --ticket 16
- Contacts and policies: f-016 with its adaptation, f-026 (10 forms). It produces: the review sections of f-016 and f-026. Scope: every new and changed form of those two features, with the adaptation of f-016. No other feature. Finding f-010-35 stands as recorded; review the forms as the layouts are once it is corrected, with the top app bar at every width, and write no second finding for the missing bar.

## Passages

### 1. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-test-spec.md` > Step 23: Design review — Test Specification

Lines 10 to 20. What the step must prove

~~~~
**Proves:** Every new or changed screen requirement was reviewed for usability, theme usage, accessibility and the always-available controls, and every finding is recorded with its severity.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\c23\`; every result is recorded in `{slug}-c23-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | The entry record is complete and Step 22 is complete. |
| DC-16 | Theme usage: every element of every `new` and `changed` screen requirement was compared with every component that the theme's `usage-guide.md` names, and each better-fitting component found is a high finding. |
| Review complete | Every `new` and `changed` screen requirement in the index has its review entry; every finding has its element, proposed correction, severity and whether it changes what the screen does or who may use it. |

**On failure:** The missing review entries are written before the step ends.
~~~~

### 2. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-reference.md` > 2. The reviews

Lines 20 to 26. What the review of one feature does

~~~~
Review only the `new` and `changed` forms, one feature at a time; the design review shows which features are finished ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Long Steps and Resuming). For each feature, items 4 to 7:

4. Run `/plan-design-review` on the feature's screen requirements and `DESIGN.md`, with the fixed answers in the configuration. Write its ratings and each gap it finds into the design review as findings.
5. Compare every element with every component of the theme, which `usage-guide.md` names in its sections 6 and 7, each with what it is for. Where another component may fit better, compare the two by their entries in `base-inventory.md`, which the Librarian supplies. For each element a better-fitting theme component would serve, write a high finding naming that component and why it fits better.
6. Check every screen requirement against the UI standards sections 12 and 13, and write each gap as a finding.
7. Give every finding its requirement, element, proposed correction and severity, by the severity table in the configuration, and say whether the correction changes what the screen does or who may use it. Ask David to rate any finding the table does not settle.
8. Change no screen requirement.
~~~~

### 3. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Step 23 — Design Review: Configuration

Lines 40 to 55. The four reviews and the severity table

~~~~
## Reviews

| Review | By | Covers |
|---|---|---|
| Usability | `/plan-design-review` | Each design dimension the skill rates |
| Theme usage | Claude Code | Every element against every component that `usage-guide.md` names |
| Accessibility | Claude Code | `spec-ui-standards` section 13 |
| Always-available controls | Claude Code | `spec-ui-standards` section 12 |

## Severity

| Severity | When |
|---|---|
| High | A theme-usage finding; a broken rule of `spec-ui-standards`; a flow that cannot be completed |
| Medium | A usability gap that slows or confuses the user |
| Low | A refinement |
~~~~

### 4. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Fixed answers for `/plan-design-review`

Lines 87 to 89. Fixed answers: each gap is a finding, nothing is edited, one round

~~~~
| Each issue in the seven passes, and each unresolved design decision: which remedy | Not put to David: record it as a finding with the skill's recommended remedy, and apply nothing |
| Another round of review, or "good enough, move on" | One round; record the ratings once |
| Edits to the plan or to `DESIGN.md`, and the report section in the plan file | None: findings and ratings go to the design review, with `DESIGN.md` kept in PDLF's form |
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > How to read it

Lines 14 to 21. Form of the review entries and findings

~~~~
- **Reviews.** Usability: the seven passes of `/plan-design-review`, rated 0 to 10. Theme usage: every element against the whole inventory of `m3-custom-theme`. The always-available controls: UI Standards section 12. Accessibility: UI Standards section 13.
- **Review entry.** Each form lists every element, the component chosen and the better one found, or "none better", then the controls, the accessibility checks, the other checks and the answers to the points of the screen check (`check-screens.py`).
- **Findings.** Numbered by feature (`f-010-1`); the findings on `DESIGN.md` are `D-1` and on. "Changes behaviour or access" says whether the correction changes what the screen does or who may use it.
- **Severity.** High: a theme-usage finding, a broken rule of UI Standards, or a flow that cannot be completed. Medium: a usability gap that slows or confuses. Low: a refinement. A failed input without a stated message breaks UI Standards section 8 item 6 and is High. A part that UI Standards 14.1 requires and a screen requirement lacks is a broken rule. A text that spec-translation requires in the user's language, and that stays English or is cut, breaks UI Standards section 6 item 1 and is High. A rule of a feature's scope or a choice of `DESIGN.md` that a screen does not meet while the user can still finish, and a failed action without a stated message, are usability gaps.
- **Added texts and controls.** A correction that adds a text names its phrase key and English text. A correction that adds a control also gives its tooltip: the control's key with `.tooltip`, and the sentence shown in the correction.
- **The theme.** Where a finding says "seen in the theme's source", it rests on reading the code of `m3-custom-theme`, not on a running screen.
- **Changes of the theme.** A correction written "Change `m3-custom-theme`" is made and documented in the theme before any screen requirement uses what it adds, and this run proposes it without making it ([[[default:adr-global/adr-ui-customization-approach]]](C:/dev/project-library-global/adr-global/adr-ui-customization-approach.md) > Decision; [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) > 2. Theme, rule 4; for a need that is not styling the same way applies, which is the Controller's engineering reading, not the ADR's words).
- **Checked for every form:** keyboard, focus, names of icon-only buttons, error texts, contrast, target size, motion, and state not by colour alone. Focus ring, contrast and motion come from the theme (contrast is measured by test DC-12 on the running application); an entry that names no icon-only button has none. Also checked on every form: module path and package, component prefixes (spec-nomenclature section 1.6), outlined inputs, hidden passwords and no sample data. `translate_form` and writeback bindings (UI Standards sections 6 and 10) belong to the template the form builder writes; no screen requirement contradicts them. A fault of any of these is a finding.
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Ratings

Lines 68 to 70. Head of a ratings table: seven passes

~~~~
| Pass | Rating | What keeps it below 10 |
|---|---|---|
| 1 Information architecture | 6 | Twelve ungrouped menu links (f-010-8); a menu that differs from the architecture reference (f-010-2); two ways to the dashboard that behave differently (f-010-3) |
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Ratings

Lines 78 to 78. The overall rating

~~~~
Overall: 3 of 10, the lowest of passes 1 to 6.
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > settings.ThemeTab

Lines 149 to 167. Example of a form entry, a Settings tab

~~~~
### settings.ThemeTab

| Element | Component chosen | Better one found |
|---|---|---|
| `rp_palettes` | `RepeatingPanel` in a `FlowPanel` | None better (`Carousel` shows pictures) |
| `icard_palette` | `InteractiveCard` | `Card` with a `RadioButton` (f-010-22) |
| `hdg_palette_name` | `Heading` | None better |
| `text_palette_fit` | `Text` | None better |
| `btn_sample_filled` | `Button` (tonal) | None better (f-010-23, f-010-25) |
| `btn_sample_outlined` | `Button` (outlined) | None better (f-010-23) |
| `lnk_sample` | `Link` | None better (f-010-23) |
| `hdg_sample_heading` | `Heading` | None better |
| `btn_save` | `Button` (filled) | None better (`SplitButton` and `FloatingActionButton` add nothing) |
| `btn_cancel` | `Button` (text) | None better (appearance: f-010-29) |

The save confirmation is a `Snackbar`, named in the action table: none better.

- **Controls:** the tab sits inside `settings.SettingsForm` on the admin layout, which holds the three controls (shown at every width once f-010-35 is corrected). Tooltips on the card, Save and Cancel; none on the three samples (f-010-23).
- **Accessibility:** keyboard: the choice cannot be made (f-010-22). Selected state: not shown (f-010-22). Focus: the theme's. Target size: f-010-11. Contrast: test DC-12 covers every palette. Motion: the theme's. Error texts: none stated (f-010-28).
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Always-available controls on every layout

Lines 232 to 243. Controls on each layout once f-010-35 is corrected

~~~~
### Always-available controls on every layout

The table gives each layout once f-010-35 is corrected. As the theme stands, the app bar that holds these controls shows only on narrow windows, so on a wide window none of them is there.

| Layout | Who sees it | Help videos | Tooltips switch | Dashboard |
|---|---|---|---|---|
| Admin | Owner, Manager, Admin, Staff | Yes | Yes | Yes; the dashboard has its Return button (`btn_return`, f-005) |
| Customer | Everyone | Yes | No: the application has no customer sign-in | No |
| Blank | Everyone | Yes | No, as UI Standards 12 item 2 | No |
| Error | Everyone | Yes | No, as UI Standards 12 item 2 | No |

This agrees with UI Standards section 12 and f-006 scope rules 6 and 15. The switch for all videos is present (`mnu_all`). The gaps of the controls themselves are the findings below and f-010-3, f-010-10, f-010-15 and f-010-35.
~~~~

### 10. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 211 to 211. Finding f-010-35, which stands; no second finding for the bar

~~~~
| f-010-35 | All four layouts, Elements | The top app bar (slots `app_bar_title`, `app_bar_links`, `slot_4`, `slot_2`) | The theme hides the top app bar and shows it only on narrow windows: at 980 px and narrower under `NavigationDrawerLayout`, at 600 px and narrower under `NavigationRailLayout` with the modal drawer. So on a desktop no layout shows the help videos, and the admin layout shows no tooltips switch, Dashboard button, account menu with Sign out, business name or logo. Seen in the theme's source | spec-ui-standards section 12 items 1 and 2; f-006 scope rules 6 and 12 | Change `m3-custom-theme`: both layouts show the top app bar, with its title and links slots, at every window width. On wide windows it stands above the content, beside the drawer or rail, and the content begins below it; its menu button shows only where the drawer or rail is collapsed, and never with an empty navigation slot (f-010-12). The places are then: AdminLayout, `img_logo` and `text_business_name` in `slot_4`, and `tooltip_switch`, `help_menu`, `ibtn_dashboard` and `avm_account` in `slot_2`; CustomerLayout, `img_business_logo` and `text_business_name` in `app_bar_title`, `help_menu` in `app_bar_links`; BlankLayout and ErrorLayout, `help_menu` in `app_bar_links` | High | Yes: the controls, name and logo show on wide windows |
~~~~

### 11. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 186 to 187. Recorded findings that reach these forms: names of icon-only buttons, target size

~~~~
| f-010-10 | AdminLayout, Elements; applies to every icon-only control of the application | `ibtn_dashboard`, `avm_account`, `ibm_help`, `ibm_row` | No name that says what the button does. The theme's tooltip is a separate box that is not linked to its button, so it gives no name, on or off. The key `nav.dashboard.button` is used by no element. Seen in the theme's source | spec-ui-standards section 13 item 4 | Change `m3-custom-theme`: icon buttons and icon menus take a `label` property, their name for screen readers, which stays when tooltips are off. The screens then set it: `ibtn_dashboard` `nav.dashboard.button`, `avm_account` the new key `nav.account.menu` "Account", `ibm_help` `help.menu.button`, `ibm_row` `users.row.menu` | High | No |
| f-010-11 | Every form with a standard `Button` or `IconButton` | Buttons | The theme draws them 40 px high, with no larger touch area. Seen in the theme's source | spec-ui-standards section 13 item 8 | Change `m3-custom-theme`: a 48 px touch area on standard buttons and icon buttons | High | No |
~~~~

### 12. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 205 to 205. Recorded finding on a text Cancel button

~~~~
| f-010-29 | ThemeTab, Elements | `btn_cancel` | Two sides: the specification table lists Cancel as a secondary, outlined button; the screen draws it as a text button, which UI Standards keeps for low-emphasis actions | spec-anvil-spec-table 2.3; spec-ui-standards section 8 item 1 | Outlined | High | No |
~~~~

### 13. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 298 to 301. Recorded findings that reach every form with menus, help videos and tooltips

~~~~
| f-006-5 | HelpMenu, Elements; applies to every theme menu and drop-down of the application | The menu rows | The rows have no menu role and take no focus; the arrow keys move a colour only, so a screen reader announces nothing. Seen in the theme's source | spec-ui-standards section 13 items 1 and 2 | Change `m3-custom-theme`: menu and menu-item roles, and focus on the highlighted row | High | No |
| f-006-6 | Each form that lists a help video (requirement index); VideoPlayer, note | The "Watch" offer | No element of any screen says how a tooltip offers "Watch". The theme's plain tooltip is text only and goes when the pointer leaves, so it cannot hold it; a touch screen has no pointer to rest | f-006 scope rule 14; specification 1.3 item 3; spec-ui-standards section 3 item 1 | One rule: on a form that lists a help video, every element of that form that has a tooltip takes the theme's `m3.RichTooltip` in place of the plain tooltip, its text the element's tooltip key, `action_text` `tooltip.watch.action` and `on_action` opening `components.VideoPlayer` with the video that the requirement index lists for the form. Where the index lists two videos for a form, the second plays on the elements that carry out what its key names (for example `calendar_connect`: connecting and disconnecting a calendar) and the first on every other element. The four layouts, HelpMenu and VideoPlayer list no video; TooltipSwitch lists `tooltips_switch`, so the rule applies to `sw_tooltips`. Change `m3-custom-theme`: from the component, Tab reaches the action, Escape closes the tooltip, and a long press shows it on a touch screen | High | Yes: a Watch action on tooltips |
| f-006-7 | TooltipSwitch, Actions | `sw_tooltips` | Nothing says how the switch reaches tooltips attached in code (`m3.RichTooltip`, used on date fields and others) | spec-ui-standards section 12 items 1 and 3 | State that one shared function sets plain and rich tooltips by the switch | High | No |
| f-006-8 | Every form with a tooltip | The theme's tooltip | It cannot be dismissed with Escape and vanishes when the pointer moves onto it. Seen in the theme's source | spec-ui-standards section 13 item 1 (WCAG 2.2, 1.4.13) | Change `m3-custom-theme`: Escape hides the tooltip and it stays while the pointer is on it | High | No |
~~~~

### 14. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Mybizz-FDA App 1: screen requirement index

Lines 31 to 35. f-016 forms, state and help videos

~~~~
| 17 | crm.ContactListForm | 12 | f-016 | [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md) | new | contacts_overview, contacts_export | yes |
| 18 | crm.ContactForm | 12 | f-016 | [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md) | new | contact_record, contact_do_not_contact | yes |
| 19 | crm.LeadsForm | 13 | f-016 | [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md) | new | leads_stages | yes |
| 20 | crm.ImportForm | 14 | f-016 | [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md) | new | contacts_import | yes |
| 21 | crm.MergeForm | 14 | f-016 | [[[default:shared-features/shared-f-016/screens]]](C:/dev/project-library-global/shared-features/shared-f-016/screens.md) | new | contacts_merge | yes |
~~~~

### 15. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md` > Mybizz-FDA App 1: screen requirement index

Lines 39 to 43. f-026 forms, state and help videos

~~~~
| 25 | policies.PolicyListForm | 16 | f-026 | [[[default:shared-features/shared-f-026/screens]]](C:/dev/project-library-global/shared-features/shared-f-026/screens.md) | new | policies_create | yes |
| 26 | policies.PolicyEditorForm | 16 | f-026 | [[[default:shared-features/shared-f-026/screens]]](C:/dev/project-library-global/shared-features/shared-f-026/screens.md) | new | policies_publish | yes |
| 27 | public_pages.PolicyForm | 16 | f-026 | [[[default:shared-features/shared-f-026/screens]]](C:/dev/project-library-global/shared-features/shared-f-026/screens.md) | new | public_policy | yes |
| 28 | settings.LegalPagesTab | 16 | f-026 | [[[default:shared-features/shared-f-026/screens]]](C:/dev/project-library-global/shared-features/shared-f-026/screens.md) | new | policies_create | yes |
| 29 | settings.LegalAckTab | 16 | f-026 | [[[default:shared-features/shared-f-026/screens]]](C:/dev/project-library-global/shared-features/shared-f-026/screens.md) | new | settings_legal_ack | yes |
~~~~

## Conflicts

- `C:\dev\project-library-global\specifications-global\spec-anvil-spec-table.md` > 2.3 Button Hierarchy and `C:\dev\project-library-global\shared-features\shared-f-016\screens.md` > MergeForm: Cancel is outlined in the specification table and a text button on MergeForm, PolicyListForm and LegalPagesTab
- `C:\dev\project-library-global\shared-features\shared-f-026\specification.md` > 2. Server functions and `C:\dev\project-library-global\shared-features\shared-f-004\specification.md`: get_legal_acknowledgement is for Owner and Manager; the legal_ack tab and the LegalAckTab screen are for the Owner only
- `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\usage-guide.md` > 6. Navigation layouts and `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings: The usage guide says that what a page must show at every width never stands only in the top app bar; finding f-010-35 keeps the controls in the bar and has the theme show it at every width

## Out of date

- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > How to read it: Its theme usage line says the whole inventory; the step configuration and test DC-16 say every component that usage-guide.md names

## Considered and left out

- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\application-schema.md`: The review changes no schema; ask for a table where a Data row is in doubt

## On the reading list and not quoted

- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\threat-model.md`: governs: ticket 12; governs: ticket 13; governs: ticket 14; governs: ticket 16
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-architecture-reference.md`: governs: ticket 12; governs: ticket 13; governs: ticket 14; governs: ticket 16
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\features\mb-1-fda-f-016-a\mb-1-fda-f-016-a-readme.md`: feature f-016 (ticket 12); feature f-016 (ticket 13); feature f-016 (ticket 14)
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\12-f-016-contacts-and-timeline.md`: ticket 12; uses: ticket 13; uses: ticket 14; uses: ticket 16
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\13-f-016-leads-and-stages.md`: ticket 13; uses: ticket 14
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\14-f-016-import-and-merge.md`: ticket 14
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\16-f-026-policies-and-consent.md`: ticket 16
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\ticket-list.md`: the run's tickets
- `C:\dev\project-library-global\adr-global\adr-single-contacts-table.md`: governs: f-016
- `C:\dev\project-library-global\docs-platform\authoritative-schema.md`: governs: f-016; governs: f-026
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-data-table-creation.md`: governs: f-016; governs: f-026
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-server-function.md`: governs: f-016; governs: f-026
- `C:\dev\project-library-global\security-global\threat-models\sec-data-exfiltration-bulk-export.md`: governs: f-016
- `C:\dev\project-library-global\security-global\threat-models\sec-insecure-direct-object-reference.md`: governs: f-016
- `C:\dev\project-library-global\shared-features\shared-f-016\shared-f-016-readme.md`: feature f-016 (ticket 12); feature f-016 (ticket 13); feature f-016 (ticket 14)
- `C:\dev\project-library-global\shared-features\shared-f-016\shared-f-016-schema.md`: built from: ticket 12; feature f-016 (ticket 12); built from: ticket 13; feature f-016 (ticket 13); built from: ticket 14; feature f-016 (ticket 14)
- `C:\dev\project-library-global\shared-features\shared-f-016\tests.md`: tested by: ticket 12; feature f-016 (ticket 12); varies: f-016; tested by: ticket 13; feature f-016 (ticket 13); tested by: ticket 14; feature f-016 (ticket 14)
- `C:\dev\project-library-global\shared-features\shared-f-020\decisions\adr-lead-capture-simultaneous-creation.md`: governs: f-016
- `C:\dev\project-library-global\shared-features\shared-f-026\decisions\adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture.md`: governs: f-026
- `C:\dev\project-library-global\shared-features\shared-f-026\research.md`: feature f-026 (ticket 16)
- `C:\dev\project-library-global\shared-features\shared-f-026\shared-f-026-readme.md`: feature f-026 (ticket 16)
- `C:\dev\project-library-global\shared-features\shared-f-026\shared-f-026-schema.md`: built from: ticket 16; feature f-026 (ticket 16)
- `C:\dev\project-library-global\specifications-global\spec-regulatory-compliance-baseline.md`: governs: f-016; governs: f-026
- `C:\dev\project-library-global\specifications-global\spec-security.md`: governs: f-016; governs: f-026
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-explainer.md`: the step's own file; named in the text of Step 23
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-learnings.md`: the step's own file
- `C:\pdlf\pdlf-library\specifications-local\spec-artifact-handover.md`: governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-bft.md`: the step's BFT checkpoint
- `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md`: how every step runs; governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-skill-context-pack.md`: governs: Step 23; inputs: Context pack
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\test-plan.md`: tested by: ticket 12; tested by: ticket 13; tested by: ticket 14; tested by: ticket 16
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\features\mb-1-fda-f-016-a\tests.md`: tested by: ticket 12; feature f-016 (ticket 12); tested by: ticket 13; feature f-016 (ticket 13); tested by: ticket 14; feature f-016 (ticket 14)
- `C:\dev\project-library-global\shared-features\shared-f-026\tests.md`: tested by: ticket 16; feature f-026 (ticket 16)
