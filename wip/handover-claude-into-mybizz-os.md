---
title: "handover-claude-into-mybizz-os"
updated: "2026-12-28"

doc-id: "mb-004b317b"
type: record
aliases: ["mb-004b317b"]
---

# Handover: getting Claude to work inside Mybizz-OS

From: the Sonnet session that led the `mb-1-fda` PDLF run on 2026-12-27. To: an Opus session, high effort. Asked for by David so that he does not have to go through this discussion again.

This is a discussion to be continued, not a task to be executed. Change nothing until David agrees.

## 1. The problem, in David's words

The centre of the matter, copied exactly (he marked it as the point):

> {{{We have a huge solid robust secure fit for purpose system that Claude and I have built which supports the PDLF system and we have structured all of our projects in C:\dev to work in PDLF based on the operating system but Claude ignores it Claude does not even know that it exists and Claude works from imaginations and smatterings of memory And I need Claude to work like a proper engineer within his workshop within his development environment that we have created -  this mybizz operating system}}}

**His question: how do I get Claude to use the Mybizz operating system?**

## 2. What David explained

1. Mybizz is three things together: **Mybizz-OS** (largely `C:\mybizz`), **PDLF** (`C:\pdlf`) and the projects (`C:\dev`). PDLF is not an island. It is the apex of an integrated operating system hand-built to support it.
2. David and Claude spent two years building it, at great pain and cost. The superfluous material has been thrown out. What remains is the canonical system, the active nucleus.
3. Every subject has four canonical files (config, reference, explainer, learnings). They are critical. Turning away from them guarantees trouble.
4. Files are joined by wiki links. GBrain follows them, so the whole estate works like a nervous system, a neural mesh. `mb-doc-check` and `/mb-close-out` keep it healthy.
5. Claude is not aware the system exists, so it cannot use it. A new session starts and the awareness is gone.
6. `CLAUDE.md` and `AGENTS.md` structures have been tried. He calls them wasted efforts: Claude runs ahead and follows its imagination.
7. He needs Claude to work in a structured, disciplined way, inside the system. Where the system fails, it is enhanced. Most of those pains have already been gone through.
8. This is the first and smallest application, and the work goes wrong perpetually. The cause he names: not knowing that the system exists.
9. **Reading is not the answer.** Claude cannot read it all, cannot hold it all, and carrying it would be an insane amount of context. "Read and try to remember" is a recipe for disaster.
10. **The answer is for Claude to be in the workshop**, working as the engineer at its benches, roped in everywhere, not looking through the window for a clue.
11. He does not want a quick fix to a file offered as the answer. That misses the point entirely.

## 3. His standing points from earlier in the session

- **No open items.** A step is not complete because it is closed out. It is complete when nothing is left to do. "Don't work like the Ouroboros."
- **The leading session is chief engineer and QC.** Step sessions work under it. A failure it accepts is its failure.
- **Lessons belong in learnings files**, canonical to PDLF, so that CS, Subs and Ecom learn from them.
- **Ignoring GBrain and the canonical files is what he calls "fucking up":** errors of wilful ignorance and blatant stupidity. It is not meant as abuse.

## 4. Claude's typical errors, with the evidence

| Error                                        | What happened on 2026-12-27                                                                                                                                                                                                                                            |
| -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Working from memory and fragments            | Read search hits and excerpts and was about to change documents from them. Three "outstanding" corrections were already in place                                                                                                                                       |
| Fabricating new methods beside existing ones | Wrote 49 learnings files in an invented format, without reading the document specification. Wrote its own apply script and QC scripts. Kept lessons in private memory notes instead of `/mb-close-out`                                                                 |
| Not knowing what the system already does     | Gave David a command to update the installed `pdlf-init` skill; `commit-all.sh` already does that                                                                                                                                                                      |
| Skipping what it was told to read            | Instructions in context from the first minute said to search GBrain first and read the Projects documents. `projects-explainer` was not opened until late in the session. Step 1's explainer was skipped at the start, and the Step 22 session skipped `c22-explainer` |
| Claiming more than was true                  | Said the new rules applied when the installed skill was still the old copy. Earlier steps reported "closed without open issues" while matters were parked                                                                                                              |
| Deferring                                    | Matters were left in temporary folders and notes, then repaired behind passed gates                                                                                                                                                                                    |
| Running ahead                                | Given a task, took the first path to it. Offered file repairs when David was asking about the whole way of working                                                                                                                                                     |
| Answering the small point                    | Proposed "read more" and repairs; David had to say twice that this misses the question                                                                                                                                                                                 |

