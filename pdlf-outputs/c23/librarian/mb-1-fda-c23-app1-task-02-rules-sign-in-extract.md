---
title: "mb-1-fda-c23-app1-task-02-rules-sign-in-extract"
doc-id: "mb-09205332"
updated: "2027-01-01"
type: record
aliases: ["mb-09205332"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 02: the rules of sign-in, passwords, second factor, lost factor, forgotten password, sessions, limits and safe messages

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-001\scope.md` > Accounts and roles

Lines 25 to 36. Roles and server enforcement

~~~~
1. Every person who signs in holds one user account with exactly one role: Owner, Manager, Admin, Staff or Customer. A Visitor has no account. A Customer who only books or buys does so as a guest, without an account.
2. Each instance has at least one active Owner and may have several; every Owner holds the whole Owner role. Manager, Admin and Staff may number any amount, and every team member is included in the price; Customer accounts are unlimited.
3. What each role may do, in every product:
   1. **Owner:** everything, including the Vault (f-002), financial settings and user management.
   2. **Manager:** day-to-day management (bookings, customers, marketing, reporting) and the user management of rule 16. No Vault, no financial settings.
   3. **Admin:** bookings and customers. No financial reporting, no settings, no Vault.
   4. **Staff:** the daily work each feature gives the role, limited to the Staff member's own calendar and the records assigned to that Staff member.
   5. **Customer:** the Customer's own records, in the customer portal (f-025).

   Each feature's specification names the roles allowed to call each of its functions, within these limits.
4. A feature may define a permission flag that an Owner grants to a named team member. A flag never gives more than the Owner role holds and never gives access to the Vault.
5. Every server function checks the caller's role, and any permission flag, on the server before it does anything. The screens hide what a role cannot use, but the server is the only enforcement.
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-001\scope.md` > Rules

Lines 40 to 58. Accounts, passwords, second factors (lost factor: rule 12), lock, idle end, fresh sign-in

~~~~
6. Accounts are created only by the server; nobody signs up alone.
   1. The first Owner account of a client instance is created by Mgmt's New client action (`mb-5-mgmt` f-071), with a welcome email holding a link to set a password.
   2. Team members are created by invitation (rule 16).
   3. Customer accounts are created by the feature that gives the Customer portal access (f-025, and `mb-2-subs` f-051 when a Visitor joins a plan).
7. No password is ever sent by email. Every new account sets its own password from an emailed single-use, time-limited link.
8. A user confirms the email address before the first sign-in.

### Passwords and second factors

9. A password has at least 8 characters, and at least 64 are allowed. No mix of upper case, lower case, numbers or symbols is required. A password found in a breach list is refused, as is one containing the application's name, the business's name or the user's email address.
10. Every account holder signs in with a password and a second factor: an authenticator app, a security key or the device's passkey. Demo sign-ins (f-014 rule 4) are the only sign-ins without a second factor; they exist only where `demo_mode` is on.
11. Every Owner's second factor is FIDO2 only (a security key or the device's passkey), which resists phishing. While any other kind of second factor is enrolled on an Owner's account, every Owner-only function is refused to that Owner. The Vault's own code (f-002) is not a sign-in second factor.
12. A user who loses a second factor resets it alone, through an emailed link valid for 10 minutes; the reset asks for the password. Mybizz never resets a user's password or second factor.

### Sign-in and sessions

