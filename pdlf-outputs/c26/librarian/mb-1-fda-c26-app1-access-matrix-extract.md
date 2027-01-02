---
title: "mb-1-fda-c26-app1-access-matrix-extract"
doc-id: "mb-c969c775"
updated: "2027-01-02"
type: record
aliases: ["mb-c969c775"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: the rules the access matrix must meet for DC-05, and where the access matrix of mb-1-fda is

## Passages

### 1. `C:\dev\project-library-global\test-suite\ts-catalogue.md` > DC — Documents and designs

Lines 37 to 37. DC-05

~~~~
| DC-05 | The access matrix is complete | `access-matrix.yaml` lists every server function, form and settings tab, including each added at Step 22 from the tickets, against every role (all rows, own rows, none), with the fields each role may read and change, and it parses | D · project library | ASVS 8.1; [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) section 1 |
~~~~

### 2. `C:\dev\project-library-global\specifications-global\spec-security-architecture.md` > 1. Roles and sign-in

Lines 20 to 22. Cited by DC-05

~~~~
## 1. Roles and sign-in

The roles, sign-in, second factors, sessions and audit trail of every application are f-001, in [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md).
~~~~

### 3. `C:\pdlf\app-factory\phase-b-discover-and-define\b15-reference.md` > 4. Security, access and tests

Lines 47 to 47. How the matrix is written

~~~~
24. Write `access-matrix.yaml` in `docs-local\design\{app-run}\` from the template: every server function the architecture names, every form and settings tab the plan names, against every role, with readable and writable fields. For a feature, extend the app's matrix. Check it parses as YAML.
~~~~

### 4. `C:\pdlf\app-factory\phase-c-design-and-plan\c22-reference.md` > 3. The screen requirements

Lines 37 to 37. Entries Step 22 adds

~~~~
7. Add to `access-matrix.yaml`, in the form the matrix already has, every entry it lacks: each form, reused ones included, keyed by module path, with the scopes of its section 6; each server function and each settings tab the tickets and their feature folders name, with the scopes and fields the specification gives.
~~~~

### 5. `C:\pdlf\app-factory\phase-c-design-and-plan\c22-test-spec.md` > Step 22: Screen requirements — Test Specification

Lines 18 to 18. DC-05 as Step 22 applies it

~~~~
| DC-05 | Every server function, form and settings tab the tickets and their feature folders name is in `access-matrix.yaml`, with a scope for every role. |
~~~~

### 6. `C:\pdlf\app-factory\phase-c-design-and-plan\c26-reference.md` > 3. The findings and the approval

Lines 26 to 26. A correction at Step 26 changes the matrix too

~~~~
5. Correct every finding that is yours to decide, by the configuration's table Finding outcomes, in its screen requirement. Decide each medium and low finding yourself. Where a correction changes the forms, server functions or settings tabs of the access matrix, or their scopes, correct the matrix too.
~~~~

### 7. `C:\dev\project-library-global\test-suite\templates\access-matrix.yaml`

Lines 1 to 34. The template and form of the matrix

~~~~
# Mybizz test suite: the access matrix of one application (DC-05).
# Copy to the project library at Step 15 as docs-local/design/{run}/access-matrix.yaml;
# a feature extends its app's matrix.
# Every server function, form and settings tab, against every role.
# Forms are keyed by module path (package path, then form name, joined by dots).
# Scopes: all (every row), own (only the caller's own rows), none (refused).
# Roles: Owner, Manager, Admin, Staff, Customer, SignedOut.
# IN-02 and ST-02 are generated from this file; BR-03 reads it.

roles: [Owner, Manager, Admin, Staff, Customer, SignedOut]

server_functions:
  get_my_bookings:
    module: server_code/server_bookings/service.py
    scope: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: own, SignedOut: none}
    returns: [id, start, end, service_name, status]          # IN-04 allowed fields
    step_up: false                                           # SC-03
  approve_refund:
    module: server_code/server_payments/service.py
    scope: {Owner: all, Manager: all, Admin: none, Staff: none, Customer: none, SignedOut: none}
    returns: [id, status]
    step_up: true

forms:
  bookings.BookingCalendarForm: {Owner: all, Manager: all, Admin: all, Staff: own, Customer: none, SignedOut: none}

settings_tabs:
  PaymentGateway: {Owner: all, Manager: none, Admin: none, Staff: none, Customer: none, SignedOut: none}

# Fields each role may change, where it differs by role (IN-04, ASVS 8.2.3).
writable_fields:
  bookings:
    Owner: [start, end, status, notes]
    Staff: [notes]
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\access-matrix.yaml`

Lines 1 to 3. The matrix of this application: head and roles; server_functions from line 4, forms 1515, settings_tabs 1573, writable_fields 1590

~~~~
# Mybizz-FDA App 1: access matrix (DC-05). Scopes: all, own, none.
# 'own' for Staff: own or assigned rows, as each feature specification states.
roles: [Owner, Manager, Admin, Staff, Customer, SignedOut]
~~~~
