---
title: "mb-1-fda-c23-app1-question-appbar-rules-extract"
doc-id: "mb-fcb9ca4b"
updated: "2027-01-01"
type: record
aliases: ["mb-fcb9ca4b"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, run app1: every rule that decides the correction of f-010-35: where the controls stand, what may change in the app and in m3-custom-theme, and by whom

## Passages

### 1. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 12. Always-Available Controls

Lines 164 to 171. The three controls, which layout holds which

~~~~
1. Three controls are always available. **Help videos** shows on every page. **Tooltips on/off** shows for every signed-in user, on the admin layout and, where customers sign in, on the customer layout; a visitor has no saved preference. **Dashboard** shows for team members only, on the admin layout; a customer or visitor has no dashboard:
   - **Tooltips on/off:** switches tooltips on or off for the signed-in user. The choice is saved in the user's preferences and applies on every page.
   - **Help videos:** opens a menu listing a help video link for every process on the current page. The menu has a switch to show all help videos or only those of the current page. Each video plays in the user's language, as [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) sets out.
   - **Dashboard:** opens the dashboard.
2. The controls live in the layout forms: the admin layout holds all three; the customer, blank and error layouts hold Help videos; the customer layout also holds Tooltips on/off where customers sign in. A server-served page, which sits on no layout, holds a link to its help video.
3. Every actionable component has a tooltip. The tooltip is a phrase key, and it shows only while the user has tooltips switched on.
4. The dashboard shows each user only what that user's role may see, as the application's access matrix sets out.
5. The dashboard has a clear **Return** button that takes the user back to the page the dashboard was opened from.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-006\scope.md` > Help

Lines 38 to 38. f-006 rule 6

~~~~
6. Pages show the always-available controls of [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) section 12: the help video menu on every page, the tooltips switch for every signed-in user, and the dashboard link for team members only.
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-006\scope.md` > Help

Lines 45 to 45. f-006 rule 15

~~~~
15. Team members and Customers each have their own tooltips switch. It changes nothing for any other user.
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-006\scope.md` > Ease of use

Lines 49 to 50. Way back on every page; German length

~~~~
12. Every workflow follows the natural order of the task, and no page leaves a user without guidance or a way back.
13. Layouts allow text up to 40% longer than English and are checked in German, the longest of the five.
~~~~

### 5. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 3. Components

Lines 31 to 31. Full theme; TopAppBar is one of its components

~~~~
1. **Design from the full theme.** Each element of a screen uses the `m3-custom-theme` component that serves it best, chosen from the whole component set (for example Chip, Tabs, Dialog, Snackbar, FloatingActionButton, ListItem, TopAppBar, NavigationBar, ButtonGroup, Badge, LoadingIndicator). A plainer component is never used where a better-fitting theme component exists.
~~~~

### 6. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 7. Colour, Roles and Layout

Lines 111 to 112. Layouts are built on the two theme layouts; no pixel breakpoints

~~~~
5. Every page form sits on a layout form from the application's `layouts` package. Every layout form is built on a theme layout: `NavigationDrawerLayout` or `NavigationRailLayout`.
6. Responsive behaviour is set per container with `wrap_on`, as [[[default:adr-global/adr-responsive-behaviour-mechanism]]](C:/dev/project-library-global/adr-global/adr-responsive-behaviour-mechanism.md) sets out. No form uses pixel breakpoints.
~~~~

### 7. `C:\dev\project-library-global\adr-global\adr-ui-customization-approach.md` > The theme with controlled customization

Lines 25 to 32. What an application may customise; where an unmet need is met

~~~~
`m3-custom-theme` is the foundation. An application customises its interface only by these means:

1. **Palette choice** — an application chooses one of the theme's palettes; the palette sets every colour, in light and dark mode.
2. **Theme roles** — components are styled with the roles the theme defines, set in the form template.
3. **Native layouts** — every layout shell is `NavigationRailLayout` or `NavigationDrawerLayout` ([[[default:adr-global/adr-htmltemplate-use|HTMLTemplate Use]]](C:/dev/project-library-global/adr-global/adr-htmltemplate-use.md)).
4. **Component composition** — complex interfaces are built by composing theme components, never by replacing them.

A styling need the theme cannot meet is met by changing `m3-custom-theme` itself, so every application receives it. An application's own `theme.css` holds no brand styling.
~~~~

### 8. `C:\dev\project-library-global\adr-global\adr-ui-customization-approach.md` > Consequences

Lines 39 to 41. A theme change reaches every application

~~~~
- A brand is expressed by its palette, never by application-specific CSS.
- No external UI framework: everything stays within Anvil's native capabilities.
- A change of the theme reaches every application that depends on it.
~~~~

### 9. `C:\dev\project-library-global\adr-global\adr-anvil-extras-exclusion.md` > Decision

Lines 29 to 32. A component the theme lacks

~~~~
**Native M3 components** provided by `m3-custom-theme` are the only permitted UI components. If a required component is not available in the theme, it must be:
1. Composed from available M3 primitives (for example, a footer from Cards and Links)
2. Built as a Custom Component using native M3 components
3. Rejected as out of scope if composition is not feasible
~~~~

### 10. `C:\dev\project-library-global\shared-features\shared-f-010\scope.md` > Rules

Lines 21 to 21. f-010 rule 1: theme only

~~~~
1. Every screen is built with `m3-custom-theme` (package `m3`) only. Every colour, type size, spacing, shape, elevation and motion value comes from the theme; no form holds its own; the type family is Roboto ([[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md); [[[default:adr-global/adr-ui-customization-approach]]](C:/dev/project-library-global/adr-global/adr-ui-customization-approach.md)).
~~~~

### 11. `C:\dev\project-library-global\shared-features\shared-f-010\scope.md` > Limits

Lines 33 to 34. The theme is the theme project's; the layouts package is f-010's

~~~~
- The theme itself, its tokens and its palettes' colour values are `m3-custom-theme`'s.
- The public website's header style is f-027's; a page layout that one feature describes is that feature's own; the `layouts` package is otherwise f-010's.
~~~~

### 12. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\AGENTS.md` > Rules

Lines 37 to 37. Project rule on design values

~~~~
13. **The design system records choices, never values.** Every colour, font, size, spacing, shape and motion value lives in `m3-custom-theme` (`--m3x-*` tokens, colour roles, type roles). `docs-local\DESIGN.md` names choices with the theme's tokens; it never states a value. Using an Anvil canonical built-in component (`ColumnPanel`, `FlowPanel`, `GridPanel`, `LinearPanel`, `DataGrid`, `RepeatingPanel`, `Timer`, `Spacer`) where the theme has no component is not a departure and is never recorded as one.
~~~~

### 13. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\m3-custom-theme.md` > 3. Fixed decisions

Lines 31 to 33. Theme released from master; who receives it; push to GitHub and Anvil

~~~~
4. **One version, on `master`.** Apps depend on the theme's `master` branch, which holds only the released theme, so every app always has the current theme. The release is named `v2.0.0` in `CHANGELOG.md`, clearly separate from upstream's `v1.x`; no git tag is used.
5. **GitHub and Anvil are two separate remotes.** The Anvil app (`UGGJBAZUZ74XZ7VU`) is not linked to the GitHub repo, so a push to GitHub does not reach Anvil. The local repo has two remotes: `origin` (GitHub) and `anvil` (`ssh://sassycomapp%40gmail.com@anvil.works:2222/UGGJBAZUZ74XZ7VU.git`). A release is pushed to GitHub, then to Anvil: `git push origin master && git push anvil master`. GitHub holds the source of record. An edit made in the Anvil editor is fetched from `anvil` and merged before the next push.
6. **Branches**: `master` is the working branch and is always releasable, because the Anvil editor reads and commits to `master` only. All work is committed to `master`. Only upstream merges use their own branch, `upstream-sync`. After any edit made in the Anvil editor, run `git pull` before the next commit.
~~~~

### 14. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\m3-custom-theme.md` > 6.3 Upstream files

Lines 89 to 92. How base files such as theme.css and the layouts may be edited

~~~~
- The base files stay as they are unless a change is needed. Prefer extending or adding a variant in a new file.
- Every edit to a base file is marked in the file with a `/* m3x: reason */` comment (or `# m3x: reason` in Python) and logged in `docs/upstream-edits.md` with the file name and the reason. This is what makes upstream merges manageable (Section 5.2).
- Do not reformat or reorder base files. Formatting changes create merge conflicts.
- Never edit the theme's own files through the Anvil editor. That means everything under `_Components`, `Layouts`, `_utils` and `theme`. The editor commits straight to `master` and writes the change into the base file (this happened once with a tooltip on `RadioButton`). Theme files are changed only in the repo files, by commit. The editor is used to run and look at `Form1`.
~~~~

### 15. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\m3-custom-theme.md` > 6.7 Layout

Lines 130 to 130. Build on the existing navigation layouts

~~~~
- Build on the existing navigation layouts. Do not rewrite them.
~~~~

### 16. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\m3-custom-theme.md` > 6. Rules

Lines 141 to 158. Tests and release of a theme change

~~~~
### 6.9 Testing (before every commit to `master`)

1. The component appears in the demo form in every variant and state.
2. It looks correct in light and dark.
3. It works at compact, medium and expanded widths.
4. It is usable by keyboard, with a visible focus state.
5. Contrast is sufficient for text and icons. Colour is not the only status signal.
6. Icon-only controls have labels.
7. Python events fire correctly, including loading and error states.
8. The component works inside a real Anvil page, not only in the demo form.
9. Existing components in the demo form are unchanged (regression check).

### 6.10 Documentation and release

- Every new Role, component, property, event and CSS class is documented before merge.
- Keep `CHANGELOG.md` in the same format as the base's, with an entry per release.
- Versioning is semantic: `v2.0.0`, `v2.1.0`, `v3.0.0`. A breaking change to a component's API requires a major version bump.
- The release checklist: every demo-form check passes, `CHANGELOG.md` is updated, `docs/upstream-edits.md` is current, and the commit is pushed to `master` on GitHub and Anvil.
~~~~

### 17. `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md` > Writing Outside the Project's Folder

Lines 263 to 276. Who writes outside the project folder, and how the theme files would be put in place

~~~~
## Writing Outside the Project's Folder

`project-library-global` is the hub every project starts from, and a project's workspace may write there. What serves several products, and every correction of a shared document, is written in its place there, directly. A question of intent in it goes to David first. Before writing, the agent sees who else uses the document, with `python3 /mnt/c/mybizz/scripts/map-links.py --used-by`, and leaves no other product's documents in disagreement. David saves that library with `commit-all`, at the stop.

The Controller and the Librarian correct a document of PDLF (`/mnt/c/pdlf`) or of Mybizz-OS (`/mnt/c/mybizz`) directly at its source. PDLF is project agnostic and builds five applications, so every correction must be right for all five; a project's name and facts never go into such a document and stay in that project's library. Before writing, the agent sees who else uses the document, as above. David saves these repositories with `commit-all`, at the stop.

Every other write outside the project's own folder is refused by the workspace, whatever permission David gives in the session. That protection stays as it is. A control program, such as a script, a rule or a setting, is installed only by David. Where a step's reference names such a write, or a control program must change, the agent prepares the file and David puts it in place:

1. The agent makes the changed or new file under `{slug}-project-library\pdlf-outputs\{step}\outside\{repository}\`, at the same path it has in its own repository. An existing file is first copied there, then changed. From then on, the step reads that copy wherever it names the file.
2. David approves the change where the step asks for his approval.
3. The agent checks that the original has not changed since it was copied. Then it gives David one command for his WSL terminal, with every name filled in: `cp -rv "/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step}/outside/{repository}/." "{the repository's folder}/"`.
4. **Check:** each file in place equals its copy (`cmp`). The agent then deletes its `outside\` folder, so that no second copy of a document is ever committed.

This is done before the step's checks on that repository and before a skill or helper reads the file. Every change is approved and put in place before the step closes, so no `outside\` folder outlives its step. Once files are in place in another repository, David saves them with one `commit-all`, at the stop. The receipt names each file put in place.
~~~~

### 18. `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md` > Commits and Memory

Lines 347 to 347. Repositories outside the project are saved by David

~~~~
The Orchestrator saves the project's own repositories with `pdlf-commit.sh` and in no other way: when a step is closed, and where a step's reference says so. It never commits or pushes App 2, never makes or pushes a tag, and never saves a repository outside the project; those are David's. New knowledge and every lesson reach GBrain only through the memory governor and `mb-submit-memory`, after David's approval at a planned stop.
~~~~

### 19. `C:\data-mybizz-mgt\claude-files\CLAUDE.md` > 2. Permission and control (absolute)

Lines 28 to 28. Permission in a PDLF run

~~~~
- PDLF run: David's `/pdlf-init`, or his word to start or continue a run, is the permission up to the next planned stop, for the Controller and every agent it directs. Claude writes inside the project's own folders and in `project-library-global` without asking each time, and saves the project's own repositories with `pdlf-commit.sh` only. The Controller and the Librarian correct a PDLF or Mybizz-OS document at its source; the correction must be right for all five applications. App 2, release tags, control programs, the saving of every other repository, and every other file outside the project stay with David.
~~~~

### 20. `C:\pdlf\pdlf-library\policy-local\pol-sequential-enforcement-and-deviation.md` > What David approves

Lines 25 to 25. What David decides, including changes to shared documents

~~~~
David's `/pdlf-init` is his approval for the run to work inside the project's own folders from one planned stop to the next, by PDLF's documents. David decides intent: what the application does, every gate, every deviation, every change to a shared document, and everything that costs money, needs a password or reaches a client. The agent decides and solves technical matters, and reports them. What it decides itself is in [[[pdlf:app-factory/pdlf-build-plan|PDLF Build Plan]]](C:/pdlf/app-factory/pdlf-build-plan.md) section 2.
~~~~

### 21. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-reference.md` > 2. The reviews

Lines 24 to 26. Step 23 records corrections and changes no screen requirement

~~~~
6. Check every screen requirement against the UI standards sections 12 and 13, and write each gap as a finding.
7. Give every finding its requirement, element, proposed correction and severity, by the severity table in the configuration, and say whether the correction changes what the screen does or who may use it. Ask David to rate any finding the table does not settle.
8. Change no screen requirement.
~~~~

### 22. `C:\pdlf\app-factory\phase-c-design-and-plan\c23-config.md` > Fixed answers for `/plan-design-review`

Lines 87 to 89. Remedies are recorded as findings and not applied

~~~~
| Each issue in the seven passes, and each unresolved design decision: which remedy | Not put to David: record it as a finding with the skill's recommended remedy, and apply nothing |
| Another round of review, or "good enough, move on" | One round; record the ratings once |
| Edits to the plan or to `DESIGN.md`, and the report section in the plan file | None: findings and ratings go to the design review, with `DESIGN.md` kept in PDLF's form |
~~~~

### 23. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-config.md` > Finding outcomes

Lines 46 to 50. Who decides each kind of correction at Step 26

~~~~
| Theme usage | The agent | Corrected: the better-fitting component replaces the plainer one |
| Other high | The agent | Corrected |
| Medium or low | The agent | Corrected, or declined with its reason, and shown in the feature's list |
| Changes what a screen does, or who may use it | David, in the feature's list, on the agent's recommendation | Corrected as he says; a medium or low one may be declined with his reason |
| Changes `DESIGN.md` | David | Corrected with his yes, recorded on the receipt; a medium or low one may be declined |
~~~~

### 24. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-explainer.md` > How it works

Lines 16 to 16. A change to the design system is David's

~~~~
The agent corrects every high finding, including every place where a plainer component was chosen over a better one in `m3-custom-theme`; those findings cannot be declined. It decides the medium and low findings itself. A finding that changes what a screen does, or who may use it, is David's, and so is any change to the design system.
~~~~

## Considered and left out

- `C:\dev\dev-m3-custom-theme\m3-custom-theme\theme\assets\theme.css`: Already held in mb-1-fda-c23-app1-question-qc-drawer-appbar-extract and qc-shell-extract

## No source

- A rule that says who may decide or make a change to m3-custom-theme in particular, as distinct from any write outside the project folder Looked in: catalogue: m3-custom-theme change ownership; theme dependency correction, with records; grep of pdlf-library, app-factory, project-library-global and the theme project; GBrain: theme change during a PDLF run
- A rule that says where on a wide window the controls stand (above the content, beside the drawer or rail); only the correction proposed in f-010-35 says it Looked in: spec-ui-standards sections 7 and 12; f-006 and f-010 scope; theme project documents
