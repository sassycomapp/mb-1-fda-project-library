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

1. **A task can no longer pass its evidence check when a document under `full` changes after the work began.** `check-task.py`, `check_reading`. It compares with the document as it is now, not as it was when the job sheet was recorded, and opening the document again does not help. Step 23, task 1, stopped on this.
2. **A Librarian corrects a document that governs the task under way.** `mb-fault-tracing` and `mb-fault-correction`: a link that was missing is added at once, while the work is being inspected. This caused fault 1 at Step 23, task 1.
3. **The Librarians that the QC starts count towards the 8 agents of a task, and the QC does not know how many are left.** `mb-correction-round`, `mb-output-inspection`. Three were started in one inspection, which left no room for a new subagent and its QC.
4. **The characters read are counted too high.** `agency-watch.py`, `read`: the record repeats the results of actions sent together in entries of the type `api-request-blob`, and both copies are counted. Step 23, task 1: 1,980,862 shown, 1,339,382 when each result is counted once.
5. **The theme's component inventory does not reach the subagent of a design review.** `base-inventory.md` has about 78,000 characters, a file of the Librarian holds at most 30,000, and the document is closed to the subagent. The comparison of every element with the whole inventory, `c23-reference` item 5, cannot be done as written.
6. **The last task of a large step cannot meet the size limits.** `mb-step-breakdown`: the last task checks all parts against each other, and a task may open at most 150,000 characters. The design review of 57 forms will hold about twice that.
7. **`check-screens.py` does not flag a component that is named in the row of another element and has no row of its own.** The QC found two such containers by reading.

## Links

- **Topics:** PDLF
