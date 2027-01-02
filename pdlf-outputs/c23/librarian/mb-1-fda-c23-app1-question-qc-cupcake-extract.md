---
title: "mb-1-fda-c23-app1-question-qc-cupcake-extract"
doc-id: "mb-1b394e98"
updated: "2027-01-02"
type: record
aliases: ["mb-1b394e98"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 23 app1: what a Cupcake rule document in rules-cupcake-global must hold, and whether its compiled rule and index entry must exist (cup-backtick.md)

## Passages

### 1. `C:\mybizz\mb-compile-rules\mb-compile-rules.md` > Section 0: Hard rules

Lines 12 to 19. Hard rules: source, names, waiting section

~~~~
## Section 0: Hard rules

1. **Never invent a test result.** A rule is proved only by the real Cupcake, in the developer's run of `put-rules-in-place.sh`. OPA alone gives a preview, not a proof.
2. **Rules are drafted only in a session that the developer opened in the workspace `Projects-Cupcake`,** in its folder `rules`, without starting an agent. In any other session, stop and say so. No session writes the folder of the rules in force, and none runs `cupcake`, `cupcake-switch.sh` or `put-rules-in-place.sh`, and never builds a way round that.
3. **The source is the rule.** The compiled file does what the source says, no more and no less. When a test shows that the source is wrong, correct the source first, and tell the developer.
4. **Names.** The source is `cup-(name).md`. The compiled file is `cup-(name).rego`, its package `cupcake.global.policies.(name)` with underscores, and its id `MYBIZZ-(NAME)` in capitals. Cupcake loads a wrong package without a fault and never fires it.
5. **A rule whose source has the section "Needed before it is compiled" waits** until everything named there is in place.
6. **No `time.*`, no `opa.runtime()`, and only functions that OPA builds into WASM.** Any other fails silently in Cupcake.
~~~~

### 2. `C:\mybizz\mb-compile-rules\mb-compile-rules.md` > The parts

Lines 27 to 34. Where source and compiled rule stand

~~~~
| Part | Place |
|---|---|
| Drafts of all parts | `/home/dev-p/claude-workspace/Projects-Cupcake/rules/`, in the same form as the folder of the sources |
| Sources | `C:\dev\project-library-global\rules-cupcake-global\cup-(name).md` |
| Compiled rules and `tests.json` | `C:\dev\project-library-global\rules-cupcake-global\compiled\` |
| In force | `~/.config/cupcake/policies/claude/`, written only by `cupcake-switch.sh` |
| The gate | `C:\mybizz\scripts\cupcake-gate.py`. Claude Code runs it before every tool call. It adds the facts of the call and refuses when Cupcake gives no clear answer |
| The test program | `C:\mybizz\scripts\cupcake-test.py` |
~~~~

### 3. `C:\mybizz\mb-compile-rules\mb-compile-rules.md` > mb-compile-rules

Lines 52 to 67. What is taken from the source; when a rule is in force; WAITING

~~~~
## Steps

1. **Read the source** in full, and one compiled rule as a model of the form.
2. **Write the rule** as one whole file in the folder `compiled` of the drafts, which are level with the folder of the sources before each new round: the metadata block with `required_events: ["PreToolUse"]`, the package, `id`, `message` copied word for word from the source, and one `deny` for each item under "What to block".
3. **Write the tests** in `tests.json`: the two proofs of the source, one refused test for each further item, and one allowed test for each permission that lies close to the rule. Add the ways round it: `git -C`, `bash -c`, a Python script, a link, a Windows path.
4. **Preview.** `opa check --strict` on the folder. Then hand each test to `cupcake-gate.py --facts` and judge the result with `opa eval`. Every test gives the expected answer. Judge real past tool calls as well, where a rule is broad: a refusal of legitimate work is a fault of the rule.
5. **Hand over.** Give the developer one command: `bash /mnt/c/mybizz/scripts/put-rules-in-place.sh`. It copies the drafts to the folder of the sources, puts the rules in place, has Cupcake judge every test, and connects Claude Code only when all pass. When one fails, it puts everything back.
6. **Read the result.** On a fault, correct from step 2. When all pass, bring `cupcake-config` level.

The developer's run of the command is the decision to keep the rules. To remove a rule, remove its compiled file and its tests, and run the command again.

## Result

- **DONE:** the run through Cupcake passed whole, and the rules are in force.
- **WAITING:** the source names something that is not in place; say what.
- **FAILED:** a test went wrong; show the line of the result.
~~~~

### 4. `C:\mybizz\mybizz-config-docs\mb-compile-rules\mb-compile-rules-reference.md` > mb-compile-rules — Reference

Lines 23 to 37. Change of a rule and the checks

~~~~
## Changing or removing a rule

1. Correct the source first.
2. Correct the compiled file and its tests.
3. The developer runs `install`. It puts everything back when a test fails.

To remove a rule, remove its compiled file and its tests, and run `install`.

## Checks

| Check | Method | Run by |
|---|---|---|
| Source and installed copy the same | Compare the two bodies, without front matter | agent |
| Compiled rules and rules in force the same | Compare the `cup-*.rego` files of the two folders | agent |
| Every rule in force has tests | `tests.json` holds one refused and one allowed test for each | agent |
~~~~

### 5. `C:\mybizz\mybizz-os-docs\os-reference-docs\system-integrity-explainer.md` > How it works

Lines 219 to 223. Order: source approved, then compiled, then installed

~~~~
1. The rule is written in plain language in `C:\dev\project-library-global\rules-cupcake-global\`, and the developer approves it.
2. The skill writes the compiled rule and its tests in the folder `compiled\` there.
3. It previews both with OPA.
4. The developer runs one command, `cupcake-switch.sh install`. It puts the rules in place and has Cupcake judge every test.
5. Claude Code is connected only when all tests pass. Otherwise everything is put back.
~~~~

### 6. `C:\pdlf\pdlf-library\agency\agency-config.md` > The Cupcake rules

Lines 147 to 170. The list of rules with what each blocks, and the three places of a rule; it does not list cup-backtick

~~~~
## The Cupcake rules

Every rule refuses. No approval in the session unlocks it. The exact text of each rule, with what stays allowed, is in its source.

| No. | Rule | Governs | Refuses |
|---|---|---|---|
| 1 | `cup-agent-starts` | Every session | In a project workspace, starting any agent but the Librarian and the QC, a message to the QC that holds more than the name of the step, and messaging an agent; elsewhere, a ninth agent in one session, an agent on Opus and an agent without a named model |
| 2 | `cup-agent-duties` | Claude in a project workspace, the Librarian, the QC, subagents | Work that belongs to another: its skills, its files, its part of the ledger, the maps and the catalogue. The step's `librarian` folder belongs to the Librarian, its `qc` folder to the QC, and the lock to the QC |
| 3 | `cup-knowledge-through-the-librarian` | Claude in a project workspace, the QC, subagents | Searching GBrain, the web or a library in place of the Librarian; for Claude and the QC, the `librarian` folder of another step; for the QC and subagents, opening the documents. For everyone, the GBrain tool `query` |
| 4 | `cup-project-write-boundary` | Every session | From a project workspace: writing outside that project, `project-library-global` and the temporary folders. Claude and the Librarian may also correct documents in `C:\pdlf` and the Mybizz documentation, without the name of one project |
| 5 | `cup-protect-controls` | Every session | Changing settings, agent files, Cupcake, its rules, the control programs, the check programs, the programs of the test suite, `CLAUDE.md` or `AGENTS.md`; for the agents, also a `SKILL.md` |
| 6 | `cup-protected-places` | Every session | Writing to App 2, the root of `C:`, a third-party copy, David's reserved folders, or a file that decides what is built or run; changing the dependencies, identity or version in `anvil.yaml` |
| 7 | `cup-developer-only-acts` | Every session | Approving a gate, releasing a task by hand, writing to the `gates` or `tasks` table; commit, push, merge, pull, tag, release and deployment; installing, upgrading or connecting software |
| 8 | `cup-no-destruction` | Every session | `DROP`, `TRUNCATE`, `DELETE` without `WHERE`, disabling a trigger; rewriting history, a forced push, throwing away work, deleting a branch, a tag or a `.git` folder; deleting, moving or renaming a whole repository |
| 9 | `cup-no-test-tampering` | Every session | Skipping, weakening, emptying or deleting a test; changing the settings of a test or security check; adding a suppression to code |
| 10 | `cup-governed-memory-only` | Every session | Changing what GBrain holds, or writing to the memory governor, outside `mb-submit-memory` |
| 11 | `cup-no-secret-access` | Every session | Opening, printing, copying or searching secrets, keys and stored sign-ins, also through a folder search or a wildcard |
| 12 | `cup-no-escape` | Every session | Starting Claude Code without permissions; a request to a host outside the list; sending a file out; a hidden PowerShell command. In a project workspace, also leaving the sandbox, Windows programs and the developer's own browser |

| Item | Value |
|---|---|
| Source of a rule | `C:\dev\project-library-global\rules-cupcake-global\{rule}.md` |
| Compiled rule | `C:\dev\project-library-global\rules-cupcake-global\compiled\{rule}.rego` |
| Installed rule | `~/.config/cupcake/policies/claude/{rule}.rego` |
~~~~

### 7. `C:\mybizz\mybizz-config-docs\cupcake\cupcake-config.md` > Claude Code

Lines 45 to 46. Recorded count of rules and sources: 12

~~~~
| Rules in force | 12, with the shared file `cup-shared-facts.rego`, in `~/.config/cupcake/policies/claude/`. `rules.list` there names every file that must be present. What each rule refuses: [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md) |
| Rule sources | 12 `cup-(name).md` in `C:\dev\project-library-global\rules-cupcake-global\`; the compiled rules and `tests.json` in its folder `compiled\` |
~~~~

### 8. `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md` > Writing Outside the Project's Folder

Lines 258 to 265. A control program is installed by David; the outside folder

~~~~
Every other write outside the project's own folder is refused by the workspace, whatever permission David gives in the session. That protection stays as it is. A control program, such as a script, a rule or a setting, is installed only by David. Where a step's reference names such a write, or a control program must change, the agent prepares the file and David puts it in place:

1. The agent makes the changed or new file under `{slug}-project-library\pdlf-outputs\{step}\outside\{repository}\`, at the same path it has in its own repository. An existing file is first copied there, then changed. From then on, the step reads that copy wherever it names the file.
2. David approves the change where the step asks for his approval.
3. The agent checks that the original has not changed since it was copied. Then it gives David one command for his WSL terminal, with every name filled in: `cp -rv "/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step}/outside/{repository}/." "{the repository's folder}/"`.
4. **Check:** each file in place equals its copy (`cmp`). The agent then deletes its `outside\` folder, so that no second copy of a document is ever committed.

This is done before the step's checks on that repository and before a skill reads the file. Every change is approved and put in place before the step closes, so no `outside\` folder outlives its step. Once files are in place in another repository, David saves them with one `commit-all`, at the stop. The receipt names each file put in place.
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\planned-work\system-faults.md` > System faults waiting for the next planned stop

Lines 13 to 13. Record: the rule waits for David's approval to be put in place and compiled

~~~~
- A backtick in a double-quoted search pattern brought permission cards that stopped Step 23, in the Librarian's `grep` commands. The rule that refuses such a command is prepared at `pdlf-outputs/c23/outside/project-library-global/rules-cupcake-global/cup-backtick.md`; it waits for David's approval, to be put in place and compiled.
~~~~

## No source

- cup-backtick.md in `C:\dev\project-library-global\rules-cupcake-global, and a compiled cup-backtick.rego` Looked in: listing of the folder and of compiled: neither exists; the only copy is the staged one under pdlf-outputs/c23/outside/project-library-global/rules-cupcake-global/
- A document that lists the sections a Cupcake rule source must hold Looked in: mb-compile-rules and its reference, config, explainer; system-integrity documents; GBrain: Cupcake rule source document required sections
- A rule that requires an index entry for a Cupcake rule document Looked in: rules-cupcake-global listing (no index file); agency-config, cupcake-config, adr-document-frontmatter-and-identity; GBrain: index entry compiled rule
