---
title: "mb-1-fda-c23-app1-task-04-f-004-extract"
doc-id: "mb-a5d23b1d"
updated: "2027-01-01"
type: record
aliases: ["mb-a5d23b1d"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Task: 23 mb-1-fda app1 --ticket 07
- Step 23, task 04, Settings: f-004. The review section of f-004: every new and changed form of f-004 (SettingsForm and BusinessProfileTab), no other feature and no findings on DESIGN.md. Finding f-010-35 stands as recorded; review the forms as the layouts are once it is corrected, with the top app bar at every width, and write no second finding for the missing bar.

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

### 2. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Severity

Lines 49 to 55. Severity

~~~~
## Severity

| Severity | When |
|---|---|
| High | A theme-usage finding; a broken rule of `spec-ui-standards`; a flow that cannot be completed |
| Medium | A usability gap that slows or confuses the user |
| Low | A refinement |
~~~~

### 3. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Fixed answers for `/plan-design-review`

Lines 83 to 90. Each gap is a finding; nothing is edited

~~~~
| Areas to focus on | All seven design dimensions |
| Visual mock-ups, comparison board, mock-up updates, "show me what 10/10 looks like" | Skip: text only |
| Outside design voices: a second AI or a helper | No: proceed without |
| Web search | Skip |
| Each issue in the seven passes, and each unresolved design decision: which remedy | Not put to David: record it as a finding with the skill's recommended remedy, and apply nothing |
| Another round of review, or "good enough, move on" | One round; record the ratings once |
| Edits to the plan or to `DESIGN.md`, and the report section in the plan file | None: findings and ratings go to the design review, with `DESIGN.md` kept in PDLF's form |
| Items for `TODOS.md` | Skip: `TODOS.md` is not written; a real gap is a finding |
~~~~

### 4. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-reference.md` > 2. The reviews

Lines 24 to 26. The reviews record corrections and change no screen requirement

~~~~
6. Check every screen requirement against the UI standards sections 12 and 13, and write each gap as a finding.
7. Give every finding its requirement, element, proposed correction and severity, by the severity table in the configuration, and say whether the correction changes what the screen does or who may use it. Ask David to rate any finding the table does not settle.
8. Change no screen requirement.
~~~~

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > How to read it

Lines 12 to 23. How every section is written

~~~~
## How to read it

- **Reviews.** Usability: the seven passes of `/plan-design-review`, rated 0 to 10. Theme usage: every element against the whole inventory of `m3-custom-theme`. The always-available controls: UI Standards section 12. Accessibility: UI Standards section 13.
- **Review entry.** Each form lists every element, the component chosen and the better one found, or "none better", then the controls, the accessibility checks, the other checks and the answers to the points of the screen check (`check-screens.py`).
- **Findings.** Numbered by feature (`f-010-1`); the findings on `DESIGN.md` are `D-1` and on. "Changes behaviour or access" says whether the correction changes what the screen does or who may use it.
- **Severity.** High: a theme-usage finding, a broken rule of UI Standards, or a flow that cannot be completed. Medium: a usability gap that slows or confuses. Low: a refinement. A failed input without a stated message breaks UI Standards section 8 item 6 and is High. A part that UI Standards 14.1 requires and a screen requirement lacks is a broken rule. A text that spec-translation requires in the user's language, and that stays English or is cut, breaks UI Standards section 6 item 1 and is High. A rule of a feature's scope or a choice of `DESIGN.md` that a screen does not meet while the user can still finish, and a failed action without a stated message, are usability gaps.
- **Added texts and controls.** A correction that adds a text names its phrase key and English text. A correction that adds a control also gives its tooltip: the control's key with `.tooltip`, and the sentence shown in the correction.
- **The theme.** Where a finding says "seen in the theme's source", it rests on reading the code of `m3-custom-theme`, not on a running screen.
- **Changes of the theme.** A correction written "Change `m3-custom-theme`" is made and documented in the theme before any screen requirement uses what it adds, and this run proposes it without making it ([[[default:adr-global/adr-ui-customization-approach]]](C:/dev/project-library-global/adr-global/adr-ui-customization-approach.md) > Decision; [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) > 2. Theme, rule 4; for a need that is not styling the same way applies, which is the Controller's engineering reading, not the ADR's words).
- **Checked for every form:** keyboard, focus, names of icon-only buttons, error texts, contrast, target size, motion, and state not by colour alone. Focus ring, contrast and motion come from the theme (contrast is measured by test DC-12 on the running application); an entry that names no icon-only button has none. Also checked on every form: module path and package, component prefixes (spec-nomenclature section 1.6), outlined inputs, hidden passwords and no sample data. `translate_form` and writeback bindings (UI Standards sections 6 and 10) belong to the template the form builder writes; no screen requirement contradicts them. A fault of any of these is a finding.
- **Where the skill differs from a document, the document is followed.** The skill would edit the plan, ask about each gap, make pictures and diagrams and write `TODOS.md`; under the step's fixed answers each gap is a finding and nothing is edited. The skill's own task list, copied beside this review, holds one line for each finding of this review. The skill counts Roboto as a typeface to avoid; f-010 scope rule 1 and `DESIGN.md` require it. The skill leaves pass 7 unrated; it is rated here, as the step asks, and the overall figure is the lowest of passes 1 to 6.
- **Not applicable: Anvil application.** Distribution, worktrees, test-framework detection and pull-request assumptions.
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 175 to 176. The columns of a findings table

~~~~
| No | Requirement | Element | What is wrong | Rule | Proposed correction | Severity | Changes behaviour or access |
|---|---|---|---|---|---|---|---|
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Findings

Lines 211 to 211. Finding f-010-35 as recorded

~~~~
| f-010-35 | All four layouts, Elements | The top app bar (slots `app_bar_title`, `app_bar_links`, `slot_4`, `slot_2`) | The theme hides the top app bar and shows it only on narrow windows: at 980 px and narrower under `NavigationDrawerLayout`, at 600 px and narrower under `NavigationRailLayout` with the modal drawer. So on a desktop no layout shows the help videos, and the admin layout shows no tooltips switch, Dashboard button, account menu with Sign out, business name or logo. Seen in the theme's source | spec-ui-standards section 12 items 1 and 2; f-006 scope rules 6 and 12 | Change `m3-custom-theme`: both layouts show the top app bar, with its title and links slots, at every window width. On wide windows it stands above the content, beside the drawer or rail, and the content begins below it; its menu button shows only where the drawer or rail is collapsed, and never with an empty navigation slot (f-010-12). The places are then: AdminLayout, `img_logo` and `text_business_name` in `slot_4`, and `tooltip_switch`, `help_menu`, `ibtn_dashboard` and `avm_account` in `slot_2`; CustomerLayout, `img_business_logo` and `text_business_name` in `app_bar_title`, `help_menu` in `app_bar_links`; BlankLayout and ErrorLayout, `help_menu` in `app_bar_links` | High | Yes: the controls, name and logo show on wide windows |
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > Always-available controls on every layout

Lines 232 to 245. Controls on each layout once f-010-35 is corrected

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

**Language and tone.** The five languages and which of them each screen uses follow f-006 specification 1.1; the controls' texts are phrase keys. Room for German was checked on each form: the gaps are f-006-4, f-006-13 and, for the team menu, f-010-1. The English texts of the eight forms of f-010 and f-006 are short, plain and calm, as f-010 specification section 7 asks: no gap of tone.
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\DESIGN.md` > The law of this document

Lines 14 to 19. Theme law

~~~~
1. **Nothing departs from `m3-custom-theme`.** The theme rules appearance: colours, fonts, spacing, shapes, elevation, state layers, motion and its own components.
2. **This document records choices, never values.** Every value lives in the theme, exposed as design tokens and colour and type roles.
3. Every form meets [[[default:specifications-global/spec-ui-standards|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md).
4. Every element uses the theme component that serves it best, chosen from the whole inventory (UI Standards section 3).
5. Not used: `Label`, `HtmlTemplate`, `HtmlPanel`, Anvil Extras, and any component outside the theme and the application's `approved_components`.
6. Where a technical fact here differs from `mb-1-fda-architecture-reference.md`, the architecture reference is correct.
~~~~

### 10. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\DESIGN.md` > Mybizz-FDA — DESIGN

Lines 27 to 48. Choices, tone, status colours

~~~~
| Choice | Mybizz-FDA |
|---|---|
| Design system | Material Design 3 through `m3-custom-theme` |
| Typography | Roboto throughout |
| Starting palette | `professional_blue`, until the business chooses another of the theme's eight |
| Starting mode | `system`: light or dark as the device is set |
| User choice | The Owner or a Manager chooses the palette for the whole business; no user chooses a mode |
| Menu style | `standard` |
| Logo and imagery | The business's own logo, uploaded to its business profile (f-004). The application holds no imagery file of its own |
| Tone of text | As below |

Palette and mode follow [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) rules 3, 4 and 5.

## Tone of text

Clear, calm and practical. Short, plain sentences say what happened and what to do next. Friendly, never chatty. No technical jargon, no exaggeration, no pushing.

This is the tone of the English phrase texts, on the screens shared by every Mybizz product and on the screens of Mybizz-FDA.

## Status colours

The success and pending colours are an added signal only. The status word is always written beside them, and the word and every control take the theme's text and control colour roles.
~~~~

### 11. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Setting up

Lines 19 to 22. UF-02 set up, UF-04 change settings, UF-05 the way to the Vault

~~~~
| UF-02 Set up the business (CF-2) | Owner | Wizard at first sign-in: language, business profile, AI helper, tone, services, lead rules, team and calendars, channels, storage, approval, follow-up, legal, website code, contact import; optional steps can be skipped and resumed (40) | The instance is live |
| UF-03 Manage the team | Owner, Manager | Invite, change role, deactivate; the Owner reads the audit trail (06) | The person has the right access |
| UF-04 Change settings | Owner, Manager | Settings, one tab for each subject: profile, colours, language, email, channels, booking, legal pages (07, 08, 16, 17) | Saved and audited |
| UF-05 Store a key | Owner | Fresh sign-in, open the Vault, enter a key (09, 22) | The key is stored and never shown again |
~~~~

### 12. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\07-f-004-settings-and-business-profile.md` > Description

Lines 13 to 37. Ticket 07: intent, forms, tests and security criteria

~~~~
## Description

The Settings hub with one tab per feature in the product's order, the business profile and logo (business language on the Business profile tab), and settings kept as keys. Builds the `register_step` seam the setup wizard reads.

- **Feature:** f-004; folder `shared-features\shared-f-004\`
- **Forms:** settings.SettingsForm, settings.BusinessProfileTab. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** get_settings_tabs, get_business_profile, update_business_profile, upload_logo, set_platform_config (management action)
- **Tables:** business_profile, config
- **Depends on:** 06

### Acceptance tests

f-004-AT-01, f-004-AT-02, f-004-AT-03, f-004-AT-04, f-004-AT-05, f-004-AT-06, f-004-AT-09, f-004-AT-10, f-004-AT-11, f-004-AT-12, f-004-AT-14, f-004-AT-15, f-004-AT-17, f-004-AT-18

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B10 Mgmt link: Bearer token compared in constant time, TLS, named actions only, every call audited, rate limited.
- B12 role changes: server role checks, rank limits, fresh second factor, audit row, one Owner always.

### From the plan

Common. Data: business profile and settings, kept for the life of the instance. Every save audited, never a credential. Export duty: CSV (ticket 36).
~~~~

### 13. `C:\dev\project-library-global\shared-features\shared-f-004\tests.md` > shared-f-004 — Acceptance tests

Lines 13 to 20. Acceptance tests of the tabs, roles and Return to setup

~~~~
| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-004-AT-01 | An `mb-3-cs` instance, signed in as Owner | Open Settings | The `mb-3-cs` tabs of specification 1.2 show, in order, and no other | 1, 2 | LG |
| f-004-AT-02 | An instance of each product | `get_settings_tabs` as Owner | The tabs returned are the product's tabs of 1.2 | 2 | BR |
| f-004-AT-03 | Signed in as Manager | Open Settings, then call the Payment gateways tab's read function directly | Only the Manager tabs of 1.2 show; the direct call is refused with `not_allowed` | 3 | SC |
| f-004-AT-04 | Signed in as Admin, then as Staff | Look for Settings; call `get_settings_tabs` | No menu item; the call is refused with `not_allowed` | 3 | SC |
| f-004-AT-05 | Signed in as Owner | Change the business name | One `setting_changed` row holds the old and new name | 4 | SC |
| f-004-AT-06 | The setup wizard in progress | Open Business profile from the wizard | "Return to setup" shows and returns to the wizard | 5 | LG |
~~~~

### 14. `C:\dev\project-library-global\shared-features\shared-f-004\tests.md` > shared-f-004 — Acceptance tests

Lines 23 to 25. Refused fields and logo files

~~~~
| f-004-AT-09 | An empty business profile | Save without a business name, with phone `0123` and time zone `London` | Refused: `field_invalid` for each of the three fields, with its message | 9 | BR |
| f-004-AT-10 | Every required field set | Run `business_profile_complete` | It passes | 9 | BR |
| f-004-AT-11 | The Business profile tab | Upload an SVG file, then a 3 MB PNG | Refused with `file_type`, then `file_too_large` | 10 | SC |
~~~~

### 15. `C:\dev\project-library-global\shared-features\shared-f-004\tests.md` > shared-f-004 — Acceptance tests

Lines 31 to 32. Five languages; every field saved and read

~~~~
| f-004-AT-17 | Settings | Open every tab in each of the five languages | Every tab name, label, tooltip and message is in that language | — | LG |
| f-004-AT-18 | Signed in as Owner | Save a valid value in every field of rule 8, then read the profile | `get_business_profile` returns every value as saved; `business_identity()` returns the name, logos, contact details, address and time zone | 8 | BR |
~~~~

## Considered and left out

- `C:\dev\project-library-global\adr-global\adr-onboarding-vs-settings-boundary.md`: Locks currency and tax fields of other products; neither form of Mybizz-FDA shows one
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\threat-model.md`: Server controls; the screen-facing role and upload rules are quoted from f-004

## On the reading list and not quoted

- `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md`: inputs: Theme documentation
- `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\usage-guide.md`: inputs: Theme documentation
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md`: inputs: Requirement index
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-architecture-reference.md`: governs: ticket 07
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\ticket-list.md`: the run's tickets
- `C:\dev\project-library-global\docs-platform\authoritative-schema.md`: governs: f-004
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-data-table-creation.md`: governs: f-004
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-server-function.md`: governs: f-004
- `C:\dev\project-library-global\security-global\threat-models\sec-injection-unsafe-input.md`: governs: f-004
- `C:\dev\project-library-global\shared-features\shared-f-004\scope.md`: built from: ticket 07; feature f-004 (ticket 07)
- `C:\dev\project-library-global\shared-features\shared-f-004\screens.md`: built from: ticket 07; feature f-004 (ticket 07)
- `C:\dev\project-library-global\shared-features\shared-f-004\shared-f-004-readme.md`: feature f-004 (ticket 07)
- `C:\dev\project-library-global\shared-features\shared-f-004\shared-f-004-schema.md`: built from: ticket 07; feature f-004 (ticket 07)
- `C:\dev\project-library-global\shared-features\shared-f-004\specification.md`: built from: ticket 07; feature f-004 (ticket 07)
- `C:\dev\project-library-global\specifications-global\spec-security.md`: governs: f-004
- `C:\dev\project-library-global\specifications-global\spec-translation.md`: governs: f-004
- `C:\dev\project-library-global\specifications-global\spec-ui-standards.md`: governs: Step 23; inputs: UI rules; canonical folders: project-library-global; governs: f-004
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-explainer.md`: the step's own file; named in the text of Step 23
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-learnings.md`: the step's own file
- `C:\pdlf\pdlf-library\specifications-local\spec-artifact-handover.md`: governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-bft.md`: the step's BFT checkpoint
- `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md`: how every step runs; governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-skill-context-pack.md`: governs: Step 23; inputs: Context pack
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\test-plan.md`: tested by: ticket 07
