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

## Scoring and interpretation

The values shown are CVSS v3.1 **Base scores**, not Environmental scores. A Base score describes the vulnerability's intrinsic characteristics; it is not a measurement of the risk posed by this loopback-only lab or of a particular production deployment. An organization should assess its own controls and asset importance using CVSS Environmental metrics where relevant.

Some impact metrics represent reasoned potential impact rather than actions directly exercised in this lab:

- **F-001:** The 9.8 vector assumes an administrator account has broad confidentiality, integrity and availability authority. The test established SQL injection and the return of an administrator session, but did not run destructive administrative actions or separately test every administrative permission.
- **F-002:** The 6.1 vector assumes that script execution in a visitor's browser could affect low levels of confidentiality and integrity within the affected application context. The test directly established an alert and injected iframe in the DOM; it did not test data extraction, account actions or persistent XSS.
- **F-004:** The 5.3 vector treats operational metrics as low-impact confidentiality information. The sample contained runtime and request metrics; no credentials or direct user records were identified.
- **F-005:** The 5.3 vector reflects exposure of a document presented by the application as confidential. The actual Juice Shop document is fictional training content and is not evidence of real commercial information being exposed.
- **F-006:** The 4.3 vector reflects the integrity impact of creating a feedback record attributed to another user. The test did not demonstrate account takeover or modification of that user's account.

These assumptions are stated so a reviewer can distinguish demonstrated behaviour from potential impact. The scores should not be read as proof that every listed impact was exercised.

## How the tests were run

I started the application with Docker Compose, opened it in the browser launched from Burp Suite, and reviewed requests in Proxy HTTP history. Requests that needed a controlled change were sent to Repeater. I compared two accounts for the basket and feedback tests, and removed cookies and authorization headers when checking public access to `/metrics` and `acquisitions.md`.

The results below describe what the tests showed. They do not imply that every related operation or possible impact was tested.

## Findings

### F-001 — SQL injection in login

A single quote in the email field caused a SQLite error and exposed the SQL statement. The Boolean payload `' OR true--` was then accepted by `POST /rest/user/login`. The response returned `200 OK` and identified the authenticated account as `admin@juice-sh.op`. The browser subsequently displayed the administrator interface.

**Assessment:** CVSS 3.1 **9.8 Critical** — `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. The payload and administrator identity are retained in the sanitized text evidence; the JWT in the text response is redacted. The request/response text pair and the original screenshots are included under `evidence/f-001-sql-injection-login/`.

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

`GET /metrics` returned a Prometheus-format response to a request without a cookie or authorization header. The response included request counts, startup task durations and process metrics. No credentials or direct user records were identified in the sample.

**Assessment:** CVSS 3.1 **5.3 Medium** — `AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N`. A sanitized text copy of the request/response and the unedited screenshot are included under `evidence/f-004-public-metrics/`. The saved request has an extra blank line: `Connection: keep-alive` appears in the body after the header/body separator, with `Content-Length: 26`. This capture is preserved as recorded and is not represented as a clean request export.

### F-005 — Public access to `acquisitions.md`

`GET /ftp/acquisitions.md` returned `200 OK` to a request without a cookie or authorization header. The Markdown file labels itself confidential and describes planned acquisitions. This is fictional Juice Shop training content, not real business information.

**Assessment:** CVSS 3.1 **5.3 Medium** — `AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N`. A sanitized text copy of the request/response and the unedited screenshot are included under `evidence/f-005-public-confidential-file/`. The saved request has an extra blank line: `Connection: keep-alive` appears in the body after the header/body separator, with `Content-Length: 26`. This capture is preserved as recorded and is not represented as a clean request export. Anonymous access to the `/ftp` index was not established.

### F-006 — Feedback author ID tampering

While authenticated as Account B (user ID `26`), I changed the JSON `UserId` field to `25`. The server returned `201 Created` and a feedback record with `UserId: 25`.

**Assessment:** CVSS 3.1 **4.3 Medium** — `AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:L/A:N`. The sanitized request/response text pair is the authoritative record of the modified `UserId: 25`. The unedited screenshot is a separate supporting submission, not a screenshot of the exact text-capture exchange.

## Recommendations

1. Use parameterized SQL and return generic login errors.
2. Render search input as text and avoid unsafe HTML sinks.
3. Check basket ownership on every operation using the authenticated user.
4. Keep metrics internal or require an authenticated monitoring identity.
5. Move confidential and backup files outside public web directories; serve protected files through authorization-checked routes.
6. Set feedback ownership from the authenticated server-side identity, not a client-supplied `UserId`.

## Evidence notes

The original screenshots are included without image edits. The HTTP text files are sanitized copies of captured traffic; they are not guaranteed to be byte-for-byte raw Burp exports.

- The F-001 bypass response text is timestamped 10:19:25, while the Burp screenshot shows a later send. They are separate pieces of evidence, not a screenshot and transcript from the same request/response exchange.
- The saved F-004 and F-005 requests contain an extra blank line. In each, `Connection: keep-alive` appears after the header/body separator and `Content-Length: 26` is present. The server returned `200 OK` to both requests; neither contained a cookie or authorization header. These original captures are retained, and no recapture is claimed.
- For F-006, the text request has `Content-Length: 109` and the text response has `Content-Length: 194`; the screenshot shows a different request/response exchange (including different displayed content lengths). The screenshot is contextual support only. The sanitized text pair is the primary evidence for the request body and returned `UserId: 25`.
- Unedited screenshots visibly contain disposable lab account information, credentials and session tokens. The private repository should remain private while these originals are included. Treat the displayed secrets as exposed and do not reuse them.

No remediation was applied to the lab and no fix retest was performed.

## References

- [OWASP Top 10:2025](https://top10.owasp.org/2025/)
- [FIRST CVSS v3.1 specification](https://www.first.org/cvss/v3-1/specification-document)
- [FIRST CVSS v3.1 calculator](https://www.first.org/cvss/calculator/3-1)
- [OWASP Juice Shop project](https://owasp.org/www-project-juice-shop/)
- [OWASP Juice Shop Companion Guide](https://pwning.owasp-juice.shop/companion-guide/latest/)
- [OWASP Juice Shop release history](https://github.com/juice-shop/juice-shop/releases) — v20.5.0 was released on 28 November 2026, after the pinned v20.2.0 test build.
