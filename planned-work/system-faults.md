---
title: "system-faults"
doc-id: "mb-90719c25"
updated: "2026-12-31"
type: record
tags: ["PDLF"]
aliases: ["mb-90719c25"]
---
# System faults waiting for the next planned stop

One line for each fault: what failed, where, and the cause as far as known. A corrected fault leaves the list.

1. **The theme's component inventory does not reach the subagent of a design review.** `base-inventory.md` has about 78,000 characters, a file of the Librarian holds at most 30,000, and the document is closed to the subagent. The comparison of every element with the whole inventory, `c23-reference` item 5, cannot be done as written.
2. **The last task of a large step cannot meet the size limits.** `mb-step-breakdown`: the last task checks all parts against each other, and a task may open at most 150,000 characters. The design review of 57 forms will hold about twice that.
3. **`check-screens.py` does not flag a component that is named in the row of another element and has no row of its own.** The QC found two such containers by reading.
4. **No theme document says at which window widths a layout shows its top app bar, and none lists the icon names.** Only `theme.css` states the widths: the bar is hidden on wide windows. Step 23, task 1: the fault stayed unseen until the last inspection but one, and the subagent chose twelve icon names itself.
5. **The QC opens papers and programs that its inspection does not need.** Step 23, task 1: the first QC opened the map, four earlier verdicts and about 150 lines of `check-task.py`. Three of the verdicts were still sources of a criterion in the job sheet; the program was opened to learn how it marks a later inspection.
6. **A job sheet that is recorded again keeps criteria that no longer belong to the task.** `mb-task-assignment`: the Orchestrator adapted the items and left two finished criteria with their sources. The subagent and the QC then opened three old verdicts, about 30,000 characters each time.
7. **The first `pdlf-task.py pass` of a release is refused because the answers do not match the questions word for word.** As the QC reported it, `mb-task-release` says to copy each `LOOK` line exactly, and the program refuses a line that keeps the label. The QC opened the program to find out.
8. **A verdict with findings does not record which criteria were met.** The next QC answers them with "kept from the earlier rounds", and can name only the absence of a finding as its source.

## Links

- **Topics:** PDLF
