---
title: "mb-1-fda-c20-app1-receipt"
updated: "2026-12-27"
doc-id: "mb-2cd824ad"
---
# Step Receipt — mb-1-fda — Step 20 — app1

Phase: C   |   Type: skill   |   Status: complete
Started: 2026-12-27 11:16:42+00   |   Completed: 2026-12-27 11:29:20+00

## What was invoked

Skill family: gstack
Skill: design-consultation
Inputs used: {"steps": ["19"]}
Model: Claude Sonnet 5.6

None

## Canonical files read

| File | Applied |
|---|---|
| c20-config, c20-reference, c20-test-spec, a01-config, spec-execution-discipline, spec-artifact-handover, spec-skill-context-pack, spec-bft, spec-postgres-ledger | Order of work, fixed answers, tests and close |
| The context pack: five-app model, the dependency ADR and threat model, anvil-first policy, pol-anvil-platform, Anvil platform standards and constraints, data-models skill, spec-ui-standards | Platform rules; the three fixed statements |
| shared-f-010 scope, specification, adr-dark-mode | Palettes, mode, who chooses, the tone section |
| design-doc.md, mb-1-fda-concept.md, GLOSSARY.md, user-flows.md, ticket-list.md, tickets 01 and 08, mybizz-brand-profile section 3 | Product context, tone, first impression |
| m3-custom-theme usage-guide, base-inventory, palettes.css | Menu style, palette names, contrast test |
| ts-catalogue DC-12, ts-method section 5 | The contrast test and its record |

## Output

Artifact: [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md)

David approved the design system and the shared tone on 2026-12-27. The tone change to project-library-global is prepared in pdlf-outputs\c20\outside\ for the Step 21 stop.

## Tests

Test evidence in `pdlf-outputs/c20`

| File | Passed | Failed | Review | Skipped | Errors |
|---|---|---|---|---|---|
| mb-1-fda-c20-app1-checks.xml | 3 | 0 | 0 | 0 | 0 |
| **Total** | **3** | **0** | **0** | **0** | **0** |

## BFT checkpoint

Level applied: full
Bones:   DESIGN.md: the theme as the only source of appearance, the choices table, the tone of text and the status colour rule. The hinge element is that no value is defined outside the theme.
Muscle:  Logic led: most choices follow from shared-f-010 scope, spec-ui-standards and the brand profile; first impression, menu style and tone were proposed and approved by David. Read and applied: spec-five-app-architecture-model, adr-dependency-based-not-multi-tenant, sec-multi-tenant-assumption-leakage, pol-anvil-first-development, spec-anvil-platform-standards, adr-anvil-platform-constraints, spec-ui-standards, shared-f-010 scope and specification, adr-dark-mode, ts-catalogue DC-12, ts-method section 5.
Nerves:  Steps 21 to 26 and 36 read DESIGN.md; the shared tone is read by Step 20 of each later product. The theme must hold the two status colour roles before the first forms.
Fat:     No restated UI standard rules and no values; the earlier sentence on Anvil standard components is left to spec-ui-standards.
Skin:    Law first, then a choices table, then tone and status colours; short enough to read in one pass.
Health:  Sound: 768 colour pairs pass and the scan is clean. Downstream worry: a screen that colours status text with the success or pending colour would fail accessibility; the DESIGN.md status rule prevents it. No technical matter of the step is open.

## Ledger row written

steps: id 27, step 20, run app1, skill gstack/design-consultation, inputs_used {"steps": ["19"]}, artifact_path [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md), synthesized false, status complete
bft_records: id 20, step_id 27, level full, the six answers above

## Close-out

Closed by the agent: session page 2026-12-27-pdlf-step-20-mb-1-fda.md; saved: the project library.

## Blockers

None

## Notes for next session

David approved DESIGN.md and the shared tone on 2026-12-27. For the Step 21 stop: put [[[mb-1-fda-project-library:pdlf-outputs/c20/outside/project-library-global/shared-features/shared-f-010/specification]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-outputs/c20/outside/project-library-global/shared-features/shared-f-010/specification.md) in place. The theme status colour roles are due before the first forms.

## Next action

Step 21
