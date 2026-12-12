# F-006 — Feedback author ID can be changed by the client

| Item | Result |
|---|---|
| Status | Confirmed |
| Severity | **Medium — CVSS 3.1: 4.3** |
| Endpoint | `POST /api/Feedbacks/` |
| CWE | CWE-639 — Authorization Bypass Through User-Controlled Key |
| OWASP Top 10:2025 | **A01 — Broken Access Control** |
| CVSS vector | `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:L/A:N` |

## What I observed

While signed in as Account B (user ID `26`), I captured a normal feedback submission. In Repeater, I changed the JSON field `UserId` from `26` to `25` and kept Account B's session. The server returned `201 Created`; the new record in the response contained `UserId: 25`.

The request body used for the test was:

```json
{"UserId":25,"captchaId":0,"captcha":"37","comment":"Testing feedback submission from Account B.","rating":3}
```

## Impact

A logged-in user can create a feedback record attributed to a different user ID. This can misattribute feedback and reduce trust in feedback records. It does not show account takeover or access to the other user's account.

## Evidence

- `../../evidence/f-006-feedback-userid-tampering/http/01-forged-feedback.request.txt`
- `../../evidence/f-006-feedback-userid-tampering/http/01-forged-feedback.response.txt`
- `../../evidence/f-006-feedback-userid-tampering/screenshots/01-forged-feedback.png` (supporting visual evidence; the request/response text above records the changed ID)

## Fix

Do not accept the feedback author ID from the client. Derive it from the authenticated server-side identity and reject or ignore a conflicting `UserId` field.

