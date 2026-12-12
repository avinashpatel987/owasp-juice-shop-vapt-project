# Evidence index

The folders below contain the screenshots and HTTP text captures for each test. The screenshots are the original images from the project archive; they have not been cropped, edited or recreated. Screenshots are unedited and show credentials and tokens from a disposable local lab. None are used anywhere else. The HTTP text files are copies of the captured traffic with session tokens and other secrets redacted where needed.

| Folder | Contents |
|---|---|
| `baseline/` | Initial application response and browser screenshots |
| `f-001-sql-injection-login/` | Malformed-login and SQL-injection request/response text; login error, bypass response and administrator-session screenshots |
| `f-002-dom-xss-search/` | Search payload details and browser alert, results and DOM screenshots |
| `f-003-basket-bola/` | Account A/B basket requests and responses; screenshots of the baskets and cross-account read |
| `f-004-public-metrics/` | Unauthenticated metrics request/response and screenshot |
| `f-005-public-confidential-file/` | Unauthenticated file request/response and screenshot |
| `f-006-feedback-userid-tampering/` | Forged-feedback request/response and screenshot |

The text captures are sanitized copies. Do not use them as raw replay files where a value is marked `[REDACTED]` or masked.
