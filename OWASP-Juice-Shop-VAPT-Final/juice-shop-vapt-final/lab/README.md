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

The lab used the pinned image `bkimminich/juice-shop:v20.2.0`. Confirm the container image before testing:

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

## Test accounts

Two synthetic accounts were used for the basket and feedback checks. Their identifying email addresses and tokens are intentionally omitted from the repository. The assessment refers to them as Account A (user ID 25) and Account B (user ID 26), matching the captured local test data.

## Stop the lab

```powershell
docker compose -f .\lab\compose.yaml down
```

The Compose service does not declare a persistent volume. Treat container removal as a lab reset only after confirming the data behaviour of the image in use.
