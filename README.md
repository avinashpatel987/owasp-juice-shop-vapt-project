# OWASP Juice Shop — Web VAPT Practice Project

I used a local OWASP Juice Shop v20.2.0 container to practise a web application security assessment. The target was `http://127.0.0.1:3000`. I used the browser launched from Burp Suite, Proxy HTTP history and Repeater to inspect requests and verify the results.

The assessment covered six issues: SQL injection in the login flow, DOM-based XSS in search, cross-account basket access, public metrics, direct access to a confidential-labelled file, and feedback author ID tampering. The report records the observed behaviour, impact, severity and suggested fixes.

## Findings

| ID | Finding | CVSS 3.1 | Severity |
|---|---|---:|---|
| F-001 | SQL injection in login; administrator session returned | 9.8 | Critical |
| F-002 | DOM-based XSS in search | 6.1 | Medium |
| F-003 | Cross-account basket read | 4.3 | Medium |
| F-004 | Unauthenticated access to `/metrics` | 5.3 | Medium |
| F-005 | Unauthenticated access to `acquisitions.md` | 5.3 | Medium |
| F-006 | Feedback record created with another user's ID | 4.3 | Medium |

The [assessment report](docs/assessment-report.md) contains the scope, method, finding summaries, CVSS vectors and OWASP Top 10:2025 mapping. Detailed notes for each issue are in `docs/findings/`.

## Run the lab

From the project folder, run:

```powershell
docker compose -f .\lab\compose.yaml up -d
```

Open `http://127.0.0.1:3000` in the browser launched from Burp Suite. The Compose file binds the port to loopback; keep it that way for this intentionally vulnerable application. To stop the lab:

```powershell
docker compose -f .\lab\compose.yaml down
```

See `lab/README.md` for setup details.

## Version note

The assessment deliberately uses the pinned image `bkimminich/juice-shop:v20.2.0` so the lab can be reproduced against the exact version tested. This was not the latest Juice Shop release at the time of the assessment: v20.5.0 was released on 28 November 2026. The findings in this repository are observations against v20.2.0; they should not be assumed to apply unchanged to later versions. See the [Juice Shop release history](https://github.com/juice-shop/juice-shop/releases).

## Project layout

```text
README.md
docs/
  assessment-report.md
  references.md
  findings/
lab/
evidence/
  baseline/
  f-001-sql-injection-login/
  f-002-dom-xss-search/
  f-003-basket-bola/
  f-004-public-metrics/
  f-005-public-confidential-file/
  f-006-feedback-userid-tampering/
results/
```

This is an independent practice project using OWASP Juice Shop. It is not an assessment of a production service and is not endorsed by OWASP.
