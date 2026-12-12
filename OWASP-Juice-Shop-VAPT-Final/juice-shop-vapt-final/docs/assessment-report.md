# Web application security assessment report

**Application:** OWASP Juice Shop v20.2.0  
**Target:** `http://127.0.0.1:3000`  
**Environment:** Local Docker Compose lab  
**Test dates:** 11–12 December 2026  
**Tools:** Burp Suite browser (Chromium), Burp Repeater, Docker Compose

## Summary

I tested a local copy of OWASP Juice Shop and reproduced six issues. The most serious was a login SQL injection that returned an administrator session. The other results involved DOM-based XSS, cross-account basket access, public metrics, an exposed confidential-labelled document, and feedback records being created with another user's ID.

| ID | Finding | CVSS 3.1 | Severity | OWASP Top 10:2025 |
|---|---|---:|---|---|
| F-001 | SQL injection in login; admin session returned | 9.8 | **Critical** | A05 — Injection |
| F-002 | DOM-based XSS in search | 6.1 | Medium | A05 — Injection |
| F-003 | Cross-account basket read | 4.3 | Medium | A01 — Broken Access Control |
| F-004 | Unauthenticated `/metrics` access | 5.3 | Medium | A02 — Security Misconfiguration |
| F-005 | Unauthenticated `acquisitions.md` access | 5.3 | Medium | A02 — Security Misconfiguration |
| F-006 | Feedback attribution changed through `UserId` | 4.3 | Medium | A01 — Broken Access Control |

Scores use CVSS v3.1 Base metrics. The vectors and assumptions are included in the individual findings. They are estimates for this lab scenario, not scores assigned by OWASP or the Juice Shop maintainers.

## Scope

Testing was limited to the local container published at `127.0.0.1:3000`, using the image `bkimminich/juice-shop:v20.2.0`. I tested the login flow, search page, basket API, metrics endpoint, FTP file area, and feedback API. Two synthetic accounts were used for the account-level tests.

The public Juice Shop demo, third-party services, production systems, real customer accounts, payment processing, denial-of-service testing and destructive testing were out of scope.

## How the tests were run

I started the application with Docker Compose, opened it in the browser launched from Burp Suite, and reviewed requests in Proxy HTTP history. Requests that needed a controlled change were sent to Repeater. I compared two accounts for the basket and feedback tests, and removed cookies and authorization headers when checking public access to `/metrics` and `acquisitions.md`.

The results below describe what the tests showed. They do not imply that every related operation or possible impact was tested.

## Findings

### F-001 — SQL injection in login

A single quote in the email field caused a SQLite error and exposed the SQL statement. The Boolean payload `' OR true--` was then accepted by `POST /rest/user/login`. The response returned `200 OK` and identified the authenticated account as `admin@juice-sh.op`. The browser subsequently displayed the administrator interface.

**Assessment:** CVSS 3.1 **9.8 Critical** — `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. The payload and administrator identity are retained in the sanitized text evidence; the JWT is redacted. The request/response text pair and the original screenshots are included under `evidence/f-001-sql-injection-login/`.

### F-002 — DOM-based XSS in search

The search URL used this decoded value:

```html
<iframe src="javascript:alert('xss')">
```

The browser displayed the JavaScript alert. The browser screenshots show the execution and DOM inspection. The URL-fragment detail and reason there is no server-side request capture are explained in the finding note.

**Assessment:** CVSS 3.1 **6.1 Medium** — `AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N`.

### F-003 — Cross-account basket read

Account A owned basket `6`; Account B owned basket `7`. While signed in as Account B, I requested `GET /rest/basket/6`. The server returned Account A's basket with `200 OK`.

**Assessment:** CVSS 3.1 **4.3 Medium** — `AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N`.

### F-004 — Public metrics endpoint

`GET /metrics` returned a Prometheus-format response without a cookie or authorization header. The response included request counts, startup task durations and process metrics. No credentials or user records were identified in the sample.

**Assessment:** CVSS 3.1 **5.3 Medium** — `AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N`. The request/response text export and the original screenshot are included under `evidence/f-004-public-metrics/`.

### F-005 — Public access to `acquisitions.md`

`GET /ftp/acquisitions.md` returned `200 OK` without a cookie or authorization header. The Markdown file labels itself confidential and describes planned acquisitions. This is fictional Juice Shop training content, not real business information.

**Assessment:** CVSS 3.1 **5.3 Medium** — `AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N`. The request/response text export and the original screenshot are included under `evidence/f-005-public-confidential-file/`. Anonymous access to the `/ftp` index was not established.

### F-006 — Feedback author ID tampering

While authenticated as Account B (user ID `26`), I changed the JSON `UserId` field to `25`. The server returned `201 Created` and a feedback record with `UserId: 25`.

**Assessment:** CVSS 3.1 **4.3 Medium** — `AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:L/A:N`. The request/response text pair records `UserId: 25`; the original screenshot is included as supporting visual evidence.

## Recommendations

1. Use parameterized SQL and return generic login errors.
2. Render search input as text and avoid unsafe HTML sinks.
3. Check basket ownership on every operation using the authenticated user.
4. Keep metrics internal or require an authenticated monitoring identity.
5. Move confidential and backup files outside public web directories; serve protected files through authorization-checked routes.
6. Set feedback ownership from the authenticated server-side identity, not a client-supplied `UserId`.

## Evidence notes

The original screenshots are included without image edits. The HTTP text captures are sanitized copies. Two details are worth keeping in mind when reading them:

- The F-001 bypass response text is timestamped 10:19:25, while the Burp screenshot shows a later send. They are separate pieces of evidence, not a screenshot and transcript from the same request/response exchange.
- An extra blank line in my F-004 and F-005 requests put the `Connection: keep-alive` header in the body. The recorded responses were `200 OK`, and neither request contained a cookie or authorization header.
- For F-006, the request and response text show the modified `UserId: 25`. The screenshot is retained as supporting visual context; the text pair is the clearer record of the changed value.

No remediation was applied to the lab and no fix retest was performed.

## References

- [OWASP Top 10:2025](https://top10.owasp.org/2025/)
- [FIRST CVSS v3.1 specification](https://www.first.org/cvss/v3-1/specification-document)
- [FIRST CVSS v3.1 calculator](https://www.first.org/cvss/calculator/3-1)
- [OWASP Juice Shop project](https://owasp.org/www-project-juice-shop/)
- [OWASP Juice Shop Companion Guide](https://pwning.owasp-juice.shop/companion-guide/latest/)
