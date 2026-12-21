# Garden Tile contributor guide

These instructions apply to the original Garden Tile repository. Keep work inside this checkout. The sibling OCI project has separate configuration and should only change when explicitly requested.

## Find the right code

Read the [README](README.md) for setup and feature behaviour. Check [requirements](docs/Garden-Tile-Requirements.md) and [service diagrams](docs/Garden-Tile-Architecture-Diagrams.md) for design intent. Use the current code and Compose configuration to verify runtime behaviour.

| Area | Where to work |
| --- | --- |
| Responsive web app | `frontend/` uses React, TypeScript, Vite and Tailwind. Check desktop and phone layouts together. |
| Identity, profiles, groups, posts and private gardens | `services/core/` also runs the Celery worker and Beat scheduler. |
| Feed ranking and live updates | `services/feed/` consumes Redis Streams. Keep event handling idempotent and preserve deletion markers. Core checks post visibility. |
| Listings, events and geographic search | `services/marketplace/`, `services/events/` and `services/location/` own their respective data. Location uses PostGIS. |
| Shared Django runtime | `services/django/` affects all five Django services. Keep domain models and routes in the owning service. |
| Internal FastAPI endpoints | `services/recommendations/` ranks plants. `services/plant_doctor/` handles consented vision requests. |
| Operations | `infra/` holds gateway, database setup and CI scripts. `monitoring/` contains the developer-only dashboard. |

## Preserve access and privacy

- Verify the signed-in account, active profile, role and group membership on the server. Test a denied request as well as an allowed one. Keep staff access separate from owner permissions.
- Preserve session and CSRF checks. Keep private gardens, drafts and group-only posts private across feeds, shared links and profile changes.
- Preserve location rounding, opt-in local trends and separate consent for external forecasts and photo processing. Save an assessment only when requested.
- Keep API keys, local `.env` files, dashboard links and private uploads out of commits, logs and evidence. Use synthetic fixtures and offline vision tests by default.
- Keep the dashboard on loopback and the FastAPI services internal. Retain each Django service's schema ownership.

## Make and verify a change

1. Inspect `git status --short` and relevant tests first. Preserve unrelated edits. Keep the change focused and update documentation when behaviour changes.
2. Build from the repository root with `docker compose up --build --wait`. Images copy source at build time. Rebuild affected services before testing, including `core worker beat` for Core changes.
3. For model changes, generate migrations in the owning service. If generated inside a container, copy the migration files back to the service's source directory before rebuilding. Review the files and check migration drift.
4. Select checks below based on the change. Run broader checks for shared settings, permissions and cross-service changes. Use a disposable database for browser and recovery tests.
5. Review `git diff --check`, the diff and untracked files. Report what changed, which checks ran and any gaps. Leave commits, publication and deployment to explicit requests.

## Targeted checks

Run from the repository root with the stack running unless indicated otherwise.

| Change | Check |
| --- | --- |
| Gateway or integration | `python tests/smoke.py` |
| Django | `docker compose exec -T core python manage.py test domain --settings=config.test_settings`. Substitute `feed`, `marketplace` or `events` as needed. |
| Migration drift | `docker compose exec -T core python manage.py makemigrations --check --dry-run --settings=config.test_settings` for the affected service in the Django row |
| Location in PowerShell | `Get-Content -Raw tests/location_check.py \| docker compose exec -T location python manage.py shell` |
| Recommendations | `docker compose exec -T recommendations python -m unittest test_engine` |
| Plant Doctor | `docker compose exec -T plant-doctor python -m unittest test_vision` |
| Frontend | Run `npm ci` then `npm run build` inside `frontend/` with Node installed. Check the affected browser flow at both viewport sizes. |
| Dashboard | `python -m unittest discover -s tests -p test_dashboard.py` runs offline. Use `node tests/dashboard-e2e.cjs` for the browser flow. |

Follow the [workflow](.github/workflows/garden-tile.yml) for browser prerequisites and the [browser runner](infra/ci-browser.sh) for the offline doctor fixture. Keep recovery drills and CI volume cleanup away from persistent development data. Use `docker compose down` to stop locally while retaining volumes.

## Hackathon evidence

When recording a stage, include its goal, the actual work performed, changed paths, checks and outcomes. Link the relevant commit or workflow run when available. Record model names only when known. Distinguish simulated checks, live calls and untested assumptions. Keep evidence free of credentials and personal data.