13. Five failed sign-ins for one email address within 15 minutes lock sign-in for that address for 15 minutes, and the user is emailed that sign-in was locked.
14. A session ends after 30 minutes without activity; the user signs in again and returns to the same place. Sign-in is never remembered between sessions.
15. An action that needs a fresh second factor is accepted only within 5 minutes of a sign-in with password and second factor; otherwise the user signs in again first. The actions that need it are at least: Vault access, refunds above the set limit, role changes, Owner appointment, exports, payment gateway changes, price changes and a change of sign-in email (rule 24). The feature that owns each action names it in its specification.
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-001\scope.md` > Limits

Lines 81 to 89. Limits

~~~~
## Limits

- No self sign-up, no sign-in through Google, Facebook or other outside accounts, no single sign-on, and no sign-in by emailed link alone.
- No second factor by SMS or email code.
- No "remember me": sign-in never lasts beyond one session.
- Never fewer than one active Owner.
- Mybizz never resets a user's password or second factor, and never recovers an account whose owner has lost both the second factor and the email address.
- What each screen shows to each role is set by the feature that owns the screen, not here.
- Data exports and erasure requests are f-008 and f-009.
~~~~

### 4. `C:\dev\project-library-global\security-global\threat-models\sec-authentication-session.md` > Threat Model — Authentication and Session Threats

Lines 11 to 18. Threat and requirement

~~~~
## Applicable Threat

Weak password policy, session tokens that never expire, or a login/session mechanism an AI agent implements slightly wrong — e.g. a session check that passes when it shouldn't, or a password reset flow that leaks whether an email address exists in the system.

## Security Requirement

Real, existing numeric standards already apply and are binding, per f-001 ([[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md), rules 9 to 15). Every server function requiring a logged-in user must verify this server-side, never trust a client-side "is logged in" flag alone.

~~~~

### 5. `C:\dev\project-library-global\security-global\threat-models\sec-authentication-session.md` > Threat Model — Authentication and Session Threats

Lines 42 to 52. Messages must not reveal an account

~~~~
## Implementation Guidance

- Never accept a boolean or identifier from the client as proof of authentication.
- Password reset and login-failure messages must not reveal whether a given email address has an account — use identical wording for "wrong password" and "no such account."
- The 30-minute idle limit and `sessions_valid_after` are enforced by f-001's decorator (f-001 specification 1.5), not by Anvil; confirm every callable carries it.

## Verification Requirements

- Attempt a role-scoped server call with no active session; confirm rejection.
- Attempt a password reset for a non-existent email; confirm the response is identical to a valid email's response.
- Confirm no server function accepts a client-supplied "am I logged in" or "which user am I" parameter as its sole authentication check.
~~~~

### 6. `C:\dev\project-library-global\specifications-global\spec-security.md` > 1. RBAC and Data Access

Lines 22 to 26. Every server function checks the role

~~~~
- Every server function operating on application data carries an RBAC decorator.
- Role enforcement is always server-side. Client-side navigation visibility is a UX convenience
  only.
- All Data Tables are set to "No access" for client code — all data access goes through server
  functions.
~~~~

### 7. `C:\dev\project-library-global\specifications-global\spec-security.md` > 3. Shared Numeric Security Standards

Lines 33 to 41. Rate limits, signed out and signed in

~~~~
## 3. Shared Numeric Security Standards

Passwords, second factors and sessions are f-001 ([[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md)); how long audit rows are kept is in [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md).

| Standard | Value |
|---|---|
| Vault second factor | f-002 rules 7 to 9 ([[[default:shared-features/shared-f-002/scope\|The Vault]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md)) |
| Rate limit — unauthenticated | 10 requests/minute/IP, except an endpoint whose feature sets a limit of its own, and an endpoint that has already checked its caller's token or signature (f-009) |
| Rate limit — authenticated | 100 requests/minute/user |
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\threat-model.md` > Boundaries

Lines 34 to 35. Boundaries B2 and B3 of ticket 05

~~~~
| B2 | Browser to server | Changed client code, calling hidden functions, reading another record by id | Every server function states its access rule; tables `client: none`; identity from the session only; row ownership checked | A sessions; P rules | cloud/anvil-platform-responsibility-boundary; threat-models/broken-access-control-within-instance, insecure-direct-object-reference | ST-02, SC-05, BR-03 |
| B3 | Sign-in and session | Guessing, reuse of breached passwords, stolen session | Users service with second factor; lock after 5 failures; 30-minute idle end; fresh second factor for high-value actions | A factors; P limits | threat-models/authentication-session | ST-12, SC-01 to SC-04 |
~~~~
