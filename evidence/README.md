# Evidence index

The folders below contain screenshots and HTTP text copies for each test. The 14 screenshots are the original images from the project archive; they have not been cropped, edited or recreated. They are intentionally unedited and visibly contain disposable local-lab account information, credentials and session tokens. Some values visible in screenshots are not redacted, even where corresponding HTTP text copies have been sanitized. Treat displayed secrets as exposed and do not reuse them. The repository should remain private while these original screenshots are included.

HTTP text files are sanitized copies of captured traffic, with session tokens and other secrets redacted where appropriate. They are evidence transcripts, not guaranteed byte-for-byte raw Burp exports. Do not use them as raw replay files where a value is marked `[REDACTED]` or masked.

| Folder | Contents |
|---|---|
| `baseline/` | Initial application response and browser screenshots |
| `f-001-sql-injection-login/` | Malformed-login and SQL-injection request/response text; login error, bypass response and administrator-session screenshots |
| `f-002-dom-xss-search/` | Search payload details and browser alert, results and DOM screenshots |
| `f-003-basket-bola/` | Account A/B basket requests and responses; screenshots of the baskets and cross-account read |
| `f-004-public-metrics/` | Sanitized text copy of the unauthenticated metrics request/response and an unedited screenshot; request formatting caveat is documented |
| `f-005-public-confidential-file/` | Sanitized text copy of the unauthenticated file request/response and an unedited screenshot; request formatting caveat is documented |
| `f-006-feedback-userid-tampering/` | Sanitized forged-feedback request/response text and a separate unedited supporting screenshot |

## Evidence limitations

- **F-001:** The bypass response text is timestamped 10:19:25, while the Burp screenshot shows a later send. They are separate evidence items, not a screenshot and transcript from the same exchange.
- **F-004 and F-005:** Each saved request contains an extra blank line, so `Connection: keep-alive` appears in the body after the header/body separator; each also shows `Content-Length: 26`. The server returned `200 OK` to both requests, which contained no cookie or authorization header. These captures are retained as recorded; no recapture is claimed.
- **F-006:** The screenshot is from a separate supporting submission, not the exact exchange represented by the sanitized text pair. The text pair is the primary evidence for the modified `UserId: 25` request and the server's response.
