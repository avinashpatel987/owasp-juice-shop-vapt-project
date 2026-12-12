# F-003 — Cross-account basket read (BOLA)

| Item | Result |
|---|---|
| Status | Confirmed |
| Severity | **Medium — CVSS 3.1: 4.3** |
| Endpoint | `GET /rest/basket/:id` |
| CWE | CWE-639 — Authorization Bypass Through User-Controlled Key |
| OWASP Top 10:2025 | **A01 — Broken Access Control** |
| CVSS vector | `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N` |

## What I observed

Two test accounts were used. Account A owned basket `6` (user ID `25`) and Account B owned basket `7` (user ID `26`). While authenticated as Account B, I requested `GET /rest/basket/6`. The server returned `200 OK` and included basket `6`, its owner ID, and its product data.

The request was authenticated as Account B; only the basket ID in the URL referred to Account A's basket.

## Impact

An authenticated customer can read another customer's basket by changing the basket ID. Basket contents may reveal shopping choices and account-linked activity. The demonstrated access was read-only.

## Evidence

- `../../evidence/f-003-basket-bola/http/01-account-a-own-basket.request.txt` and `.response.txt`
- `../../evidence/f-003-basket-bola/http/02-account-b-own-basket.request.txt` and `.response.txt`
- `../../evidence/f-003-basket-bola/http/03-account-b-reads-account-a-basket.request.txt` and `.response.txt`
- `../../evidence/f-003-basket-bola/screenshots/01-account-a-basket.png`
- `../../evidence/f-003-basket-bola/screenshots/02-account-b-basket.png`
- `../../evidence/f-003-basket-bola/screenshots/03-cross-account-basket-read.png`

## Fix

Check basket ownership on the server for every basket operation. Retrieve the basket in the context of the authenticated user or reject the request when the user does not own it. Do not rely on the basket ID being difficult to guess.

