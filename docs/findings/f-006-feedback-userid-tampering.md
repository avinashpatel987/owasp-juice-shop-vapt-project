# F-006 — Feedback author ID can be changed by the client

| Item | Result |
|---|---|
| Status | Confirmed |
| Severity | **Medium — CVSS 3.1: 4.3** |
| Endpoint | `POST /api/Feedbacks/` |
| CWE | CWE-915 — Improperly Controlled Modification of Dynamically-Determined Object Attributes |
| OWASP Top 10:2025 | **A01 — Broken Access Control** |
| CVSS vector | `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:L/A:N` |

## What I observed

While signed in as Account B (user ID `26`), I captured a normal feedback submission. In Repeater, I changed the JSON field `UserId` from `26` to `25` and kept Account B's session. The server returned `201 Created`; the new record in the response contained `UserId: 25`.

The request body used for the test was:

```json
{"UserId":25,"captchaId":0,"captcha":"37","comment":"Testing feedback submission from Account B.","rating":3}
```

## Impact

A logged-in user can create a feedback record attributed to a different user ID because the server accepts a client-controlled object attribute. This can misattribute feedback and reduce trust in feedback records. It does not show account takeover or access to the other user's account.

CWE-915 is used because the tested weakness is uncontrolled modification of the feedback object's `UserId` attribute from client input. CWE-639 is more specifically about using a user-controlled key to bypass authorization when accessing an existing object; that was the behaviour documented separately in F-003.

## Evidence

- `../../evidence/f-006-feedback-userid-tampering/http/01-forged-feedback.request.txt`
- `../../evidence/f-006-feedback-userid-tampering/http/01-forged-feedback.response.txt`
- `../../evidence/f-006-feedback-userid-tampering/screenshots/01-forged-feedback.png` (unedited, separate supporting submission; it is not the exact request/response exchange represented by the text pair)

The sanitized text pair is the primary evidence for the tested JSON value and returned `UserId: 25`. The screenshot is retained as contextual support. Its displayed request/response content lengths differ from those in the text pair.

## Fix

Do not accept the feedback author ID from the client. Derive it from the authenticated server-side identity and reject or ignore a conflicting `UserId` field.
