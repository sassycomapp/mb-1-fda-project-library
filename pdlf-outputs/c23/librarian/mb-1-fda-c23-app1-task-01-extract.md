---
title: "mb-1-fda-c23-app1-task-01-extract"
doc-id: "mb-3192397e"
updated: "2026-12-31"
type: record
aliases: ["mb-3192397e"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Task: 23 mb-1-fda app1 --ticket 01 --ticket 03 --ticket 04 --ticket 08
- Step 23, task 01: the frame, f-010, f-006 and DESIGN.md (8 forms). Hold the written design review against the rules and correct and complete the frame, the table of all features, the findings on DESIGN.md and the sections of f-010 and f-006; move the f-001 section unchanged to a file of its own.

## Passages

### 1. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-test-spec.md` > Step 23: Design review — Test Specification

Lines 10 to 20. What the step must prove

~~~~
**Proves:** Every new or changed screen requirement was reviewed for usability, theme usage, accessibility and the always-available controls, and every finding is recorded with its severity.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\c23\`; every result is recorded in `{slug}-c23-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | The entry record is complete and Step 22 is complete. |
| DC-16 | Theme usage: every element of every `new` and `changed` screen requirement was compared with the whole inventory, and each better-fitting component found is a high finding. |
| Review complete | Every `new` and `changed` screen requirement in the index has its review entry; every finding has its element, proposed correction, severity and whether it changes what the screen does or who may use it. |

**On failure:** The missing review entries are written before the step ends.
~~~~

## Conflicts

- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-architecture-reference.md` > 9. Navigation and `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements: Team layout and links: the reference gives a rail on wide and a drawer on narrow screens with eight links; the AdminLayout requirement gives a drawer on all widths with twelve links
- `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 12. Always-Available Controls and `C:\dev\project-library-global\shared-features\shared-f-010\screens.md`: UI Standards says a server-served page sits on no layout; the BlankLayout requirement says it frames the web form and chat, which the requirement index lists as server-served pages

## Considered and left out

- `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md`: The review is already written and the design review skill is not run again; 78,000 characters
- `C:\dev\project-library-global\shared-features\shared-f-001\screens.md`: f-001 is moved unchanged and not judged in this task

## On the reading list and not quoted

- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\threat-model.md`: governs: ticket 01; governs: ticket 03; governs: ticket 04; governs: ticket 08
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\01-f-010-layouts-and-palettes.md`: ticket 01; uses: ticket 03; uses: ticket 04; uses: ticket 08
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\03-f-006-1-tooltips-and-switch.md`: ticket 03
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\04-f-006-3-help-video-menu.md`: ticket 04
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\08-f-010-palette-selector.md`: ticket 08
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\pdlf-tickets\app1\ticket-list.md`: the run's tickets
- `C:\dev\project-library-global\adr-global\adr-supported-languages.md`: governs: f-006
- `C:\dev\project-library-global\docs-standard-global\docstd-screens-model.md`: governs: f-006
- `C:\dev\project-library-global\shared-features\shared-f-006\shared-f-006-readme.md`: feature f-006 (ticket 03); feature f-006 (ticket 04)
- `C:\dev\project-library-global\shared-features\shared-f-006\shared-f-006-schema.md`: built from: ticket 03; feature f-006 (ticket 03); feature f-006 (ticket 04)
- `C:\dev\project-library-global\shared-features\shared-f-010\decisions\adr-dark-mode.md`: governs: f-010
- `C:\dev\project-library-global\shared-features\shared-f-010\shared-f-010-readme.md`: feature f-010 (ticket 01); feature f-010 (ticket 08)
- `C:\dev\project-library-global\shared-features\shared-f-010\shared-f-010-schema.md`: built from: ticket 01; feature f-010 (ticket 01); built from: ticket 08; feature f-010 (ticket 08)
- `C:\dev\project-library-global\specifications-global\spec-security.md`: governs: f-010; governs: f-006
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md`: the step's own file; named in the text of Step 23
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-explainer.md`: the step's own file; named in the text of Step 23
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-learnings.md`: the step's own file
- `C:\pdlf\app-factory\phase-c-design-and-plan\c23-reference.md`: the step's own file; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-artifact-handover.md`: governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-bft.md`: the step's BFT checkpoint
- `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md`: how every step runs; governs: Step 23; named in the text of Step 23
- `C:\pdlf\pdlf-library\specifications-local\spec-skill-context-pack.md`: governs: Step 23; inputs: Context pack
- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\test-plan.md`: tested by: ticket 01; tested by: ticket 03; tested by: ticket 04; tested by: ticket 08
- `C:\dev\project-library-global\shared-features\shared-f-006\tests.md`: tested by: ticket 03; feature f-006 (ticket 03); tested by: ticket 04; feature f-006 (ticket 04)
- `C:\dev\project-library-global\shared-features\shared-f-010\tests.md`: tested by: ticket 01; feature f-010 (ticket 01); tested by: ticket 08; feature f-010 (ticket 08)
