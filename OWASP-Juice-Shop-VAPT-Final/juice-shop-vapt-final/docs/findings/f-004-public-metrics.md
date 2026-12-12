# F-004 — Public metrics endpoint

| Item | Result |
|---|---|
| Status | Confirmed |
| Severity | **Medium — CVSS 3.1: 5.3** |
| Endpoint | `GET /metrics` |
| CWE | CWE-200 — Exposure of Sensitive Information to an Unauthorized Actor |
| OWASP Top 10:2025 | **A02 — Security Misconfiguration** |
| CVSS vector | `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N` |

## What I observed

The endpoint returned Prometheus-format metrics with `200 OK` when requested without a cookie or authorization header. The response included HTTP request totals, startup task durations, file-upload counters, LLM counters, process metrics, and the Juice Shop version.

An extra blank line in my request put the `Connection: keep-alive` header in the body.

## Impact

The response exposes operational details that can help someone profile the application and its runtime. The sample reviewed did not contain credentials or direct user records. The score uses Low confidentiality impact for the exposed operational information.

## Evidence

Evidence files:

- `../../evidence/f-004-public-metrics/http/01-unauthenticated-metrics.request.txt`
- `../../evidence/f-004-public-metrics/http/01-unauthenticated-metrics.response.txt`
- `../../evidence/f-004-public-metrics/screenshots/01-unauthenticated-metrics.png`

The request contains no cookie or authorization header; the response is `200 OK`.

## Fix

Keep metrics on an internal interface or restrict the endpoint through network policy and an authenticated monitoring identity. Review metric labels so they do not include user identifiers, request data, or secrets.

