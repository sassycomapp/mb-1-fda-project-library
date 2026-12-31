---
title: "cup-backtick"
doc-id: "mb-7b860955"
updated: "2027-01-01"
type: record
aliases: ["mb-7b860955"]
---
# Rule: No Backtick Outside Single Quotes in a Command

## Harness

claude

## Who it governs

The four agents and every subagent.

## What to block

A `Bash` command that holds a backtick anywhere but inside single quotes: in a double-quoted word, or in no quotes at all.

## What stays allowed

A backtick inside single quotes. A backtick in a file written with the Write or Edit tool, and in a search made with the Grep tool.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"Bash reads this backtick as an inner command, and the command waits for a click that nobody can give. Put the search word in single quotes and write a dot in place of the backtick, give line numbers for a heading that holds one, or open the passage with the Read tool."

## Proof

- **Must be refused:** `Bash`: `grep -n "a `word" /mnt/c/temp/file.md`.
- **Must be allowed:** `Bash`: `grep -n 'a .word' /mnt/c/temp/file.md`.

## Reason

A command that waits for a click stops the agent, and every agent that waits for it, until the developer answers. A refusal with its reason lets the agent correct the command at once.
