---
title: "issue-tracker"
updated: "2026-12-28"
doc-id: "mb-5dd2190c"
type: project
aliases: ["mb-5dd2190c"]
---
# Issue tracker: local markdown

Tickets for this business live as markdown files in `pdlf-tickets/`, in this project library. They are never placed in an app repository: tickets are documentation, and code and documentation are never mixed. Every repository is public, so a ticket never holds a secret, a key or client data.

## Conventions

- **Create a ticket:** create `pdlf-tickets/{run}/{ticket}.md`, one file per ticket, where `{run}` is the PDLF run's name: `app1` for the whole application, or the short name of a feature or correction. Use the frontmatter below.
- **Read a ticket:** read the file.
- **List tickets:** list the markdown files in `pdlf-tickets/` and filter by their frontmatter.
- **Comment:** append to the file under `## Comments`, with the date.
- **Labels:** edit the `labels` field. The labels are in `docs/agents/triage-labels.md`.
- **Close:** set `status: closed`.

## File template

```yaml
---
title: "Ticket title"
status: open          # open | closed
labels: []
created: YYYY-MM-DD
---

## Description

## Links

## Comments
```

## When a skill says "publish to the issue tracker"

Create a file in `pdlf-tickets/`.

## When a skill says "fetch the relevant ticket"

Read the file from `pdlf-tickets/`.
