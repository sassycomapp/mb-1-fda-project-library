---
title: "mb-1-fda-c23-app1-task-04-extract"
doc-id: "mb-bb1996a2"
updated: "2027-01-01"
type: record
aliases: ["mb-bb1996a2"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Task: 23 mb-1-fda app1 --ticket 07 --ticket 09 --ticket 17 --ticket 22 --ticket 29
- Step 23, task 04: Settings, Vault, AI and email: f-004, f-002, f-022, f-018 (6 forms). The review sections of f-004, f-002, f-022 and f-018. Every new and changed form of those four features; no other feature and no findings on DESIGN.md. Finding f-010-35 stands as recorded; review the forms as the layouts are once it is corrected, with the top app bar at every width, and write no second finding for the missing bar.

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

Lines 19 to 22. UF-02, UF-04, UF-05

~~~~
| UF-02 Set up the business (CF-2) | Owner | Wizard at first sign-in: language, business profile, AI helper, tone, services, lead rules, team and calendars, channels, storage, approval, follow-up, legal, website code, contact import; optional steps can be skipped and resumed (40) | The instance is live |
| UF-03 Manage the team | Owner, Manager | Invite, change role, deactivate; the Owner reads the audit trail (06) | The person has the right access |
| UF-04 Change settings | Owner, Manager | Settings, one tab for each subject: profile, colours, language, email, channels, booking, legal pages (07, 08, 16, 17) | Saved and audited |
| UF-05 Store a key | Owner | Fresh sign-in, open the Vault, enter a key (09, 22) | The key is stored and never shown again |
~~~~

### 12. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\user-flows.md` > Day to day

Lines 41 to 41. UF-21

~~~~
| UF-21 Run the calendar | Team | Set services and hours, view the calendar, book, mark completed or no-show, connect Google Calendar (15, 18, 20, 21) | Bookings are current |
~~~~

## Considered and left out

- `C:\dev\project-library-global\shared-features\shared-f-018\specification.md`: Team inbox: no form here

## On the reading list and not quoted

- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\requirement-index.md`: inputs: Requirement index
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\threat-model.md`: governs: ticket 07; governs: ticket 09; governs: ticket 17; governs: ticket 22; governs: ticket 29
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-architecture-reference.md`: governs: ticket 07; governs: ticket 09; governs: ticket 17; governs: ticket 22; governs: ticket 29
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\07-f-004-settings-and-business-profile.md`: ticket 07; uses: ticket 09
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\09-f-002-vault.md`: ticket 09; uses: ticket 17; uses: ticket 22
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\17-f-018-2-email-sending.md`: ticket 17; uses: ticket 29
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\22-f-022-ai-key-layer-and-helper.md`: ticket 22
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\29-f-018-1-email-receiving.md`: ticket 29
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\ticket-list.md`: the run's tickets
- `C:\dev\project-library-global\adr-global\adr-amazon-ses-email-and-crm.md`: governs: ticket 17; governs: f-018
- `C:\dev\project-library-global\adr-global\adr-fair-use-limits.md`: governs: f-018; governs: f-022
- `C:\dev\project-library-global\adr-global\adr-onboarding-vs-settings-boundary.md`: governs: f-004
- `C:\dev\project-library-global\adr-global\adr-payment-security-boundary-vault.md`: governs: f-002
- `C:\dev\project-library-global\adr-global\adr-real-time-and-background-tasks.md`: governs: f-002
- `C:\dev\project-library-global\docs-platform\authoritative-schema.md`: governs: f-004; governs: f-002; governs: f-018; governs: f-022
- `C:\dev\project-library-global\policy-global\pol-anvil-first-development.md`: governs: f-002
- `C:\dev\project-library-global\security-global\cloud\sec-email-service-trust-boundary.md`: governs: f-018
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-data-table-creation.md`: governs: f-004; governs: f-002; governs: f-018; governs: f-022
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-server-function.md`: governs: f-004; governs: f-002; governs: f-018; governs: f-022
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-third-party-integration.md`: governs: f-018; governs: f-022
- `C:\dev\project-library-global\security-global\secrets\sec-ai-agent-secret-visibility.md`: governs: f-002
- `C:\dev\project-library-global\security-global\secrets\sec-master-encryption-key-protection.md`: governs: f-002
- `C:\dev\project-library-global\security-global\secrets\sec-secret-access-audit.md`: governs: f-002
- `C:\dev\project-library-global\security-global\secrets\sec-secret-exposure-response.md`: governs: f-002
- `C:\dev\project-library-global\security-global\secrets\sec-secret-rotation-policy.md`: governs: f-002
- `C:\dev\project-library-global\security-global\threat-models\sec-inbound-messaging-providers.md`: governs: f-018
- `C:\dev\project-library-global\security-global\threat-models\sec-injection-unsafe-input.md`: governs: f-004; governs: f-022
- `C:\dev\project-library-global\shared-features\shared-f-002\research.md`: feature f-002 (ticket 09)
- `C:\dev\project-library-global\shared-features\shared-f-002\shared-f-002-readme.md`: feature f-002 (ticket 09)
- `C:\dev\project-library-global\shared-features\shared-f-002\shared-f-002-schema.md`: built from: ticket 09; feature f-002 (ticket 09)
- `C:\dev\project-library-global\shared-features\shared-f-004\shared-f-004-readme.md`: feature f-004 (ticket 07)
- `C:\dev\project-library-global\shared-features\shared-f-004\shared-f-004-schema.md`: built from: ticket 07; feature f-004 (ticket 07)
- `C:\dev\project-library-global\shared-features\shared-f-018\research.md`: feature f-018 (ticket 17); feature f-018 (ticket 29)
- `C:\dev\project-library-global\shared-features\shared-f-018\shared-f-018-readme.md`: feature f-018 (ticket 17); feature f-018 (ticket 29)
- `C:\dev\project-library-global\shared-features\shared-f-018\shared-f-018-schema.md`: built from: ticket 17; feature f-018 (ticket 17); built from: ticket 29; feature f-018 (ticket 29)
- `C:\dev\project-library-global\shared-features\shared-f-022\research.md`: feature f-022 (ticket 22)
- `C:\dev\project-library-global\shared-features\shared-f-022\shared-f-022-readme.md`: feature f-022 (ticket 22)
- `C:\dev\project-library-global\shared-features\shared-f-022\shared-f-022-schema.md`: built from: ticket 22; feature f-022 (ticket 22)
- `C:\dev\project-library-global\specifications-global\spec-client-instance-hosting.md`: governs: f-002
- `C:\dev\project-library-global\specifications-global\spec-regulatory-compliance-baseline.md`: governs: f-002
- `C:\dev\project-library-global\specifications-global\spec-security.md`: governs: f-004; governs: f-002; governs: f-018; governs: f-022
- `C:\dev\project-library-global\test-suite\ts-method.md`: governs: f-002
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-explainer.md`: the step's own file; named in the text of Step 23
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-learnings.md`: the step's own file
- `C:\pdlf\pdlf-library\specifications-local\spec-artifact-handover.md`: governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-bft.md`: the step's BFT checkpoint
- `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md`: how every step runs; governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-skill-context-pack.md`: governs: Step 23; inputs: Context pack
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\test-plan.md`: tested by: ticket 07; tested by: ticket 09; tested by: ticket 17; tested by: ticket 22; tested by: ticket 29
- `C:\dev\project-library-global\shared-features\shared-f-002\tests.md`: tested by: ticket 09; feature f-002 (ticket 09)
- `C:\dev\project-library-global\shared-features\shared-f-004\tests.md`: tested by: ticket 07; feature f-004 (ticket 07)
- `C:\dev\project-library-global\shared-features\shared-f-008\tests.md`: tested by: ticket 17
- `C:\dev\project-library-global\shared-features\shared-f-018\tests.md`: tested by: ticket 17; feature f-018 (ticket 17); tested by: ticket 29; feature f-018 (ticket 29)
- `C:\dev\project-library-global\shared-features\shared-f-022\tests.md`: tested by: ticket 22; feature f-022 (ticket 22)
