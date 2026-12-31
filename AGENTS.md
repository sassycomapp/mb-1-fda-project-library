---
title: "AGENTS"
updated: "2026-12-31"
doc-id: "mb-a0d92845"
---
# AGENTS.md — mb-1-fda project library

This file adds the rules for this project library. The global rules in `~/.claude/CLAUDE.md` and `C:\mybizz\mybizz-os-docs\os-reference-docs\projects-reference.md` apply in full.

## What this library is

The project library of Mybizz-FDA (`mb-1-fda`), the Mybizz Front Desk Assistant, an AI front desk for consulting businesses and service businesses. It holds every document, decision and PDLF record of the project. It holds no application code. It is a public repository. Its folders and main documents are listed in `mb-1-fda-project-library-readme.md`.

The project has App 1, App 2 and App 3, and is managed by `mb-5-mgmt` (`spec-five-app-architecture-model.md` in `project-library-global`):

- `mb-1-fda-app1`, App 1, the development workspace. All feature work happens here.
- `mb-1-fda-app2`, App 2, `master_template`, a clone of App 1's approved code.
- `mb-1-fda-app3`, App 3, `blank_client_template`, the client app every client instance runs.
- `mb-1-fda-deploy`, the release image definition. A GitHub repository only, never an Anvil app.
- App 4, each client's own instance: a container running the release image, on a Mybizz Hetzner application server, with its own database in Mybizz's Ubicloud service.
- App 5, `mb-5-mgmt`, the Mybizz management app: one app shared by every project, in its own project folder `C:\dev\dev-mb-5-mgmt\`.

## Rules

1. **`anvil.yaml` is changed only by the `anvil-yaml` skill.** David then checks the listed changes and resolves the schema in Anvil.
2. **Code and documents are never mixed.** Documents go here. Code goes in the app folders, and only during building.
3. **No application is ever multi-tenant.** One app and one database per client, always.
4. **Only this project's own repositories are saved in a run.** In a PDLF run the Orchestrator saves them with `pdlf-commit.sh`, and in no other way. David saves everything else with `commit-all.sh`; App 2 and release tags are David's. A PDLF run closes each step itself and stops for David at its planned stops.
5. **Only the Librarian searches.** The Librarian looks first in the project's saved Librarian files, `pdlf-outputs\{step}\librarian\` of every step, then in the catalogue, then in GBrain with `search`. In a PDLF task the worker and the QC work from the Librarian's files, the job sheet and the documents the job sheet names under `full` (`spec-execution-discipline`).
6. **Write with approval.** David's word to start or continue a PDLF run is the permission up to the next planned stop. Outside a run, one approval covers a whole named list of files until that work is done. A removal is always asked separately. Auto mode is never used.
7. **Nothing secret is committed.** This repository is public. No key, password, token or client data is ever written here.
8. **Every document goes in its folder.** `mb-1-fda-project-library-readme.md` says what belongs in each. A document with no folder goes in `wip\` until it has one.
9. **A skill's output goes to the skill's own place.** Inside a PDLF step, a copy also goes to `pdlf-outputs\{step}\`. Outside a PDLF step, a skill's report goes to `reports-local\{family}\`.
10. **Reference material is never committed.** A reference platform's source and reference material stay in `reference-platform-local\`, which git ignores.
11. **A global feature is built from its one design.** The project's own features, and its adaptations of shared features, each have one folder in `features\` ([[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md); `projects-learnings.md`, L13): `mb-1-fda-f-nnn\` for a project feature, `mb-1-fda-f-nnn-a\` for an adaptation, holding only what the project adds. An `adr-local` records only a decision about the project as a whole.
12. **One home for every fact.** Product, brand and build facts live only in this library. Business and marketing documents live only in `data-mybizz-mgt`, in `business\` and `marketing\`. A document that needs a fact from the other side links to the fact's source document as `[[source-id:page-name]]` and never restates it. Finished marketing material, such as a post or an outreach message, is the one exception: it is written from the source when it is made and is never used as a source.
13. **The design system records choices, never values.** Every colour, font, size, spacing, shape and motion value lives in `m3-custom-theme` (`--m3x-*` tokens, colour roles, type roles). `docs-local\DESIGN.md` names choices with the theme's tokens; it never states a value. Using an Anvil canonical built-in component (`ColumnPanel`, `FlowPanel`, `GridPanel`, `LinearPanel`, `DataGrid`, `RepeatingPanel`, `Timer`, `Spacer`) where the theme has no component is not a departure and is never recorded as one.
14. **Never add forms or server modules to App 3.** Every client instance runs App 3; a change for one client is made in App 1 and released through App 2.
15. **The project's hard rules apply.** They are in section 5 of [[[mb-1-fda-project-library:docs-local/mb-1-fda-concept]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-concept.md).

## Vocabulary

- Use every domain term exactly as `project-library-global\specifications-global\GLOSSARY.md` defines it, never a synonym.
- Client = a business subscribing to Mybizz. Owner = the client's top role. "User" names a signed-in person; name the role where one role is meant.
- "Team member" for the whole team; Staff is one role.

## Where things go

| What | Where |
|---|---|
| Planned work, one file per task | `planned-work\` |
| The concept and other documents about the project as a whole | `docs-local\` |
| The domain glossary | `docs-local\GLOSSARY.md` |
| A run's design doc, test plan, access matrix and threat model | `docs-local\design\{run}\`, where `{run}` is `app{n}` or the feature's short name |
| Research on a reference platform | `docs-local\reference-platform-research.md` |
| The design system | `docs-local\DESIGN.md` |
| Standard documents | `docs-standard-local\` |
| Features and adaptations, one folder each | `features\` |
| Screen requirements | the feature folder's `screens.md`, written by PDLF Step 22 (`docstd-feature-organisation`) |
| Specifications about the project as a whole | `specifications-local\` |
| Decisions about the project as a whole | `adr-local\adr-{kebab-case-name}.md` |
| Feature tickets | `pdlf-tickets\{run}\{ticket-slug}.md` |
| Everything a PDLF step produces | `pdlf-outputs\{step}\`, named `mb-1-fda-{step}-{run}-{name}` |
| Reports from skills outside PDLF | `reports-local\{family}\{skill}-{topic}-{yyyy-mm-dd}.md` |
| Session pages | `sessions\{yyyy-mm-dd}-{short-slug}.md` |

## Agent skills

### Issue tracker

Tickets are local markdown files in `pdlf-tickets\`. See `docs\agents\issue-tracker.md`.

### Triage labels

The five standard labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs\agents\triage-labels.md`.

### Domain docs

Single context: the glossary is `docs-local\GLOSSARY.md` and the decisions are in `adr-local\`; a decision about one feature is in that feature's `decisions\`. See `docs\agents\domain.md`.
