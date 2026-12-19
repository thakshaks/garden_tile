# Garden Tile production setup

Use the production override for a fresh installation. Plain `docker compose up` runs the development configuration. The override uses project name `garden-tile-production` and separate database, media and Redis volumes. Do not point it at the development project or reuse its volumes.

## Before starting

Use Docker Compose 2.24.4 or newer with support for `!override`. Use a host compatible with the configured PostGIS image. ARM compatibility is a separate deployment step.

1. Point the DNS name at the server. Allow inbound web traffic only on TCP 80 and 443. Restrict administrative access separately.
2. From the repository root, run `python infra/create_production_env.py garden.example.org` with the real hostname. The generator refuses to overwrite an existing file. Keep the generated `.env.production` private and backed up. On Windows restrict file permissions to the deployment account. Remove conflicting exported environment variables before running Compose.
3. Supply a certificate chain at `infra/tls/fullchain.pem` and its matching private key at `infra/tls/privkey.pem`. Both must be readable by the gateway. Arrange renewal separately. Use DNS validation if port 80 is already redirecting requests.
4. Set `OPENAI_API_KEY` only if enabling paid Plant Doctor calls. Keep the generated keys unchanged. Docker administrators can inspect container environment values. Do not publish expanded Compose output or logs containing secrets.

## Start and check

Run from the repository root. These commands publish the web gateway on the server.

~~~sh
docker compose --env-file .env.production -f compose.yaml -f compose.production.yaml config --quiet
docker compose --env-file .env.production -f compose.yaml -f compose.production.yaml up -d --build --wait --wait-timeout 360
docker compose --env-file .env.production -f compose.yaml -f compose.production.yaml ps
docker compose --env-file .env.production -f compose.yaml -f compose.production.yaml exec -T core python manage.py check --deploy
~~~

Open the HTTPS login page on the configured hostname. Confirm that HTTP redirects to HTTPS, sign in, create a private plant, reload and sign out. Check that only the gateway publishes host ports. Production hides internal service health routes, so use Compose health status instead of the development smoke script.

Django may report W005 and W021. This configuration applies one day of HSTS to the selected hostname only. Leave subdomain coverage and preload off until the domain owner has verified HTTPS support across all affected hosts and chosen a long-term policy.

## Local HTTPS verification

Use a disposable project with empty volumes. The script registers a new account. Use a temporary environment generated for `127.0.0.1` and a test certificate whose IP subject alternative name includes `127.0.0.1`. In a test-only final Compose override replace the gateway ports with the following bindings and mount the test certificate directory at `/etc/nginx/tls` read-only.

~~~yaml
services:
  gateway:
    ports: !override
      - "127.0.0.1:18082:80"
      - "127.0.0.1:18443:443"
~~~

Start with a unique project name using `-p` and the test override last. Run `python tests/production_check.py path/to/test/fullchain.pem`. The test verifies the redirect, certificate trust, private API boundaries, session cookies, recommendations and logout. Remove the disposable project and its test volumes only after confirming the project name.

## Operational notes

- TLS terminates at Nginx. Core trusts the scheme header overwritten by this gateway. Keep Core off host ports. Authentication and Plant Doctor calls have per-IP limits. Revisit limits for shared networks or an upstream proxy.
- The production SQL script provisions separate application logins on an empty database volume. Replacing the environment file alone cannot rotate existing database passwords. Coordinate role changes, backup and service restarts before rotating credentials.
- Back up PostgreSQL, uploaded media, Redis and secrets before upgrades. Verify restores separately. Avoid volume deletion during normal shutdown.
- After certificate renewal run the same Compose command prefix followed by `exec gateway nginx -t` and then `exec gateway nginx -s reload`.
- No cloud resources, certificate renewal, monitoring or off-host backups are provisioned by these files.

Review the [Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/) and [Compose override rules](https://docs.docker.com/compose/how-tos/multiple-compose-files/merge/) before changing the gateway or deployment settings.
