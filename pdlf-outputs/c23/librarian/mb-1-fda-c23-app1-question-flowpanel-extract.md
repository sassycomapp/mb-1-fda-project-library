---
title: "mb-1-fda-c23-app1-question-flowpanel-extract"
doc-id: "mb-2e68f6bd"
updated: "2026-12-31"
type: record
aliases: ["mb-2e68f6bd"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC inspection, Step 23 task 1, app1: does the Anvil standard component FlowPanel have a wrap_on property?

## Passages

### 1. `C:\dev\project-library-global\anvil-docs\api\anvil.md` > Constructor

Lines 1729 to 1731. FlowPanel constructor arguments

~~~~
#### Constructor

`FlowPanel([align=], [vertical_align=], [gap=], [background=], [foreground=], [border=], [visible=], [role=], [tag=], [spacing_above=], [spacing_below=], [spacing=], [tooltip=])`
~~~~

### 2. `C:\dev\project-library-global\anvil-docs\api\anvil.md` > FlowPanel Properties

Lines 1755 to 1809. The whole property list of FlowPanel

~~~~
#### FlowPanel Properties

**align** - *enum: `"left"`, `"center"`, `"right"`, `"justify"`*

Align this component’s content

**background** - *color*

The background colour of this component.

**border** - *string*

The border of this component. Can take any valid CSS border value.

**foreground** - *color*

The foreground colour of this component.

**gap** - *enum: `"none"`, `"tiny"`, `"small"`, `"medium"`, `"large"`, `"huge"`*

Gap between components

**parent**

**role** - *themeRole*

Choose how this component can appear, based on your app’s visual theme.

**spacing** - *spacing*

Margin and padding for this container. Only available in apps that have been migrated to use Layouts.

**spacing\_above** - *enum: `"none"`, `"small"`, `"medium"`, `"large"`*

The vertical space above this component.

**spacing\_below** - *enum: `"none"`, `"small"`, `"medium"`, `"large"`*

The vertical space below this component.

**tag** - *object*

Use this property to store any extra information about this component

**tooltip** - *string*

Text to display when you hover the mouse over this component

**vertical\_align** - *enum: `"top"`, `"middle"`, `"bottom"`, `"full"`*

Align this component’s content

**visible** - *boolean*

Should this component be displayed?
~~~~

### 3. `C:\dev\project-library-global\anvil-docs\api\anvil.md` > ColumnPanel Properties

Lines 855 to 857. The wrap_on entry of ColumnPanel, for comparison

~~~~
**wrap\_on** - *enum: `"never"`, `"mobile"`, `"tablet"`*

The largest display on which to wrap columns in this panel
~~~~

## Considered and left out

- `C:\dev\project-library-global\adr-global\adr-responsive-behaviour-mechanism.md` > Decision: It sets wrap_on per-container and names no component; it does not say that FlowPanel has the property
