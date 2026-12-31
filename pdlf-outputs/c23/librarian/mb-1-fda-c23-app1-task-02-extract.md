---
title: "mb-1-fda-c23-app1-task-02-extract"
doc-id: "mb-42e00607"
updated: "2027-01-01"
type: record
aliases: ["mb-42e00607"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Task: 23 mb-1-fda app1 --ticket 05
- Step 23, task 02, Signing in: f-001, LoginForm (1 form). It produces: The entry of LoginForm with its findings, corrected and completed. Its scope: auth.LoginForm only. Its review is already written, in the file f-001-as-written: it is held against the rules and corrected, not written again, with the findings of the three earlier verdicts on this form. Of that file only the sections on this form are named under full. Not SetPasswordForm, the ratings or the flows, which are task 10. Finding f-010-35 stands as recorded; review the form as the layouts are once it is corrected, with the top app bar at every width, and write no second finding for the missing bar.

## Passages

### 1. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-reference.md` > Step 23 — Design Review: Reference

Lines 20 to 28. What a review does and records

~~~~
Review only the `new` and `changed` forms, one feature at a time; the design review shows which features are finished ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Long Steps and Resuming). For each feature, items 4 to 7:

4. Run `/plan-design-review` on the feature's screen requirements and `DESIGN.md`, with the fixed answers in the configuration. Write its ratings and each gap it finds into the design review as findings.
5. Compare every element with every component of the theme, which `usage-guide.md` names in its sections 6 and 7, each with what it is for. Where another component may fit better, compare the two by their entries in `base-inventory.md`, which the Librarian supplies. For each element a better-fitting theme component would serve, write a high finding naming that component and why it fits better.
6. Check every screen requirement against the UI standards sections 12 and 13, and write each gap as a finding.
7. Give every finding its requirement, element, proposed correction and severity, by the severity table in the configuration, and say whether the correction changes what the screen does or who may use it. Ask David to rate any finding the table does not settle.
8. Change no screen requirement.

## 3. Checks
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

### 3. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-test-spec.md` > Step 23: Design review — Test Specification

Lines 14 to 18. Tests of the step that concern the entry

~~~~
| Test | Applied here |
|---|---|
| PR-01 | The entry record is complete and Step 22 is complete. |
| DC-16 | Theme usage: every element of every `new` and `changed` screen requirement was compared with every component that the theme's `usage-guide.md` names, and each better-fitting component found is a high finding. |
| Review complete | Every `new` and `changed` screen requirement in the index has its review entry; every finding has its element, proposed correction, severity and whether it changes what the screen does or who may use it. |
~~~~

### 4. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-outputs\c23\mb-1-fda-c23-app1-design-review.md` > How to read it

Lines 14 to 21. Conventions of the design review the entry belongs to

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

### 5. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\05-f-001-sign-in-and-second-factor.md` > Description

Lines 15 to 21. Ticket 05

~~~~
Sign-in with email and password, the required second factor, set-password from an invitation, password reset, sessions and limits. Builds the `send_email` seam for system emails (with the test fake of the email adapter), `check_rate`, and the audit write the later tickets use. Also builds the seams later features complete: `register_personal_data` and `is_restricted` (ticket 37), `register_summary` and `register_alert` (ticket 34), `raise_item`, `register_event` and `fire_event` (ticket 26), `reset_followup` (ticket 28) and `is_live` (ticket 40). Sets the sign-in settings of the app.

- **Feature:** f-001; folder `shared-features\shared-f-001\`
- **Forms:** auth.LoginForm, auth.SetPasswordForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** set_password, get_my_account, register_personal_data, register_summary, register_alert, raise_item, register_event, fire_event, reset_followup, is_restricted, is_live (server only, seams), sign_in
- **Tables:** users, rate_limits, activity_log
- **Depends on:** 01, 02
~~~~

### 6. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\05-f-001-sign-in-and-second-factor.md` > Description

Lines 29 to 38. Security criteria and the plan of ticket 05

~~~~
### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.
- B3 sign-in: second factor, lock after 5 failures, 30-minute idle end, fresh second factor for high-value actions.
- B9 password look-up: only a hash prefix leaves the instance.
- B14 dependencies: pinned packages, secret scan.

### From the plan

Common. Security decisions: sign-in (no self-signup, 8 to 64 characters, breach and context words refused, 15-minute lock), second factor, sessions (30 minutes, never remembered), limits (10 a minute signed out, 100 signed in), security events audited and kept 2 years. `rate_limits` holds addresses: cleared hourly. Server packages `pyotp` confirmed here.
~~~~

## Conflicts

- `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 8. Controls and Text Styles and `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 7. Colour, Roles and Layout: Item 7 of section 8 puts a guided multi-step task in the sidesheet and calls the server once at the last step; item 8 of section 7 gives sign-in a centred card, and a sign-in in two steps calls the server at each step

## No source

- How the emailed set-password link signs the user in to the application's own SetPasswordForm: which function or route takes the link Looked in: f-001 specification sections 1.3 and 2; catalogue: set-password link signs user in token; catalogue: invitation email link endpoint, with records; GBrain: set-password link signs the user in

## On the reading list and not quoted

- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\ticket-list.md`: the run's tickets
- `C:\dev\project-library-global\adr-global\adr-single-contacts-table.md`: governs: f-001
- `C:\dev\project-library-global\docs-platform\authoritative-schema.md`: governs: f-001
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-data-table-creation.md`: governs: f-001
- `C:\dev\project-library-global\security-global\requirements\sec-requirements-server-function.md`: governs: f-001
- `C:\dev\project-library-global\security-global\threat-models\sec-broken-access-control-within-instance.md`: governs: f-001
- `C:\dev\project-library-global\security-global\threat-models\sec-privilege-escalation.md`: governs: f-001
- `C:\dev\project-library-global\shared-features\shared-f-001\research.md`: feature f-001 (ticket 05)
- `C:\dev\project-library-global\shared-features\shared-f-001\shared-f-001-readme.md`: feature f-001 (ticket 05)
- `C:\dev\project-library-global\shared-features\shared-f-001\shared-f-001-schema.md`: built from: ticket 05; feature f-001 (ticket 05)
- `C:\dev\project-library-global\shared-features\shared-f-012\decisions\adr-mybizz-management-visibility.md`: governs: f-001
- `C:\dev\project-library-global\specifications-global\spec-anvil-platform-standards.md`: governs: f-001
- `C:\dev\project-library-global\specifications-global\spec-regulatory-compliance-baseline.md`: governs: f-001
- `C:\dev\project-library-global\specifications-global\spec-security-architecture.md`: governs: f-001
- `C:\dev\project-library-global\test-suite\ts-method.md`: governs: f-001
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-explainer.md`: the step's own file; named in the text of Step 23
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-learnings.md`: the step's own file
- `C:\pdlf\pdlf-library\specifications-local\spec-artifact-handover.md`: governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-bft.md`: the step's BFT checkpoint
- `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md`: how every step runs; governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-skill-context-pack.md`: governs: Step 23; inputs: Context pack
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\test-plan.md`: tested by: ticket 05
- `C:\dev\project-library-global\shared-features\shared-f-001\tests.md`: tested by: ticket 05; feature f-001 (ticket 05)
- `C:\dev\project-library-global\shared-features\shared-f-009\tests.md`: tested by: ticket 05