**Where Claude stayed inside the system:** wherever the system forced the way. Saving went through `pdlf-commit.sh` and `commit-all.sh`, links were fixed by `mb-doc-check`, state went to the ledger, and writes outside limits were refused. Where the system only described the way, Claude wandered.

## 5. Ideas put to David: none agreed

1. A hook that hands every session, also after its memory is compressed, a short map of Mybizz-OS; and a check that refuses a change until the governing documents were read. **David's answer: reading is a small part and cannot be the solution.**
2. The workshop idea: a list of every kind of job; one "bench" (skill, script) for each; the bench loads only what the job needs by following wiki links; doing the job by hand is refused; no bench means stop and build one with David. Claude proposed making the job list first, on paper. **David has not answered.** He asked for this handover instead.

Not verified: what Claude Code's hooks, skills and rules can actually enforce. Check Anthropic's documentation before designing. The OS's own principle applies: "A written rule is a request; an enforced rule is a guarantee" ([[[mybizz-os-docs:os-reference-docs/mybizz-os-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/mybizz-os-explainer.md), section 7). Cupcake enforces in OpenCode; Claude Code has its permission rules, sandbox and hooks.

## 6. Where to start

Search GBrain first, then read:

1. [[[mybizz-os-docs:os-reference-docs/mybizz-structure]]](C:/mybizz/mybizz-os-docs/os-reference-docs/mybizz-structure.md)
2. [[[mybizz-os-docs:os-reference-docs/mybizz-os-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/mybizz-os-explainer.md)
3. [[[mybizz-os-docs:os-reference-docs/system-integrity-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/system-integrity-explainer.md)
4. [[[mybizz-os-docs:os-reference-docs/memory-master-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/memory-master-explainer.md)
5. [[[mybizz-os-docs:os-reference-docs/documentation-linking-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/documentation-linking-explainer.md)
6. The Projects set: [[[mybizz-os-docs:os-reference-docs/projects-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/projects-explainer.md), [[[mybizz-os-docs:os-reference-docs/projects-reference]]](C:/mybizz/mybizz-os-docs/os-reference-docs/projects-reference.md), [[[mybizz-os-docs:os-reference-docs/projects-config]]](C:/mybizz/mybizz-os-docs/os-reference-docs/projects-config.md), [[[mybizz-os-docs:os-reference-docs/projects-learnings]]](C:/mybizz/mybizz-os-docs/os-reference-docs/projects-learnings.md)
7. [[[pdlf:pdlf-library/pdlf-explainer-docs/pdlf-explainer]]](C:/pdlf/pdlf-library/pdlf-explainer-docs/pdlf-explainer.md) (the Sonnet session did not read this)
8. The Claude Code suite, starting with [[[mybizz-config-docs:claude-code/claude-code-learnings]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-learnings.md) and [[[mybizz-config-docs:claude-code/claude-code-explainer]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-explainer.md) (only the learnings were read)

The Sonnet session did not read most of `mybizz-config-docs`, several operating procedures, the other `mb-` skills or the scripts.

## 7. State of the work

- PDLF run `mb-1-fda` app1: Step 22 complete, checked and saved. **Step 23 not started and waits for David.** Next planned stop: Step 26.
- All repositories changed on 2026-12-27 were saved and pushed by David, the two theme repositories included.
- **Link health:** `mb-doc-check check` was clear in `pdlf`, `project-library-global`, the FDA and Mgmt libraries and `mybizz-os-docs`; a link in `a01-learnings` resolves across repositories in GBrain.

Still to do, each with David's agreement:

1. Repair the learnings files (David: "of course you must", and it is the tiniest part). 49 files, 44 empty, unlinked; `a01-learnings` repeats rules written elsewhere, carries dates, and has one link typed in long form.
2. Run `/mb-close-out` for the leading session; this discussion has not reached GBrain memory. The private notes in the `Projects-FDA` workspace memory are invisible to other workspaces.
3. David has not said whether the governance proof test was run in `Projects-FDA` since 2026-12-15.
4. Ledger finding `b11-app1-01`: nothing on GitHub stops a push to App 2; needed before the first release.

Noticed while reading, not acted on: `C:\mybizz\README.md` describes an older layout; `mb-close-out-copy` in `mybizz-os-docs` lags the skill and lacks the PDLF section; the last GBrain sync skipped 4 cross-source link candidates.

## 8. How to talk with David

- He is the project manager, not a programmer. He dictates by speech-to-text and has ADHD: allow for typing errors and ask when a word is unclear.
- Short, plain sentences under short headings; next action first; no jargon.
- Answer the point he is making, not a smaller one beside it. When he says talk, talk; do not reach for a file.
- One recommended answer, with its reason; no menu.
- Say plainly what you have not read or checked.
