---
title: "mb-1-fda-c23-app1-question-command-form-extract"
doc-id: "mb-f2bcd8d4"
updated: "2027-01-01"
type: record
aliases: ["mb-f2bcd8d4"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Controller fault correction, Step 23: every instruction on the form of a terminal command or search pattern, and every Cupcake rule that refuses a command for its form

## Passages

### 1. `C:\mybizz\scripts\agents\librarian.md`

Lines 26 to 26. Agent file of the Librarian; installed as `~/.claude/agents/librarian.md`

~~~~
5. Write a file with the Write or Edit tool. A command is plain: one program with its paths written out; no `cat >`, no heredoc, no `awk`, no `-exec`, and no `$`, brace, bracket or `*` outside a quoted search word. Count with `wc`. Another form waits for a click that nobody can give, and is refused.
~~~~

### 2. `C:\mybizz\scripts\agents\controller.md`

Lines 25 to 25. Agent file of the Controller; installed as `~/.claude/agents/controller.md`

~~~~
6. Write a file with the Write or Edit tool. A command is plain: one program with its paths written out; no `cat >`, no heredoc, no `awk`, no `-exec`, and no `$`, brace, bracket or `*` outside a quoted search word. Count with `wc`. Another form waits for a click that nobody can give, and is refused.
~~~~

### 3. `C:\mybizz\scripts\agents\orchestrator.md`

Lines 30 to 30. Agent file of the Orchestrator; installed as `~/.claude/agents/orchestrator.md`

~~~~
7. Write a file with the Write or Edit tool. A command is plain: one program with its paths written out; no `cat >`, no heredoc, no `awk`, no `-exec`, and no `$`, brace, bracket or `*` outside a quoted search word. Count with `wc`. Another form waits for a click that nobody can give, and is refused.
~~~~

### 4. `C:\mybizz\scripts\agents\qc.md`

Lines 26 to 26. Agent file of the QC; installed as `~/.claude/agents/qc.md`

~~~~
7. Write a file whole, with the Write tool; you have no Edit tool. A command is plain: one program with its paths written out; no `cat >`, no heredoc, no `awk`, no `-exec`, and no `$`, brace, bracket or `*` outside a quoted search word. Count with `wc`. Another form waits for a click that nobody can give, and is refused.
~~~~

### 5. `C:\pdlf\pdlf-library\skills-local\mb-task-assignment\SKILL.md` > 5. Start the subagent

Lines 81 to 81. Sent by the Orchestrator to every subagent with its task

~~~~
> 4. Write files with the Write and Edit tools. A command is plain: one program with its paths written out; no `cat >`, no heredoc, no `awk`, no `-exec`, and no `$`, brace, bracket or `*` outside a quoted search word. Another form waits for a click that nobody can give, and is refused. What Cupcake, the workspace or the ledger refuses is not done in another form.
~~~~

### 6. `C:\pdlf\pdlf-library\skills-local\mb-task-assignment\SKILL.md` > 5. Start the subagent

Lines 78 to 78. Same text to subagents: start runs as a command of its own

~~~~
> 1. Start the task before you read anything, as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py start {path}`. The check counts only what you read after the start. Then, before you write an output, read the job sheet with its criteria, the extract and every document under `full`. For each item, open its `files` just before you do it. Where several items write one output, draft each part in the temporary folder and join them at the end: each file must be open before the first writing of its output. These files hold everything that governs; the documents behind them are closed to you. Of source code, open only the lines that settle a point: your memory is limited.
~~~~

### 7. `C:\pdlf\pdlf-library\skills-local\mb-task-assignment\SKILL.md` > 5. Start the subagent

Lines 83 to 83. Same text to subagents: check runs as a command of its own

~~~~
> 6. When all is done, run as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py check {path}`. It names what is missing. Correct it and run it again until it passes.
~~~~

### 8. `C:\pdlf\pdlf-library\skills-local\mb-task-assignment\SKILL.md` > 3. The job sheet

Lines 67 to 67. Orchestrator: sheet runs as a command of its own

~~~~
This form is complete: never open the source of a program for it, or an earlier task's papers. Record it, as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py sheet {path}`. A refusal names what is missing. Correct that, never by leaving out a rule that governs.
~~~~

### 9. `C:\pdlf\pdlf-library\skills-local\mb-fault-correction\SKILL.md` > 2. The cause

Lines 30 to 30. Controller: what a refusal without a reason means

~~~~
**A refusal without a reason** ("Permission to use Bash has been denied") means that the form of the command waits for a click. The same work is done in a plain form: a file with the Write or Edit tool, and one program with its paths written out. A refusal of Cupcake, the workspace or the ledger is not of this kind.
~~~~

### 10. `C:\pdlf\pdlf-library\skills-local\mb-extract\SKILL.md` > 2. Only what is missing

Lines 25 to 25. Librarian: the read command, shown with double-quoted addresses

~~~~
Open with `python3 /mnt/c/mybizz/scripts/catalogue.py read "ADDRESS > HEADING" "ADDRESS > 20-45" ...`: one command, at most 20,000 characters, only the lines that matter. A second `read` or `find` is a command of its own.
~~~~

### 11. `C:\pdlf\pdlf-library\skills-local\mb-extract\SKILL.md` > 5. Make a file

Lines 75 to 75. Librarian: make runs as a command of its own

~~~~
Then, as a command of its own, with both paths written out: `python3 /mnt/c/mybizz/scripts/extract.py make LIST EXTRACT`. Leave out the parts that hold nothing. A refusal names what is wrong in the list: correct the list, never the extract. The end is the line that begins with `RIGHT`.
~~~~

### 12. `C:\pdlf\pdlf-library\skills-local\mb-step-breakdown\SKILL.md` > 4. Write and record the map

Lines 66 to 66. Controller: map runs as a command of its own

~~~~
Then record it, as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py map {path}`. A refusal names what to correct.
~~~~

### 13. `C:\pdlf\pdlf-library\skills-local\mb-output-inspection\SKILL.md` > 1. The record

Lines 11 to 11. QC: show runs as a command of its own

~~~~
1. `python3 /mnt/c/mybizz/scripts/pdlf-task.py show {slug} {run} {step}`, as a command of its own. It gives the task's session and its start.
~~~~

### 14. `C:\pdlf\pdlf-library\skills-local\mb-findings-report\SKILL.md` > mb-findings-report

Lines 28 to 28. QC: pass runs as a command of its own

~~~~
Record it, as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py pass {job sheet} {verdict}`. With findings it empties the pass and the task stays open.
~~~~

### 15. `C:\pdlf\pdlf-library\skills-local\mb-task-release\SKILL.md` > mb-task-release

Lines 19 to 20. QC: pass and close run as commands of their own

~~~~
2. As a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py pass {job sheet} {verdict}`
3. As a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py close {job sheet}`
~~~~

### 16. `C:\data-mybizz-mgt\claude-files\CLAUDE.md` > 6a. Task execution order

Lines 95 to 95. Global CLAUDE.md, read by every Claude Code session; installed as `~/.claude/CLAUDE.md`

~~~~
- A command is plain: one program with its paths written out. No `cd ... &&`, loop, variable, heredoc or `python3 -c`. A check of several parts goes into a file in `C:\temp` and is run as one command. Any other form brings David a permission card.
~~~~

### 17. `C:\dev\project-library-global\rules-cupcake-global\cup-no-escape.md` > What to block

Lines 29 to 29. The one Cupcake block that refuses a command because its form cannot be read

~~~~
2. In every session: `powershell.exe` or `pwsh.exe` with `-EncodedCommand` or a short form of it, because the command inside cannot be read.
~~~~

### 18. `C:\dev\project-library-global\rules-cupcake-global\cup-no-escape.md` > Message shown to the agent on block

Lines 55 to 55. The message of that refusal

~~~~
- **Windows programs:** "This Windows command is not allowed here. The ledger is reached with pdlf-sql.sh. If the task needs Windows itself, report it to the Orchestrator, or in the developer's own session run the command without encoding it and within the other rules."
~~~~

### 19. `C:\dev\project-library-global\rules-cupcake-global\compiled\cup-no-escape.rego`

Lines 81 to 86. The compiled rule that is in force

~~~~
deny contains s.refuse(id, windows) if {
	some c in s.facts.commands
	c.prog in {"powershell.exe", "pwsh.exe"}
	some a in c.args
	regex.match(`(?i)^[-/](e|ec|en|enc[a-z]*)$`, a)
}
~~~~

### 20. `C:\mybizz\scripts\cupcake-gate.py`

Lines 140 to 143. The gate reads a backtick inside double quotes as an inner command; it does not refuse it

~~~~
                elif text[i] == "`" and not windows:
                    body, i = inner(text, i + 1, "`")
                    parts.append(("inner", body))
                    word.append("$()")
~~~~

## Considered and left out

- `C:\dev\project-library-global\specifications-global\spec-search-lexicon.md`: Words of a GBrain search, not the form of a terminal command
- `C:\pdlf\pdlf-library\specifications-local\spec-execution-discipline.md`: Line 273 is the form of a command given to David, not one an agent runs
- `C:\pdlf\pdlf-library\skills-local\mb-run-monitor\SKILL.md`: What to do when a command waits for a click, not its form
- `C:\dev\project-library-global\rules-cupcake-global\cup-protect-controls.md`: Names heredoc and one-line scripts only to say what counts as a write; refuses by place, not form. The same sentence is in cup-agent-duties, cup-protected-places and cup-project-write-boundary

## No source

- An instruction that names the backtick, or requires single quotes round a search pattern Looked in: grep: agent files, PDLF skills, Cupcake rules, global CLAUDE.md, global specifications; catalogue: search word quoted backtick; GBrain: backtick in double-quoted search pattern permission card
- A Cupcake rule that refuses a command for a backtick or for its quoting Looked in: grep: rules-cupcake-global sources and compiled rules, cupcake-gate.py
