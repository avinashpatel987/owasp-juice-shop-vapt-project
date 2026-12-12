# F-005 — Unauthenticated access to `acquisitions.md`

| Item | Result |
|---|---|
| Status | Confirmed |
| Severity | **Medium — CVSS 3.1: 5.3** |
| Resource | `GET /ftp/acquisitions.md` |
| CWE | CWE-552 — Files or Directories Accessible to External Parties |
| OWASP Top 10:2025 | **A02 — Security Misconfiguration** |
| CVSS vector | `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N` |

## What I observed

The `/ftp` page displayed a directory listing that included `acquisitions.md`. I then requested the file directly without a cookie or authorization header. The server returned `200 OK` and the 909-byte Markdown document. The document labels itself confidential and describes planned acquisitions.

The content is fictional Juice Shop training data. An extra blank line in my request put the `Connection: keep-alive` header in the body.

The `/ftp` listing itself was viewed while signed in. This finding is about direct anonymous access to the document, not anonymous directory-index access.

## Impact

A similar deployment could expose internal documents if they are placed in a public web directory. The sample demonstrates the access-control failure, but it does not contain real commercial information.

## Evidence

Evidence files:

- `../../evidence/f-005-public-confidential-file/http/01-unauthenticated-file.request.txt`
- `../../evidence/f-005-public-confidential-file/http/01-unauthenticated-file.response.txt`
- `../../evidence/f-005-public-confidential-file/screenshots/01-unauthenticated-confidential-file.png`

The request contains no cookie or authorization header; the response is `200 OK`.

## Fix

Keep confidential documents outside the web root and serve them through an authorization-checked route. Disable directory indexing where it is not needed. Add a deployment check for backup, temporary, and internal files in public asset directories.

