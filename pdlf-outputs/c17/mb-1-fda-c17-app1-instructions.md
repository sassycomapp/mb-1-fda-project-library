---
title: "mb-1-fda-c17-app1-instructions"
updated: "2026-12-27"
doc-id: "mb-a675316f"
type: record
aliases: ["mb-a675316f"]
---

# Apply the data tables to mb-1-fda-app1

About 5 minutes. Where: the Anvil editor, in the browser.

Expected: 53 new tables and 36 new columns (24 on `users`, 12 on `files`). No removal, no type change, no rename.

1. Open the app `mb-1-fda-app1` in the Anvil editor.
2. Open **Version History** (bottom of the editor) and pull the latest changes from GitHub. The newest commit is "Step 17: data tables" (`18af118`).
3. Open the app's **Data Tables** view. Anvil shows that the schema and the database differ.
4. Click **Resolve**, then the box **"The schema of the source code is correct"**. It changes the database to match the app. Never choose "The schema of 'Default Database' is correct": it rewrites the app to match the database and removes the new tables from the app.
5. Anvil lists the changes. Every line adds a table or a column. If any line deletes, renames or changes the type of anything, apply nothing and report it.
6. Click **Migrate** once and wait for Anvil to finish.
7. Reload the page. Success: no schema mismatch is reported, and the Data Tables view lists 55 tables, each once.

Anvil's button names can differ from the ones above. If one cannot be found, report what the screen shows.

The full list of tables and columns: `mb-1-fda-c17-app1-schema-diff.md`, in this folder.
