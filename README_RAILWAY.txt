GUILD GLORY - RAILWAY DEPLOYMENT

1. Push the contents of this ZIP to a GitHub repository (upload files, not the ZIP itself).
2. In Railway choose New Project -> Deploy from GitHub Repo and select the repository.
3. Add variables: ADMIN_PASSWORD (a strong unique password).
4. Railway should detect Python/Nixpacks. Start command is: python railway_start.py
5. Generate a public domain in Railway Settings -> Networking.
6. Open the generated HTTPS domain. Health endpoint: /api/ping

The launcher starts the aiohttp dashboard and attempts to resume saved bots from teams/ or accounts.json. New guild jobs are started by the existing API handler. The original interactive terminal wizard is intentionally not launched on a web host.

IMPORTANT LIMITATIONS
- The uploaded original ZIP did not include the original templates/ or assets/ folders. Basic replacement pages are included; they cannot reproduce the missing original design.
- Add a Railway Volume and mount it at /app/data only after configuring the app's data paths if you need durable accounts, users, teams and token cache. The current code writes beside main.py, so ephemeral deployments can lose generated data on redeploy.
- Game service connectivity, account creation, protocol compatibility and external game servers are not verified by packaging. Railway networking/terms may restrict game automation traffic.
- Keep credentials private. Do not commit account passwords, tokens, or private data to GitHub.
