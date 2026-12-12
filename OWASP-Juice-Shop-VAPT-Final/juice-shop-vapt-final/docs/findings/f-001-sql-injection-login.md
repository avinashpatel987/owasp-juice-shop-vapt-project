# F-001 — SQL injection in the login flow

| Item | Result |
|---|---|
| Status | Confirmed |
| Severity | **Critical — CVSS 3.1: 9.8** |
| Endpoint | `POST /rest/user/login` |
| CWE | CWE-89 — SQL Injection |
| OWASP Top 10:2025 | **A05 — Injection** |
| CVSS vector | `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` |

## What I observed

Submitting a single quote in the email field caused a `500 Internal Server Error`. The response exposed a SQLite error and the SQL statement used by the login flow. A second request with a Boolean condition in the email field was accepted. The response was `200 OK` and identified the authenticated account as `admin@juice-sh.op`. The application then displayed the administrator interface.

The tested injection value was:

```text
' OR true--
```

The password in the saved request copy is masked. The JWT in the response copy is redacted; the administrator email remains visible because it is part of the proof.

## Impact

An unauthenticated user can bypass the login check and obtain an administrator session in the tested application build. The Critical score assumes the administrator role has broad read, write, and administrative authority within the application. I did not perform destructive administrative actions to measure those permissions individually.

## Evidence

- `../../evidence/f-001-sql-injection-login/http/01-malformed-email.request.txt`
- `../../evidence/f-001-sql-injection-login/http/01-malformed-email.response.txt`
- `../../evidence/f-001-sql-injection-login/http/02-login-bypass.request.txt`
- `../../evidence/f-001-sql-injection-login/http/02-login-bypass.response.txt`
- `../../evidence/f-001-sql-injection-login/screenshots/01-login-test-error.png`
- `../../evidence/f-001-sql-injection-login/screenshots/02-auth-bypass.png`
- `../../evidence/f-001-sql-injection-login/screenshots/03-admin-session.png`

## Fix

Use parameterized queries or the ORM's parameter-binding API. Do not build SQL by concatenating user input. Return a generic login error to the browser and keep database errors and SQL text in server-side logs. Add regression tests for quotes and Boolean expressions in every login input.

