# F-002 — DOM-based cross-site scripting in search

| Item | Result |
|---|---|
| Status | Confirmed |
| Severity | **Medium — CVSS 3.1: 6.1** |
| Affected area | Search route, `/#/search?q=...` |
| CWE | CWE-79 — Cross-site Scripting |
| OWASP Top 10:2025 | **A05 — Injection** (the 2025 category includes XSS) |
| CVSS vector | `CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N` |

## What I observed

Opening the crafted search URL caused JavaScript to run in the Juice Shop page and display an alert. The decoded value supplied as the search query was:

```html
<iframe src="javascript:alert('xss')">
```

The tested URL was:

```text
http://127.0.0.1:3000/#/search?q=%3Ciframe%20src%3D%22javascript:alert('xss')%22%3E
```

The part after `#` is a URL fragment. Browsers do not include the fragment in the HTTP request sent to the server. That is why there is no matching server-side request capture for the payload. The evidence for this test is the browser alert and the DOM inspection screenshots.

## Impact

A person who opens a crafted link can trigger script execution in the Juice Shop origin. The test established browser-side execution only; it did not test session theft, data extraction, or actions against another user's account.

## Evidence

- `../../evidence/f-002-dom-xss-search/screenshots/01-dom-xss-alert.png`
- `../../evidence/f-002-dom-xss-search/screenshots/02-search-results.png`
- `../../evidence/f-002-dom-xss-search/screenshots/03-dom-inspection.png`

## Fix

Render search input as text. Avoid inserting untrusted values through `innerHTML` or other HTML-parsing sinks. If rich HTML is required, sanitize it with a strict allowlist. Add tests that confirm markup supplied in the search query is rendered inertly.

