# Local lab setup

## Requirements

- Docker Desktop or Docker Engine with Docker Compose v2.
- Burp Suite, using its built-in browser or a browser configured to use the Burp proxy.

## Start the application

Run these commands from the project root:

```powershell
docker compose -f .\lab\compose.yaml pull
docker compose -f .\lab\compose.yaml up -d
docker compose -f .\lab\compose.yaml ps
```

The target should be available at `http://127.0.0.1:3000`. The Compose file binds the published port to `127.0.0.1`; do not change it to `0.0.0.0` for this deliberately vulnerable application.

Check the response from PowerShell:

```powershell
curl.exe -I http://127.0.0.1:3000/
```

The assessment used the pinned image `bkimminich/juice-shop:v20.2.0` to preserve the tested environment. It was not the latest release at the time: Juice Shop v20.5.0 was released on 28 November 2026. Do not change the pinned image and assume the findings still apply; assess and retest any different version separately. See the [release history](https://github.com/juice-shop/juice-shop/releases).

Confirm the container image before testing:

```powershell
docker compose -f .\lab\compose.yaml images
```

## Use Burp

1. Start Burp Suite.
2. Open **Proxy → Intercept** and select **Open browser**.
3. Browse to the local Juice Shop URL.
4. Confirm the requests appear under **Proxy → HTTP history**.
5. Send individual requests to **Repeater** when a controlled parameter change is needed.

Keep the Burp target scope limited to `127.0.0.1:3000`. Do not point these test steps at the public demo or any other installation.

## Test accounts and evidence handling

Two synthetic accounts were used for the basket and feedback checks. The assessment refers to them as Account A (user ID `25`) and Account B (user ID `26`).

The HTTP text copies mask account email addresses and redact session tokens where appropriate. The original screenshots are intentionally unedited and may visibly show disposable lab account identifiers, credentials and session tokens. This means the account details and secrets are **not fully omitted from the repository**. The screenshots are retained unchanged as original evidence; treat every displayed credential or token as exposed and never reuse it. Keep the repository private while these screenshots are present. These are local training accounts, not real customer accounts.

## Stop the lab

```powershell
docker compose -f .\lab\compose.yaml down
```

The Compose service does not declare a persistent volume. Treat container removal as a lab reset only after confirming the data behaviour of the image in use.
