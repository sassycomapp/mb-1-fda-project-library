---
title: "sec-third-party-calendar-access"
updated: "2026-12-27"
doc-id: "mb-6aa358fc"
---
# Threat Model — Third-Party Calendar Access

## Applicable Threat

A team member connects a calendar held by an outside provider. A stolen refresh token reads or changes that person's calendar, a forged or replayed connection step links the wrong account, access wider than needed exposes private events, or access stays after the person leaves.

## Security Requirement

- Only the narrowest scopes the feature needs are asked for.
- The connection step carries a signed, short-lived, single-use `state` naming the instance and the user, checked again by the instance.
- A relay between the provider and the instance stores nothing and never sees a token.
- The refresh token is held in the Vault, one per member; the application's client id and secret are platform credentials, in no export.
- Event details are read only from the calendar the application made; the person's own calendar answers only free or busy.
- A change notice from the provider is accepted only with its channel token.
- Disconnecting, and deactivating the user, revoke the token and remove it.

## Approved Pattern

The connection, the two scopes (`calendar.freebusy` and `calendar.app.created`), the signed `state` and the stateless relay of [[[default:shared-features/shared-f-031/specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md) section 1.8.

## Prohibited Pattern

```python
# Asks for the whole calendar and keeps the token in a table
scope = 'https://www.googleapis.com/auth/calendar'
user['google_refresh_token'] = tokens['refresh_token']
```

Full access where free or busy is enough, and a token readable by anything that reads the table.

## Implementation Guidance

- A token the provider refuses marks the connection disconnected and tells the member.
- Renew a change-notice channel before it expires.
- A new scope is a new decision, with its own review.

## Verification Requirements

- Repeat a used `state`, and send an expired and an altered one; confirm each is refused.
- Send a change notice with a wrong channel token; confirm nothing changes.
- Deactivate a connected member; confirm the token is revoked and gone from the Vault.
- Search every table and export for the token and the client secret; confirm neither appears.

## Authoritative Sources

- [[[default:security-global/requirements/sec-requirements-third-party-integration]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-third-party-integration.md)
- [[[default:shared-features/shared-f-031/specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md)
- [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md)

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.
