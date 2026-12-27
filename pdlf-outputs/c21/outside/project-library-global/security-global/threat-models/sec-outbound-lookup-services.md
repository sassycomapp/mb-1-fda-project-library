---
title: "sec-outbound-lookup-services"
updated: "2026-12-27"
doc-id: "mb-012245f4"
---
# Threat Model — Outbound Look-up Service Threats

## Applicable Threat

The application asks an outside service a question about a value: whether a password is in a breach list, or what DNS records a domain holds. The question can disclose the value to the service or anyone on the way, a false or missing answer can let a bad value through, and an address taken from input can send the server to a place of an attacker's choosing.

## Security Requirement

- Nothing secret or personal leaves in a look-up. A password look-up sends only the first five characters of the password's SHA-1 hash; the comparison happens in the instance.
- The host is fixed in the code and on the application's list of allowed outbound hosts, reached over HTTPS; no part of the host comes from input.
- A domain name from input is validated as a domain name before it is looked up, and is never used as an address to fetch.
- An answer is data: it is checked for its expected shape and never run or shown unescaped.
- Each look-up has a time limit, and the feature's specification sets what happens when the service does not answer.

## Approved Pattern

```python
digest = hashlib.sha1(password.encode()).hexdigest().upper()
prefix, rest = digest[:5], digest[5:]
answer = requests.get('https://api.pwnedpasswords.com/range/' + prefix, timeout=5)
```

Only the prefix leaves; the instance searches the answer for the rest.

## Prohibited Pattern

```python
requests.get('https://lookup.example.com/check?password=' + password)
```

The whole value leaves the instance and is written into the other party's logs.

## Implementation Guidance

- Log that a look-up failed, never the value looked up.
- A new look-up service is a new integration ([[[default:security-global/requirements/sec-requirements-third-party-integration]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-third-party-integration.md)) and joins the allowed outbound hosts.

## Verification Requirements

- Capture the request of a password look-up; confirm it holds five hash characters and nothing else.
- Give a domain field a URL, an IP address and a path; confirm each is refused.
- Make the service not answer; confirm the behaviour the feature sets.

## Authoritative Sources

- [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md)
- [[[default:security-global/threat-models/sec-authentication-session]]](C:/dev/project-library-global/security-global/threat-models/sec-authentication-session.md)
- [[[default:security-global/threat-models/sec-injection-unsafe-input]]](C:/dev/project-library-global/security-global/threat-models/sec-injection-unsafe-input.md)

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.
