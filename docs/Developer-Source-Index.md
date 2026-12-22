# Garden Tile • Developer source index

[Developer handbook](Garden-Tile-Developer-Handbook.md) · [Word edition](Garden-Tile-Developer-Handbook.docx) · [Source snapshot](https://github.com/thakshaks/garden_tile/tree/4bb882e4b9f267958d8e1400ac9134dc6bd6764a)

Use Find with a filename, handler or Redis key. Paths open the source at revision 4bb882e. Definitions link to their declaration lines. The Python list uses the syntax tree. The TypeScript and Node list follows named functions and arrow declarations. Imports include test-only and conditional dependencies. The connection lists combine local imports and selected HTTP, build and runtime links. A file can also be reached by a router, Docker, a scheduler or a test runner.

[HTTP declarations](#http-declarations) · [Redis operations](#redis-operations) · [Files](#files) · [Python packages](#python-packages) · [Standard libraries](#standard-libraries) · [Frontend lockfile](#frontend-lockfile)

## HTTP declarations

Django paths are shown with the browser prefix for Core and with container paths for the other services. The shared health handler lives at /health/ inside each Django image. See sections 13–15 for methods, fields, headers and response types. FastAPI paths below are relative to their named container.

| Path | Handler | Declaration |
| --- | --- | --- |
| `/health/` | health | [services/django/config/urls.py:15](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/urls.py#L15) |
| `/api/core/doctor/` | doctor | [services/core/domain/urls.py:17](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L17) |
| `/api/core/recommendations/` | recommendations | [services/core/domain/urls.py:18](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L18) |
| `/api/core/events/` | events | [services/core/domain/urls.py:19](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L19) |
| `/api/core/market/` | market | [services/core/domain/urls.py:20](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L20) |
| `/api/core/market/<int:photo_id>/photo/` | market | [services/core/domain/urls.py:21](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L21) |
| `/api/core/location/` | location | [services/core/domain/urls.py:22](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L22) |
| `/api/core/garden/` | garden | [services/core/domain/urls.py:23](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L23) |
| `/api/core/garden/<int:photo_id>/photo/` | garden | [services/core/domain/urls.py:24](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L24) |
| `/api/core/auth/<slug:action>/` | account | [services/core/domain/urls.py:25](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L25) |
| `/api/core/community/` | community | [services/core/domain/urls.py:26](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L26) |
| `/api/core/posts/` | posts | [services/core/domain/urls.py:27](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L27) |
| `/api/core/updates/` | updates | [services/core/domain/urls.py:28](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L28) |
| `/api/core/posts/<int:photo_id>/photo/` | posts | [services/core/domain/urls.py:29](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py#L29) |
| `/internal/rank/` | rank | [services/feed/domain/urls.py:6](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/urls.py#L6) |
| `/internal/discover/` | discover | [services/location/domain/urls.py:6](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/urls.py#L6) |
| `/internal/catalogue/` | market | [services/marketplace/domain/urls.py:6](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/urls.py#L6) |
| `/internal/calendar/` | calendar | [services/events/domain/urls.py:6](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/urls.py#L6) |
| `/health/` | GET health | [services/recommendations/main.py:15](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py#L15) |
| `/suggest/` | POST recommend | [services/recommendations/main.py:41](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py#L41) |
| `/health/` | GET health | [services/plant_doctor/main.py:8](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/main.py#L8) |
| `/status/` | GET status | [services/plant_doctor/vision.py:50](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py#L50) |
| `/analyse/` | POST diagnose | [services/plant_doctor/vision.py:82](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py#L82) |

## Redis operations

| Source | Expression |
| --- | --- |
| [services/django/config/settings.py:69](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py#L69) | `CELERY_BROKER_URL = redis_url + "/0"` |
| [services/django/config/settings.py:71](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py#L71) | `"BACKEND": "channels_redis.core.RedisChannelLayer",` |
| [services/core/domain/timeline.py:52](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py#L52) | `await channel.subscribe("feed:refresh")` |
| [services/core/domain/tasks.py:26](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tasks.py#L26) | `pipe.xadd("feed:events", {` |
| [services/core/domain/tasks.py:30](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tasks.py#L30) | `pipe.execute()` |
| [services/feed/domain/ranking.py:38](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py#L38) | `prefix = f"pages:{body['profile']}:{body['tab']}:"` |
| [services/feed/domain/ranking.py:40](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py#L40) | `raw = cache.get(prefix + cursor)` |
| [services/feed/domain/ranking.py:50](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py#L50) | `cache.setex(prefix + token, 600, json.dumps(ids[12:]))` |
| [services/feed/domain/consumer.py:27](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py#L27) | `cursor = await client.get("feed:checkpoint") or "0-0"` |
| [services/feed/domain/consumer.py:29](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py#L29) | `streams = await client.xread({"feed:events": cursor}, count=200, block=5000)` |
| [services/feed/domain/consumer.py:34](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py#L34) | `await client.set("feed:checkpoint", cursor)` |
| [services/feed/domain/consumer.py:35](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py#L35) | `await client.publish("feed:refresh", "refresh")` |
| [services/location/domain/discovery.py:35](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py#L35) | `cached = cache.get(key)` |
| [services/location/domain/discovery.py:38](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py#L38) | `if not cache.set("area-search", 1, nx=True, ex=2):` |
| [services/location/domain/discovery.py:49](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py#L49) | `cache.setex(key, 86400, json.dumps(response))` |

## Files

### Project entry points and packaging

#### [`.env.example`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.env.example)

Lists development overrides for Compose. Real environment files stay local.

#### [`.gitattributes`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.gitattributes)

Gives Git line-ending and binary-file rules for scripts and documents.

#### [`.gitignore`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.gitignore)

Excludes secrets, private media, local databases, build output and caches from ordinary staging.

#### [`.github/workflows/garden-tile.yml`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.github/workflows/garden-tile.yml)

Connects checkout, CI scripts, artifacts and the gated production deployment.

**Connects to**  [`infra/ci-browser.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-browser.sh), [`infra/ci-services.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-services.sh), [`infra/deploy.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/deploy.sh), [`tests/deploy.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/deploy.sh), [`tests/recovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py)

#### [`compose.yaml`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/compose.yaml)

Defines the local network, health checks, commands, ports and persistence for 13 services.

**Reached from**  [`demo.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/demo.py)

#### [`compose.production.yaml`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/compose.production.yaml)

Overrides credentials, environment, gateway and TLS settings for the production stack.

#### [`demo.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/demo.py)

Starts or stops the isolated demo. Sends the seed script to the Core management shell.

**Connects to**  [`compose.yaml`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/compose.yaml), [`infra/seed_demo.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/seed_demo.py)

**Definitions**  [compose](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/demo.py#L11) · [main](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/demo.py#L16)

**Imports**  `os`, `pathlib`, `subprocess`, `sys`

#### [`services/.dockerignore`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/.dockerignore)

Filters the backend build context before Docker copies shared and service code.

#### [`services/Dockerfile`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/Dockerfile)

Installs Django dependencies, adds GIS support for Location and overlays the selected service.

#### [`services/Dockerfile.ai`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/Dockerfile.ai)

Builds each FastAPI service. Adds the OpenAI SDK to the doctor image only.

#### [`services/requirements.txt`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/requirements.txt)

Specifies shared Django image dependency ranges and extras.

#### [`services/requirements-ai.txt`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/requirements-ai.txt)

Specifies FastAPI and Uvicorn ranges shared by the two internal APIs.

### Frontend build and application shell

#### [`frontend/.dockerignore`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/.dockerignore)

Keeps local dependencies, private configuration and artifacts outside the build context.

#### [`frontend/Dockerfile`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/Dockerfile)

Runs npm ci and the build. Copies dist into the frontend Nginx image.

#### [`frontend/index.html`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/index.html)

Provides the root DOM element and loads the application module.

**Connects to**  [`frontend/src/main.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/main.tsx)

#### [`frontend/package.json`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/package.json)

Defines development and production scripts and direct package constraints.

#### [`frontend/package-lock.json`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/package-lock.json)

Pins the resolved npm tree used by npm ci, including optional platform binaries.

#### [`frontend/tsconfig.json`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/tsconfig.json)

Defines the TypeScript and JSX checks run before Vite bundles the app.

#### [`frontend/vite.config.mts`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/vite.config.mts)

Configures Vite with the Tailwind plugin.

**Imports**  `@tailwindcss/vite`

#### [`frontend/src/main.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/main.tsx)

Loads fonts and global CSS. Renders Account into the root element.

**Reached from**  [`frontend/index.html`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/index.html)

**Connects to**  [`frontend/src/Account.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Account.tsx), [`frontend/src/style.css`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/style.css)

**Imports**  `./Account`, `./style.css`, `@fontsource-variable/dm-sans`, `@fontsource/lora/700.css`, `react-dom/client`

#### [`frontend/src/style.css`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/style.css)

Defines typography, navigation, tiles, forms, dialogs and responsive breakpoints.

**Reached from**  [`frontend/src/main.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/main.tsx)

#### [`frontend/src/Account.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Account.tsx)

Owns session state, chooses the login portal and passes an active identity to Shell.

**Reached from**  [`frontend/src/main.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/main.tsx)

**Connects to**  [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py)

**Definitions**  [Account](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Account.tsx#L9) · [call](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Account.tsx#L16) · [submit](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Account.tsx#L39)

**API paths or prefixes**  [/api/core/auth/](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Account.tsx#L20)

**Imports**  `./Shell`, `lucide-react`, `react`

#### [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx)

Maps URL fragments to components, builds navigation and aggregates search and alert results.

**Reached from**  [`frontend/src/Account.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Account.tsx), [`frontend/src/Community.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Community.tsx), [`frontend/src/Events.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx), [`frontend/src/Garden.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx), [`frontend/src/Market.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Market.tsx), [`frontend/src/Posts.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx)

**Connects to**  [`frontend/src/Community.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Community.tsx), [`frontend/src/Events.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx), [`frontend/src/Garden.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx), [`frontend/src/Market.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Market.tsx), [`frontend/src/Nearby.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Nearby.tsx), [`frontend/src/Posts.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx)

**Definitions**  [cover](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx#L19) · [Brand](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx#L20) · [Empty](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx#L21) · [Finder](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx#L25) · [add](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx#L34) · [Shell](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx#L60) · [links](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx#L69) · [change](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx#L73) · [open](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx#L77)

**API paths or prefixes**  [/api/core/](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx#L36)

**Imports**  `./Community`, `./Events`, `./Garden`, `./Market`, `./Nearby`, `./Posts`, `lucide-react`, `react`

### Frontend feature components

#### [`frontend/src/Community.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Community.tsx)

Renders groups, invitations, member controls and organisation follows. Posts updates to community/.

**Reached from**  [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx)

**Connects to**  [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx), [`services/core/domain/community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py)

**Definitions**  [Community](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Community.tsx#L10) · [update](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Community.tsx#L15) · [submit](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Community.tsx#L38)

**API paths or prefixes**  [/api/core/community/](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Community.tsx#L20)

**Imports**  `+g.name+`, `./Shell`, `react`

#### [`frontend/src/Posts.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx)

Reads feed tabs, renders cards, handles editing and reactions, opens SSE and embeds Events.

**Reached from**  [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx)

**Connects to**  [`frontend/src/Events.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx), [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx), [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py)

**Definitions**  [photo](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx#L11) · [Posts](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx#L13) · [load](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx#L31) · [edit](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx#L73) · [act](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx#L80) · [submit](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx#L108) · [share](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx#L113) · [actions](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx#L120) · [renderDetail](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx#L127)

**API paths or prefixes**  [/api/core/posts/](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx#L10) · [/api/core/updates/](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx#L54)

**Imports**  `./Events`, `./Shell`, `lucide-react`, `react`

#### [`frontend/src/Garden.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx)

Owns garden state, journal and reminder forms. Passes callbacks to Recommendations and Doctor.

**Reached from**  [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx)

**Connects to**  [`frontend/src/Doctor.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx), [`frontend/src/Recommendations.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Recommendations.tsx), [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx), [`services/core/domain/garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py)

**Definitions**  [local](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx#L11) · [today](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx#L14) · [photo](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx#L15) · [Garden](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx#L17) · [request](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx#L27) · [submit](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx#L63) · [change](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx#L76) · [plantForm](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx#L84) · [schedule](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx#L96)

**API paths or prefixes**  [/api/core/garden/](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx#L10)

**Imports**  `./Doctor`, `./Recommendations`, `./Shell`, `react`

#### [`frontend/src/Nearby.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Nearby.tsx)

Combines browser coordinates or search matches with radius and sharing preferences.

**Reached from**  [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx)

**Connects to**  [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py)

**Definitions**  [mapLink](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Nearby.tsx#L7) · [Nearby](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Nearby.tsx#L9) · [call](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Nearby.tsx#L18) · [locate](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Nearby.tsx#L49) · [select](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Nearby.tsx#L60) · [manual](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Nearby.tsx#L65)

**API paths or prefixes**  [/api/core/location/](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Nearby.tsx#L31)

**Imports**  `react`

#### [`frontend/src/Recommendations.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Recommendations.tsx)

Submits growing conditions and calls the Garden add callback for selected suggestions.

**Reached from**  [`frontend/src/Garden.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx)

**Connects to**  [`services/core/domain/recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py)

**Definitions**  [Recommendations](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Recommendations.tsx#L7) · [submit](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Recommendations.tsx#L14)

**API paths or prefixes**  [/api/core/recommendations/](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Recommendations.tsx#L22)

**Imports**  `react`

#### [`frontend/src/Doctor.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx)

Checks provider configuration, submits a photo and consent, displays Report and matches Supplies against the market.

**Reached from**  [`frontend/src/Garden.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx)

**Connects to**  [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py)

**Definitions**  [Supplies](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx#L13) · [find](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx#L16) · [Report](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx#L41) · [Doctor](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx#L57) · [check](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx#L64) · [analyse](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx#L72)

**API paths or prefixes**  [/api/core/doctor/](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx#L11) · [/api/core/market/](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx#L18)

**Imports**  `react`

#### [`frontend/src/Market.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Market.tsx)

Reads stores and items. Applies filters, opens store and item detail routes and submits listing and store edits.

**Reached from**  [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx)

**Connects to**  [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py)

**Definitions**  [Market](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Market.tsx#L11) · [matches](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Market.tsx#L24) · [visit](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Market.tsx#L31) · [sync](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Market.tsx#L34) · [submit](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Market.tsx#L51)

**API paths or prefixes**  [/api/core/market/](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Market.tsx#L9)

**Imports**  `./Shell`, `react`

#### [`frontend/src/Events.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx)

Draws cards and posters. Handles calendar publishing, forwarding, registrations, guest lists and cancellations.

**Reached from**  [`frontend/src/Posts.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx), [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx)

**Connects to**  [`frontend/src/Shell.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx), [`services/core/domain/events.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py)

**Definitions**  [local](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx#L9) · [when](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx#L13) · [Poster](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx#L15) · [line](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx#L29) · [wrap](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx#L33) · [Events](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx#L63) · [refresh](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx#L71) · [save](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx#L93) · [card](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx#L104)

**API paths or prefixes**  [/api/core/events/](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx#L8)

**Imports**  `./Shell`, `react`

### Django runtime and Core

#### [`services/django/manage.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/manage.py)

Runs Django administration, migrations, tests and the demo shell for the chosen image.

**Imports**  `django.core.management`, `os`, `sys`

#### [`services/django/config/settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py)

Chooses Django apps, sessions, credentials, database role, media root and Redis connections.

**Reached from**  [`services/core/config/test_settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/config/test_settings.py), [`services/events/config/test_settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/config/test_settings.py), [`services/feed/config/test_settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/config/test_settings.py), [`services/marketplace/config/test_settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/config/test_settings.py)

**Definitions**  [credential](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py#L12)

**Imports**  `django.core.exceptions`, `os`, `urllib.parse`

#### [`services/django/config/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/urls.py)

Mounts health/ and the selected service’s domain.urls at the root.

**Reached from**  [`services/django/config/asgi.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/asgi.py)

**Connects to**  [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py), [`services/events/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/urls.py), [`services/feed/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/urls.py), [`services/location/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/urls.py), [`services/marketplace/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/urls.py)

**Definitions**  [health](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/urls.py#L7)

**Imports**  `django.conf`, `django.db`, `django.http`, `django.urls`

#### [`services/django/config/asgi.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/asgi.py)

Delegates HTTP to Django. Starts and cancels the asynchronous stream reader in Feed.

**Connects to**  [`services/django/config/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/urls.py), [`services/feed/domain/consumer.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py)

**Definitions**  [application](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/asgi.py#L8)

**Imports**  `asyncio`, `django.core.asgi`, `domain.consumer`, `os`

#### [`services/core/config/celery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/config/celery.py)

Loads settings, discovers tasks and defines the two Beat schedules.

**Connects to**  [`services/core/domain/tasks.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tasks.py)

**Imports**  `celery`, `os`

#### [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py)

Binds browser-facing paths to Core views including photos and the updates stream.

**Reached from**  [`services/django/config/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/urls.py)

**Connects to**  [`services/core/domain/community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py), [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/events.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py), [`services/core/domain/garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py), [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py), [`services/core/domain/timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py)

**Imports**  `.community`, `.doctor`, `.events`, `.garden`, `.location`, `.market`, `.posts`, `.recommendations`, `.timeline`, `.views`, `django.urls`

#### [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py)

Defines identity, social and garden records. FeedEvent.record captures post snapshots.

**Reached from**  [`services/core/domain/community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py), [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/events.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py), [`services/core/domain/garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py), [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py), [`services/core/domain/tasks.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tasks.py), [`services/core/domain/test_community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_community.py), [`services/core/domain/test_doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py), [`services/core/domain/test_garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py), [`services/core/domain/test_location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_location.py), [`services/core/domain/test_posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py), [`services/core/domain/test_timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_timeline.py), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py)

**Definitions**  [Profile](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L5) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L11) · [Staff](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L18) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L22) · [Community](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L26) · [Membership](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L31) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L37) · [Follow](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L41) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L45) · [Post](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L49) · [FeedEvent](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L63) · [record](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L69) · [Plant](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L76) · [Journal](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L84) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L91) · [Reminder](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L95) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py#L102)

**Imports**  `django.conf`, `django.db`

#### [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py)

Authenticates users and manages profiles and staff. Other handlers reuse available and error.

**Reached from**  [`frontend/src/Account.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Account.tsx), [`services/core/domain/community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py), [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/events.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py), [`services/core/domain/garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py), [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py), [`services/core/domain/timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py), [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py)

**Connects to**  [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py)

**Definitions**  [error](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py#L16) · [available](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py#L20) · [select](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py#L26) · [state](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py#L31) · [account](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py#L49)

**Imports**  `.models`, `django.contrib.auth`, `django.contrib.auth.models`, `django.contrib.auth.password_validation`, `django.core.exceptions`, `django.core.validators`, `django.db`, `django.db.models`, `django.http`, `django.middleware.csrf`, `django.views.decorators.cache`, `django.views.decorators.http`

#### [`services/core/domain/community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py)

Builds membership overviews, checks roles and mutates invitations and follows. number parses numeric IDs.

**Reached from**  [`frontend/src/Community.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Community.tsx), [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/events.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py), [`services/core/domain/garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py)

**Connects to**  [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py)

**Definitions**  [overview](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py#L11) · [number](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py#L36) · [community](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py#L43)

**Imports**  `.models`, `.views`, `django.db`, `django.db.models`, `django.http`, `django.views.decorators.cache`, `django.views.decorators.http`

#### [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py)

Checks post audiences, serialises posts, stores photos and calls FeedEvent.record. prepare is shared with garden, market and doctor.

**Reached from**  [`frontend/src/Posts.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx), [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/core/domain/timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py), [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py)

**Connects to**  [`services/core/domain/community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py), [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py), [`services/core/domain/timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py)

**Definitions**  [prepare](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py#L18) · [write](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py#L31) · [describe](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py#L73) · [posts](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py#L87)

**Imports**  `.community`, `.models`, `.timeline`, `.views`, `PIL`, `django.core.files.base`, `django.db`, `django.db.models`, `django.http`, `django.utils.timezone`, `django.views.decorators.cache`, `django.views.decorators.http`, `io`, `uuid`

### Core integrations

#### [`services/core/domain/timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py)

Selects eligible feed IDs, calls rank and restores post order. updates translates Redis signals into SSE.

**Reached from**  [`frontend/src/Posts.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx), [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py)

**Connects to**  [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py), [`services/feed/domain/ranking.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py)

**Definitions**  [rank](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py#L13) · [page](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py#L20) · [updates](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py#L45) · [stream](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py#L49)

**Imports**  `.posts`, `.views`, `django.conf`, `django.db.models`, `django.http`, `json`, `os`, `redis.asyncio`, `urllib.request`

#### [`services/core/domain/tasks.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tasks.py)

Runs relay and garden_alerts. Uses a locked outbox batch for Feed and updates due reminders in Core.

**Reached from**  [`services/core/config/celery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/config/celery.py)

**Connects to**  [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py)

**Definitions**  [garden_alerts](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tasks.py#L10) · [relay](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tasks.py#L17)

**Imports**  `.models`, `celery`, `django.conf`, `django.db`, `django.utils.timezone`, `redis`

#### [`services/core/domain/garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py)

Validates PlantForm, CareForm and EntryForm. Returns a dashboard and gates journal photo reads.

**Reached from**  [`frontend/src/Garden.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx), [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py)

**Connects to**  [`services/core/domain/community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py), [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py), [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py)

**Definitions**  [PlantForm](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py#L17) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py#L18) · [CareForm](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py#L23) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py#L26) · [clean_due](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py#L30) · [EntryForm](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py#L37) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py#L40) · [dashboard](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py#L45) · [discard](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py#L57) · [garden](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py#L65)

**Imports**  `.community`, `.models`, `.posts`, `.views`, `PIL`, `datetime`, `django`, `django.db`, `django.http`, `django.utils`, `django.views.decorators.cache`, `django.views.decorators.http`

#### [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py)

Encodes discovery forms. Replaces nearby profile IDs with plant-name trends for other Core views.

**Reached from**  [`frontend/src/Nearby.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Nearby.tsx), [`services/core/domain/events.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/core/domain/recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py), [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py)

**Connects to**  [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py), [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py)

**Definitions**  [trends](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py#L17) · [discover](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py#L24) · [location](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py#L33)

**Imports**  `.models`, `.views`, `django.db.models`, `django.db.models.functions`, `django.http`, `django.views.decorators.cache`, `django.views.decorators.http`, `json`, `os`, `urllib.error`, `urllib.parse`, `urllib.request`

#### [`services/core/domain/recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py)

Checks personal preferences and consent. Calls discover and trends before requesting suggestions.

**Reached from**  [`frontend/src/Recommendations.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Recommendations.tsx), [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py)

**Connects to**  [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py), [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py), [`services/recommendations/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py)

**Definitions**  [recommendations](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py#L16)

**Imports**  `.location`, `.models`, `.views`, `django.http`, `django.views.decorators.cache`, `django.views.decorators.http`, `json`, `os`, `urllib.request`

#### [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py)

Checks ownership, prepares the image, calls status or analyse and optionally writes Journal.

**Reached from**  [`frontend/src/Doctor.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx), [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py)

**Connects to**  [`services/core/domain/community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py), [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py), [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py), [`services/plant_doctor/vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py)

**Definitions**  [invoke](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py#L19) · [doctor](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py#L29)

**Imports**  `.community`, `.models`, `.posts`, `.views`, `PIL`, `base64`, `datetime`, `django.http`, `django.views.decorators.cache`, `django.views.decorators.http`, `json`, `os`, `urllib.error`, `urllib.request`

#### [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py)

Constructs group membership data and the seller context, forwards catalogue calls and adds distances.

**Reached from**  [`frontend/src/Doctor.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx), [`frontend/src/Market.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Market.tsx), [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py)

**Connects to**  [`services/core/domain/community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py), [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py), [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py), [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py), [`services/marketplace/domain/catalogue.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py)

**Definitions**  [market](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py#L21)

**Imports**  `.community`, `.location`, `.models`, `.posts`, `.views`, `PIL`, `base64`, `django.http`, `django.views.decorators.cache`, `django.views.decorators.http`, `json`, `os`, `urllib.error`, `urllib.request`

#### [`services/core/domain/events.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py)

Supplies actor and group information to calendar and adds location distances to the returned events.

**Reached from**  [`frontend/src/Events.tsx`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx), [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py)

**Connects to**  [`services/core/domain/community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py), [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py), [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py), [`services/events/domain/calendar_api.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py)

**Definitions**  [events](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py#L18)

**Imports**  `.community`, `.location`, `.models`, `.views`, `django.http`, `django.views.decorators.cache`, `django.views.decorators.http`, `json`, `os`, `urllib.error`, `urllib.request`

### Feed and Location services

#### [`services/feed/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/urls.py)

Routes internal/rank/ to ranking.rank.

**Reached from**  [`services/django/config/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/urls.py)

**Connects to**  [`services/feed/domain/ranking.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py)

**Imports**  `.ranking`, `django.urls`

#### [`services/feed/domain/ranking.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py)

Orders IDs by time or score and caches the rest of each page in Redis.

**Reached from**  [`services/core/domain/timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py), [`services/feed/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/tests.py), [`services/feed/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/urls.py)

**Connects to**  [`services/feed/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/models.py)

**Definitions**  [score](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py#L14) · [ordered](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py#L19) · [rank](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py#L29)

**Imports**  `.models`, `django.conf`, `django.http`, `django.utils.timezone`, `django.views.decorators.http`, `json`, `os`, `redis`, `secrets`

#### [`services/feed/domain/consumer.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py)

Reads feed:events, applies a transaction, saves the cursor and publishes the refresh hint.

**Reached from**  [`services/django/config/asgi.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/asgi.py)

**Connects to**  [`services/feed/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/models.py)

**Definitions**  [project](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py#L13) · [consume](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py#L20)

**Imports**  `.models`, `asgiref.sync`, `asyncio`, `django.conf`, `django.db`, `logging`, `redis.asyncio`

#### [`services/feed/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/models.py)

Entry.apply handles insertions, newer versions and deletion markers by post ID.

**Reached from**  [`services/feed/domain/consumer.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py), [`services/feed/domain/ranking.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py), [`services/feed/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/tests.py)

**Definitions**  [Entry](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/models.py#L4) · [apply](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/models.py#L11)

**Imports**  `django.db`

#### [`services/location/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/urls.py)

Routes internal/discover/ to discovery.discover.

**Reached from**  [`services/django/config/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/urls.py)

**Connects to**  [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py)

**Imports**  `.discovery`, `django.urls`

#### [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py)

Resolves coordinates, caches city lookups, queries radius matches and synchronises public map records.

**Reached from**  [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py), [`services/events/domain/calendar_api.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py), [`services/location/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/urls.py), [`services/marketplace/domain/catalogue.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py)

**Connects to**  [`services/location/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/models.py)

**Definitions**  [point](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py#L21) · [search](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py#L28) · [nearby](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py#L53) · [discover](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py#L68)

**Imports**  `.models`, `django.conf`, `django.contrib.gis.db.models.functions`, `django.contrib.gis.geos`, `django.contrib.gis.measure`, `django.db`, `django.db.models`, `django.http`, `django.utils.dateparse`, `django.utils.timezone`, `django.views.decorators.http`, `hashlib`, `json`, `os`, `redis`, `secrets`, `urllib.parse`, `urllib.request`

#### [`services/location/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/models.py)

Defines Area for each personal location and Place for active stores and public events.

**Reached from**  [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py)

**Definitions**  [Area](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/models.py#L4) · [Place](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/models.py#L12) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/models.py#L21)

**Imports**  `django.contrib.gis.db`

#### [`services/feed/domain/migrations/0001_initial.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/migrations/0001_initial.py)

Creates Entry with ranking inputs, version and publication time.

**Definitions**  [Migration](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/migrations/0001_initial.py#L4)

**Imports**  `django.db`

#### [`services/location/domain/migrations/0001_initial.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/migrations/0001_initial.py)

Creates geography-backed Area and Place tables and uniqueness constraints.

**Definitions**  [Migration](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/migrations/0001_initial.py#L5)

**Imports**  `django.contrib.gis.db.models`, `django.db`

### Marketplace, Events and internal APIs

#### [`services/marketplace/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/urls.py)

Routes internal/catalogue/ to catalogue.market.

**Reached from**  [`services/django/config/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/urls.py)

**Connects to**  [`services/marketplace/domain/catalogue.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py)

**Imports**  `.catalogue`, `django.urls`

#### [`services/marketplace/domain/catalogue.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py)

Checks visibility, validates StoreForm and ListingForm, serves images and syncs store locations.

**Reached from**  [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/marketplace/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/urls.py)

**Connects to**  [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py), [`services/marketplace/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/models.py)

**Definitions**  [StoreForm](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py#L17) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py#L21) · [ListingForm](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py#L26) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py#L29) · [sync](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py#L34) · [fail](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py#L43) · [visible](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py#L47) · [catalogue](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py#L55) · [market](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py#L85)

**Imports**  `.models`, `base64`, `django`, `django.db`, `django.db.models`, `django.http`, `django.views.decorators.http`, `json`, `os`, `secrets`, `urllib.parse`, `urllib.request`

#### [`services/marketplace/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/models.py)

Defines Store by seller and Listing with product or produce fields.

**Reached from**  [`services/marketplace/domain/catalogue.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py), [`services/marketplace/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py)

**Definitions**  [Store](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/models.py#L4) · [Listing](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/models.py#L15)

**Imports**  `django.db`

#### [`services/events/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/urls.py)

Routes internal/calendar/ to calendar_api.calendar.

**Reached from**  [`services/django/config/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/urls.py)

**Connects to**  [`services/events/domain/calendar_api.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py)

**Imports**  `.calendar_api`, `django.urls`

#### [`services/events/domain/calendar_api.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py)

Validates events, filters guests, manages attendance and updates public location entries.

**Reached from**  [`services/core/domain/events.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py), [`services/events/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/urls.py)

**Connects to**  [`services/events/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/models.py), [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py)

**Definitions**  [EventForm](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py#L17) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py#L24) · [clean](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py#L28) · [sync](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py#L38) · [visible](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py#L49) · [describe](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py#L54) · [fail](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py#L66) · [calendar](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py#L72)

**Imports**  `.models`, `django`, `django.db`, `django.db.models`, `django.http`, `django.utils.timezone`, `django.views.decorators.http`, `json`, `os`, `secrets`, `urllib.parse`, `urllib.request`

#### [`services/events/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/models.py)

Defines Event and its Registration rows with a unique event-person pair.

**Reached from**  [`services/events/domain/calendar_api.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py), [`services/events/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py)

**Definitions**  [Event](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/models.py#L4) · [Registration](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/models.py#L21) · [Meta](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/models.py#L26)

**Imports**  `django.db`

#### [`services/recommendations/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py)

Defines Preferences, health and suggest endpoints. Fetches and validates optional forecast data.

**Reached from**  [`services/core/domain/recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py), [`services/recommendations/test_engine.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/test_engine.py)

**Connects to**  [`services/recommendations/engine.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/engine.py)

**Definitions**  [health](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py#L16) · [Preferences](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py#L20) · [weather](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py#L29) · [recommend](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py#L42)

**Imports**  `engine`, `fastapi`, `json`, `math`, `pydantic`, `typing`, `urllib.parse`, `urllib.request`

#### [`services/recommendations/engine.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/engine.py)

Defines the catalogue, computes temperature bands and ranks compatible plants.

**Reached from**  [`services/recommendations/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py), [`services/recommendations/test_engine.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/test_engine.py)

**Definitions**  [Plant](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/engine.py#L7) · [conditions](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/engine.py#L36) · [suggest](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/engine.py#L57)

**Imports**  `dataclasses`, `datetime`

#### [`services/plant_doctor/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/main.py)

Creates the FastAPI application, includes the vision router and exposes health.

**Connects to**  [`services/plant_doctor/vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py)

**Definitions**  [health](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/main.py#L9)

**Imports**  `fastapi`, `vision`

#### [`services/plant_doctor/vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py)

Validates Photo, checks internal authentication and invokes the provider with an Assessment schema.

**Reached from**  [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/plant_doctor/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/main.py), [`services/plant_doctor/test_vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py)

**Definitions**  [Photo](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py#L26) · [Assessment](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py#L32) · [configured](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py#L41) · [check](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py#L45) · [status](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py#L51) · [analyse](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py#L56) · [diagnose](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py#L83)

**Imports**  `fastapi`, `json`, `logging`, `openai`, `os`, `pydantic`, `secrets`, `typing`

### Migrations and database bootstrap

#### [`infra/postgres/init.sql`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/init.sql)

Initialises local PostGIS, service roles, schemas and search paths on a new volume.

**Definitions**  [CREATE EXTENSION IF NOT EXISTS postgis;](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/init.sql#L1) · [CREATE SCHEMA core AUTHORIZATION gt_core;](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/init.sql#L4) · [CREATE SCHEMA feed AUTHORIZATION gt_feed;](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/init.sql#L7) · [CREATE SCHEMA location AUTHORIZATION gt_location;](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/init.sql#L10) · [CREATE SCHEMA marketplace AUTHORIZATION gt_marketplace;](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/init.sql#L13) · [CREATE SCHEMA events AUTHORIZATION gt_events;](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/init.sql#L16)

#### [`infra/postgres/production.sql`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/production.sql)

Bootstraps the production database using deployment-specific credentials.

**Definitions**  [CREATE EXTENSION IF NOT EXISTS postgis;](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/production.sql#L1) · [CREATE SCHEMA core AUTHORIZATION gt_core;](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/production.sql#L5) · [CREATE SCHEMA feed AUTHORIZATION gt_feed;](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/production.sql#L9) · [CREATE SCHEMA location AUTHORIZATION gt_location;](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/production.sql#L13) · [CREATE SCHEMA marketplace AUTHORIZATION gt_marketplace;](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/production.sql#L17) · [CREATE SCHEMA events AUTHORIZATION gt_events;](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/production.sql#L21)

#### [`services/core/domain/migrations/0001_initial.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0001_initial.py)

Creates the original profile and staff records for account management.

**Definitions**  [Migration](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0001_initial.py#L8)

**Imports**  `django.conf`, `django.db`, `django.db.models.deletion`

#### [`services/core/domain/migrations/0002_community_follow_membership.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0002_community_follow_membership.py)

Adds groups, follows and membership constraints.

**Definitions**  [Migration](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0002_community_follow_membership.py#L7)

**Imports**  `django.db`, `django.db.models.deletion`

#### [`services/core/domain/migrations/0003_post.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0003_post.py)

Adds Post and its audience and reaction relations.

**Definitions**  [Migration](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0003_post.py#L7)

**Imports**  `django.db`, `django.db.models.deletion`

#### [`services/core/domain/migrations/0004_feedevent.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0004_feedevent.py)

Creates the outbox and backfills existing published posts.

**Definitions**  [backfill](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0004_feedevent.py#L6) · [Migration](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0004_feedevent.py#L13)

**Imports**  `django.db`

#### [`services/core/domain/migrations/0005_plant_journal_reminder.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0005_plant_journal_reminder.py)

Creates private plants, journal entries and reminders.

**Definitions**  [Migration](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0005_plant_journal_reminder.py#L7)

**Imports**  `django.db`, `django.db.models.deletion`

#### [`services/core/domain/migrations/0006_journal_assessment.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0006_journal_assessment.py)

Adds optional assessment JSON to a journal entry.

**Definitions**  [Migration](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0006_journal_assessment.py#L6)

**Imports**  `django.db`

#### [`services/marketplace/domain/migrations/0001_initial.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/migrations/0001_initial.py)

Creates stores and listings in the marketplace schema.

**Definitions**  [Migration](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/migrations/0001_initial.py#L6)

**Imports**  `django.db`

#### [`services/events/domain/migrations/0001_initial.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/migrations/0001_initial.py)

Creates events and their registration relationship.

**Definitions**  [Migration](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/migrations/0001_initial.py#L7)

**Imports**  `django.db`, `django.db.models.deletion`

### Infrastructure and monitoring

#### [`infra/nginx/default.conf`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/nginx/default.conf)

Routes development traffic to the frontend or Core and allows selected internal health checks.

#### [`infra/nginx/production.conf.template`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/nginx/production.conf.template)

Provides production HTTPS routing, security headers and the Core gateway.

#### [`infra/create_production_env.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/create_production_env.py)

Validates the hostname and generates private deployment configuration without overwriting existing secrets.

**Definitions**  [create](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/create_production_env.py#L9)

**Imports**  `argparse`, `os`, `pathlib`, `re`, `secrets`

#### [`infra/seed_demo.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/seed_demo.py)

Creates fictional accounts, photos, posts and plans. Uses Core endpoints for the other services and marks completion.

**Reached from**  [`demo.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/demo.py)

**Definitions**  [account](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/seed_demo.py#L20) · [session](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/seed_demo.py#L26) · [send](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/seed_demo.py#L35) · [photo](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/seed_demo.py#L41) · [garden](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/seed_demo.py#L46) · [seed](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/seed_demo.py#L65)

**Imports**  `datetime`, `django.conf`, `django.contrib.auth.models`, `django.core.files.base`, `django.test`, `django.utils.timezone`, `domain.models`, `domain.posts`, `urllib.request`

#### [`infra/ci-services.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-services.sh)

Runs gateway, Django, migration, PostGIS and offline AI checks against the CI stack.

**Reached from**  [`.github/workflows/garden-tile.yml`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.github/workflows/garden-tile.yml)

**Connects to**  [`services/plant_doctor/test_vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py), [`services/recommendations/test_engine.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/test_engine.py), [`tests/location_check.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location_check.py), [`tests/smoke.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/smoke.py)

#### [`infra/ci-browser.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-browser.sh)

Runs browser journeys and starts temporary services for offline Plant Doctor tests.

**Reached from**  [`.github/workflows/garden-tile.yml`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.github/workflows/garden-tile.yml)

**Connects to**  [`tests/community-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/community-e2e.cjs), [`tests/dashboard-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/dashboard-e2e.cjs), [`tests/doctor-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs), [`tests/doctor_fixture.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor_fixture.py), [`tests/e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/e2e.cjs), [`tests/events-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs), [`tests/garden-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs), [`tests/location-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs), [`tests/marketplace-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs)

#### [`infra/deploy.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/deploy.sh)

Locks deployment, builds and activates a release, checks HTTPS and attempts rollback on failure.

**Reached from**  [`.github/workflows/garden-tile.yml`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.github/workflows/garden-tile.yml)

**Definitions**  [stack()](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/deploy.sh#L27) · [healthy()](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/deploy.sh#L34) · [activate()](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/deploy.sh#L42)

#### [`monitoring/Start-Dashboard.cmd`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/Start-Dashboard.cmd)

Windows launcher for the local developer dashboard.

**Connects to**  [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py)

#### [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py)

Collects service, traffic, AI and database statistics and serves a loopback HTTP interface.

**Reached from**  [`monitoring/Start-Dashboard.cmd`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/Start-Dashboard.cmd)

**Connects to**  [`monitoring/index.html`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/index.html), [`monitoring/overview.sql`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/overview.sql)

**Definitions**  [compose](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py#L27) · [memory](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py#L33) · [resources](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py#L40) · [traffic](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py#L50) · [ai](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py#L58) · [database](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py#L73) · [inventory](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py#L81) · [collect](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py#L98) · [sampler](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py#L138) · [Handler](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py#L149) · [log_message](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py#L150) · [do_GET](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py#L153)

**Imports**  `collections`, `concurrent.futures`, `http.server`, `json`, `os`, `pathlib`, `re`, `secrets`, `shutil`, `subprocess`, `sys`, `threading`, `time`, `webbrowser`

#### [`monitoring/index.html`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/index.html)

Displays monitor snapshots and handles authentication, locking and manual refresh.

**Reached from**  [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py)

#### [`monitoring/overview.sql`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/overview.sql)

Reads aggregate application statistics across schemas for the monitor.

**Reached from**  [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py)

### Backend test coverage

#### [`services/core/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tests.py)

Exercises account login, profile selection and delegated staff access.

**Definitions**  [Accounts](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tests.py#L4) · [post](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tests.py#L7) · [credentials](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tests.py#L10) · [test_portals](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tests.py#L13) · [test_permissions](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tests.py#L27) · [test_csrf_and_logout](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tests.py#L42)

**Imports**  `django.test`

#### [`services/core/domain/test_community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_community.py)

Checks group roles, invitations and following behaviour.

**Reached from**  [`services/core/domain/test_posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py)

**Connects to**  [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py)

**Definitions**  [CommunityTests](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_community.py#L6) · [setUp](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_community.py#L7) · [run_action](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_community.py#L22) · [invite](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_community.py#L27) · [test_invitation](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_community.py#L30) · [test_admin_scope_and_delete](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_community.py#L49) · [test_follow_is_separate](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_community.py#L59)

**Imports**  `.models`, `django.contrib.auth.models`, `django.test`

#### [`services/core/domain/test_posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py)

Checks post creation, visibility, editing, uploads and reactions.

**Connects to**  [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py), [`services/core/domain/test_community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_community.py)

**Definitions**  [Posts](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py#L12) · [send](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py#L16) · [read](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py#L22) · [test_draft_and_publish](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py#L25) · [test_forward](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py#L43) · [test_private_photo](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py#L51)

**Imports**  `.models`, `.test_community`, `PIL`, `django.core.files.uploadedfile`, `django.test`, `io`, `tempfile`

#### [`services/core/domain/test_timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_timeline.py)

Exercises ranked page integration and visibility checks.

**Connects to**  [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py)

**Definitions**  [Timeline](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_timeline.py#L7) · [test_scope_checked_even_for_stale_ranking](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_timeline.py#L14) · [test_outbox](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_timeline.py#L30) · [test_failure_is_closed](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_timeline.py#L42)

**Imports**  `.`, `.models`, `django.test`, `unittest.mock`

#### [`services/core/domain/test_garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py)

Checks private plants, journals, photos and reminders.

**Connects to**  [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py)

**Definitions**  [GardenTests](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py#L14) · [setUp](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py#L17) · [send](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py#L21) · [test_private](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py#L26) · [test_journal](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py#L38) · [test_repeat](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py#L57)

**Imports**  `.`, `.models`, `PIL`, `datetime`, `django.core.files.uploadedfile`, `django.test`, `django.utils.timezone`, `io`, `tempfile`

#### [`services/core/domain/test_location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_location.py)

Checks location proxy behaviour and private trend aggregation.

**Connects to**  [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py)

**Definitions**  [LocationTests](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_location.py#L9) · [setUp](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_location.py#L10) · [test_threshold_and_privacy](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_location.py#L21) · [test_profile_binding](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_location.py#L34) · [test_timeout](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_location.py#L42)

**Imports**  `.models`, `django.contrib.auth.models`, `django.test`, `unittest.mock`

#### [`services/core/domain/test_recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_recommendations.py)

Checks preferences and the boundary between Core and the recommendation service.

**Definitions**  [SuggestionAccess](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_recommendations.py#L8) · [test_minimal_payload](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_recommendations.py#L13) · [test_no_location_and_failure](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_recommendations.py#L25) · [test_profile](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_recommendations.py#L30)

**Imports**  `.`, `django.test`, `json`, `unittest.mock`

#### [`services/core/domain/test_doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py)

Checks consent, assessment handling and journal persistence.

**Connects to**  [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py)

**Definitions**  [DoctorTests](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py#L14) · [review](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py#L19) · [test_privacy](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py#L28) · [test_opt_in](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py#L36) · [test_timeout](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py#L52)

**Imports**  `.`, `.models`, `PIL`, `base64`, `django.core.files.uploadedfile`, `django.test`, `io`, `tempfile`, `unittest.mock`

#### [`services/feed/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/tests.py)

Checks ranking and handling of versioned stream entries.

**Connects to**  [`services/feed/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/models.py), [`services/feed/domain/ranking.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py)

**Definitions**  [Ranking](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/tests.py#L8) · [test_versioning_and_tombstones](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/tests.py#L9) · [test_likes_age_and_eligibility](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/tests.py#L18)

**Imports**  `.models`, `.ranking`, `datetime`, `django.test`, `django.utils.timezone`

#### [`services/marketplace/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py)

Checks store and listing behaviour and seller permissions.

**Connects to**  [`services/marketplace/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/models.py)

**Definitions**  [MarketTests](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py#L10) · [send](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py#L11) · [setUp](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py#L19) · [test_catalogue_flags_photos_and_checks_exact_group](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py#L25) · [test_produce_membership](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py#L35) · [test_business](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py#L49) · [test_unavailable_location](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py#L68) · [test_validation](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py#L72)

**Imports**  `.models`, `django.test`, `json`, `unittest.mock`

#### [`services/events/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py)

Checks event visibility, publishing and participation rules.

**Connects to**  [`services/events/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/models.py)

**Definitions**  [EventTests](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py#L10) · [setUp](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py#L11) · [send](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py#L16) · [test_private](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py#L25) · [test_roster_for_host_only](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py#L38) · [test_registration](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py#L52) · [test_public](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py#L64) · [test_invalid](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py#L74) · [test_failed_map_sync](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py#L80)

**Imports**  `.models`, `datetime`, `django.test`, `django.utils.timezone`, `json`, `unittest.mock`

#### [`services/plant_doctor/test_vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py)

Uses HTTPX mock responses to test the vision integration offline.

**Reached from**  [`infra/ci-services.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-services.sh)

**Connects to**  [`services/plant_doctor/vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py)

**Definitions**  [VisionTests](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py#L12) · [test_sdk](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py#L15) · [handler](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py#L16) · [test_unconfigured](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py#L36)

**Imports**  `fastapi`, `httpx`, `json`, `openai`, `unittest`, `unittest.mock`, `vision`

#### [`services/recommendations/test_engine.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/test_engine.py)

Checks catalogue filtering, weather and the ranking rules.

**Reached from**  [`infra/ci-services.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-services.sh)

**Connects to**  [`services/recommendations/engine.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/engine.py), [`services/recommendations/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py)

**Definitions**  [Recommendations](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/test_engine.py#L8) · [test_season](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/test_engine.py#L9) · [test_neighbours](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/test_engine.py#L14) · [test_constraints](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/test_engine.py#L20) · [test_outage](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/test_engine.py#L27) · [test_no_forecast_without_consent](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/test_engine.py#L34)

**Imports**  `engine`, `main`, `unittest`, `unittest.mock`

### Browser test journeys

#### [`tests/e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/e2e.cjs)

Registers an account, creates a plant and private post, then checks mobile persistence.

**Reached from**  [`infra/ci-browser.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-browser.sh)

**Definitions**  [run](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/e2e.cjs#L10) · [open](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/e2e.cjs#L12) · [button](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/e2e.cjs#L27) · [fill](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/e2e.cjs#L28) · [credentials](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/e2e.cjs#L29) · [fits](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/e2e.cjs#L33) · [navigate](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/e2e.cjs#L42) · [visible](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/e2e.cjs#L43)

**Imports**  `node:assert/strict`, `node:crypto`, `playwright`

#### [`tests/community-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/community-e2e.cjs)

Checks an outsider, invitation, accepted member, changed role and removal.

**Reached from**  [`infra/ci-browser.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-browser.sh)

**Definitions**  [button](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/community-e2e.cjs#L10) · [see](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/community-e2e.cjs#L11) · [route](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/community-e2e.cjs#L12) · [register](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/community-e2e.cjs#L15) · [denied](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/community-e2e.cjs#L29) · [run](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/community-e2e.cjs#L39) · [main](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/community-e2e.cjs#L119)

**Imports**  `node:assert/strict`, `node:crypto`, `playwright`

#### [`tests/garden-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs)

Exercises plant edits, private photos, journal ordering, reminders and deletion.

**Reached from**  [`infra/ci-browser.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-browser.sh)

**Definitions**  [photo](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L8) · [button](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L9) · [see](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L10) · [route](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L11) · [register](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L14) · [click](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L30) · [tile](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L31) · [fill](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L32) · [plants](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L38) · [entry](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L43) · [confirm](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L50) · [run](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L54) · [main](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs#L164)

**Imports**  `node:assert/strict`, `node:crypto`, `node:path`, `playwright`

#### [`tests/location-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs)

Uses multiple gardeners to test sharing, radius, trend thresholds and preferences.

**Reached from**  [`infra/ci-browser.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-browser.sh)

**Definitions**  [button](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L8) · [see](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L9) · [route](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L10) · [register](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L13) · [click](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L32) · [tile](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L33) · [fill](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L34) · [plants](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L40) · [action](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L47) · [nearby](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L55) · [save](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L62) · [clear](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L71) · [suggest](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L76) · [grower](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L83) · [cleanup](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L98) · [run](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L109) · [main](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs#L184)

**Imports**  `node:assert/strict`, `node:crypto`, `playwright`

#### [`tests/marketplace-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs)

Checks a seller and buyer, nearby storefronts, stock changes and private group ads.

**Reached from**  [`infra/ci-browser.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-browser.sh)

**Definitions**  [button](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L13) · [see](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L14) · [route](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L15) · [register](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L18) · [click](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L35) · [tile](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L36) · [fill](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L37) · [market](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L41) · [area](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L50) · [listing](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L59) · [removeListing](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L70) · [run](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L78) · [inaccessible](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L145) · [main](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs#L176)

**Imports**  `node:assert/strict`, `node:crypto`, `node:path`, `playwright`

#### [`tests/events-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs)

Checks invitations, poster bytes, registration privacy and cancellation.

**Reached from**  [`infra/ci-browser.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-browser.sh)

**Definitions**  [button](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L11) · [see](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L12) · [route](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L13) · [register](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L16) · [click](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L34) · [tile](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L35) · [fill](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L36) · [calendar](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L41) · [publish](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L49) · [poster](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L67) · [cancel](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L87) · [hidden](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L93) · [run](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L99) · [main](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs#L178)

**Imports**  `node:assert/strict`, `node:crypto`, `node:fs/promises`, `playwright`

#### [`tests/doctor-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs)

Exercises the doctor UI against temporary Core and the simulated provider fixture.

**Reached from**  [`infra/ci-browser.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-browser.sh)

**Definitions**  [photo](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L11) · [button](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L12) · [see](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L13) · [route](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L14) · [register](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L17) · [click](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L33) · [tile](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L34) · [fill](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L35) · [plants](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L41) · [localGateway](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L48) · [run](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L66) · [upload](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L83) · [analyse](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L87) · [main](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs#L193)

**Imports**  `node:assert/strict`, `node:crypto`, `node:http`, `node:path`, `playwright`

#### [`tests/dashboard-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/dashboard-e2e.cjs)

Checks desktop and mobile monitoring behaviour and access to the local dashboard.

**Reached from**  [`infra/ci-browser.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-browser.sh)

**Definitions**  [check](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/dashboard-e2e.cjs#L9)

**Imports**  `node:assert/strict`, `node:child_process`, `node:events`, `playwright`

#### [`tests/demo-e2e.cjs`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/demo-e2e.cjs)

Reads populated pages as gardener, nursery and organiser. Run separately after demo.py.

**Definitions**  [check](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/demo-e2e.cjs#L6) · [read](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/demo-e2e.cjs#L11) · [see](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/demo-e2e.cjs#L16) · [visit](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/demo-e2e.cjs#L17) · [run](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/demo-e2e.cjs#L57)

**Imports**  `node:assert/strict`, `playwright`

### Integration checks and test settings

#### [`tests/doctor_fixture.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor_fixture.py)

Intercepts SDK traffic with HTTPX and simulates success, limits and timeout responses.

**Reached from**  [`infra/ci-browser.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-browser.sh)

**Definitions**  [respond](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor_fixture.py#L10)

**Imports**  `base64`, `httpx`, `json`, `openai`, `uvicorn`, `vision`

#### [`tests/location_check.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location_check.py)

Runs spatial service assertions in a rollback-only database transaction.

**Reached from**  [`infra/ci-services.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-services.sh)

**Definitions**  [call](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location_check.py#L13) · [save](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location_check.py#L15)

**Imports**  `datetime`, `django.db`, `django.test`, `django.utils.timezone`, `domain.discovery`, `domain.models`, `os`

#### [`tests/performance.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py)

Times repeated local requests across synthetic sessions and compares market and event reads.

**Reached from**  [`tests/recovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py)

**Definitions**  [Client](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py#L25) · [__init__](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py#L26) · [call](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py#L35) · [recommend](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py#L41) · [exercise](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py#L45) · [summary](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py#L64) · [stats](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py#L71) · [main](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py#L84)

**Imports**  `collections`, `concurrent.futures`, `json`, `math`, `re`, `secrets`, `subprocess`, `sys`, `time`, `urllib.error`, `urllib.parse`, `urllib.request`

#### [`tests/recovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py)

Uses disposable services for outage and process restart checks.

**Reached from**  [`.github/workflows/garden-tile.yml`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.github/workflows/garden-tile.yml)

**Connects to**  [`tests/performance.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py)

**Definitions**  [docker](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py#L14) · [start](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py#L18) · [wait](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py#L24) · [main](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py#L37) · [ready](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py#L53) · [restarts](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py#L76)

**Imports**  `json`, `performance`, `secrets`, `subprocess`, `time`, `urllib.error`, `urllib.request`

#### [`tests/production_check.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/production_check.py)

Checks an isolated HTTPS deployment, headers, login and service boundaries.

**Definitions**  [check](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/production_check.py#L11) · [call](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/production_check.py#L22)

**Imports**  `http.client`, `http.cookies`, `json`, `secrets`, `ssl`, `sys`, `urllib.parse`

#### [`tests/smoke.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/smoke.py)

Checks the frontend, five Django health endpoints and two blocked AI health paths.

**Reached from**  [`infra/ci-services.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-services.sh)

**Imports**  `json`, `sys`, `urllib.error`, `urllib.request`

#### [`tests/test_dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/test_dashboard.py)

Tests monitoring calculations and offline behaviour without a live app stack.

**Definitions**  [MonitoringTests](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/test_dashboard.py#L9) · [test_traffic](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/test_dashboard.py#L11) · [test_tokens](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/test_dashboard.py#L17) · [test_memory](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/test_dashboard.py#L21) · [test_offline](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/test_dashboard.py#L26)

**Imports**  `monitoring`, `os`, `unittest`, `unittest.mock`

#### [`tests/deploy.sh`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/deploy.sh)

Simulates deployment behaviour and image rollback in a controlled test environment.

**Reached from**  [`.github/workflows/garden-tile.yml`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.github/workflows/garden-tile.yml)

**Definitions**  [docker()](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/deploy.sh#L13) · [curl()](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/deploy.sh#L16) · [release()](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/deploy.sh#L20)

#### [`services/core/config/test_settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/config/test_settings.py)

Selects the Core test database and settings for the domain suite.

**Connects to**  [`services/django/config/settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py)

**Imports**  `config.settings`

#### [`services/events/config/test_settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/config/test_settings.py)

Selects the Events test database for calendar tests.

**Connects to**  [`services/django/config/settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py)

**Imports**  `config.settings`

#### [`services/feed/config/test_settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/config/test_settings.py)

Selects the Feed test database for projection and ranking tests.

**Connects to**  [`services/django/config/settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py)

**Imports**  `config.settings`

#### [`services/marketplace/config/test_settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/config/test_settings.py)

Selects the Marketplace test database for visibility and listing tests.

**Connects to**  [`services/django/config/settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py)

**Imports**  `config.settings`

### Package markers

#### [`services/core/domain/__init__.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/__init__.py)

Registers the service package or marks its migration directory for discovery.

#### [`services/core/domain/migrations/__init__.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/__init__.py)

Registers the service package or marks its migration directory for discovery.

#### [`services/events/domain/__init__.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/__init__.py)

Registers the service package or marks its migration directory for discovery.

#### [`services/events/domain/migrations/__init__.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/migrations/__init__.py)

Registers the service package or marks its migration directory for discovery.

#### [`services/feed/domain/__init__.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/__init__.py)

Registers the service package or marks its migration directory for discovery.

#### [`services/feed/domain/migrations/__init__.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/migrations/__init__.py)

Registers the service package or marks its migration directory for discovery.

#### [`services/location/domain/__init__.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/__init__.py)

Registers the service package or marks its migration directory for discovery.

#### [`services/location/domain/migrations/__init__.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/migrations/__init__.py)

Registers the service package or marks its migration directory for discovery.

#### [`services/marketplace/domain/__init__.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/__init__.py)

Registers the service package or marks its migration directory for discovery.

#### [`services/marketplace/domain/migrations/__init__.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/migrations/__init__.py)

Registers the service package or marks its migration directory for discovery.

## Python packages

The two requirements files specify ranges. The AI Dockerfile adds the SDK only to the Plant Doctor image. The following map also includes imported modules supplied through dependency installation. A package’s presence alone does not prove that a feature uses it.

| Import | Role | Direct imports or activation |
| --- | --- | --- |
| django | Django • routing, forms, models, GIS and sessions | [`infra/seed_demo.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/seed_demo.py), [`services/core/domain/community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py), [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/events.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py), [`services/core/domain/garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py), [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/core/domain/migrations/0001_initial.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0001_initial.py), [`services/core/domain/migrations/0002_community_follow_membership.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0002_community_follow_membership.py), [`services/core/domain/migrations/0003_post.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0003_post.py), [`services/core/domain/migrations/0004_feedevent.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0004_feedevent.py), [`services/core/domain/migrations/0005_plant_journal_reminder.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0005_plant_journal_reminder.py), [`services/core/domain/migrations/0006_journal_assessment.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0006_journal_assessment.py), [`services/core/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py), [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py), [`services/core/domain/tasks.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tasks.py), [`services/core/domain/test_community.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_community.py), [`services/core/domain/test_doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py), [`services/core/domain/test_garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py), [`services/core/domain/test_location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_location.py), [`services/core/domain/test_posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py), [`services/core/domain/test_recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_recommendations.py), [`services/core/domain/test_timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_timeline.py), [`services/core/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tests.py), [`services/core/domain/timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py), [`services/core/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py), [`services/core/domain/views.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py), [`services/django/config/asgi.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/asgi.py), [`services/django/config/settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py), [`services/django/config/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/urls.py), [`services/django/manage.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/manage.py), [`services/events/domain/calendar_api.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py), [`services/events/domain/migrations/0001_initial.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/migrations/0001_initial.py), [`services/events/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/models.py), [`services/events/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py), [`services/events/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/urls.py), [`services/feed/domain/consumer.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py), [`services/feed/domain/migrations/0001_initial.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/migrations/0001_initial.py), [`services/feed/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/models.py), [`services/feed/domain/ranking.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py), [`services/feed/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/tests.py), [`services/feed/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/urls.py), [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py), [`services/location/domain/migrations/0001_initial.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/migrations/0001_initial.py), [`services/location/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/models.py), [`services/location/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/urls.py), [`services/marketplace/domain/catalogue.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py), [`services/marketplace/domain/migrations/0001_initial.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/migrations/0001_initial.py), [`services/marketplace/domain/models.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/models.py), [`services/marketplace/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py), [`services/marketplace/domain/urls.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/urls.py), [`tests/location_check.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location_check.py) |
| rest_framework | Django REST framework • registered Django app | [`services/django/config/settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py) |
| psycopg | PostgreSQL driver selected by the database backend | [`services/django/config/settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py) |
| celery | Scheduling and task execution | [`services/core/config/celery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/config/celery.py), [`services/core/domain/tasks.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tasks.py) |
| channels_redis | Configured channel layer | [`services/django/config/settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py) |
| PIL | Pillow image handling | [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/test_doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py), [`services/core/domain/test_garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py), [`services/core/domain/test_posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py) |
| redis | Synchronous and asynchronous Redis clients | [`services/core/domain/tasks.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tasks.py), [`services/core/domain/timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py), [`services/feed/domain/consumer.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py), [`services/feed/domain/ranking.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py), [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py) |
| asgiref | Run synchronous Django work from async code | [`services/feed/domain/consumer.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py) |
| uvicorn | ASGI server and offline vision fixture | [`tests/doctor_fixture.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor_fixture.py) |
| fastapi | Application and router definitions | [`services/plant_doctor/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/main.py), [`services/plant_doctor/test_vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py), [`services/plant_doctor/vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py), [`services/recommendations/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py) |
| pydantic | Input constraints and typed assessment output | [`services/plant_doctor/vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py), [`services/recommendations/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py) |
| openai | Responses SDK in Plant Doctor | [`services/plant_doctor/test_vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py), [`services/plant_doctor/vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py), [`tests/doctor_fixture.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor_fixture.py) |
| httpx | SDK HTTP transport and offline mocks | [`services/plant_doctor/test_vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py), [`tests/doctor_fixture.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor_fixture.py) |

## Standard libraries

Python imports are grouped by their top-level namespace. Follow the linked modules for the submodule names used.

| Python | Purpose | Imported by |
| --- | --- | --- |
| argparse | Parse command-line options | [`infra/create_production_env.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/create_production_env.py) |
| asyncio | Run the Feed background task, async reads and retry delays | [`services/django/config/asgi.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/asgi.py), [`services/feed/domain/consumer.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py) |
| base64 | Encode JPEG bytes inside JSON and decode listing images | [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/core/domain/test_doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py), [`services/marketplace/domain/catalogue.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py), [`tests/doctor_fixture.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor_fixture.py) |
| collections | Maintain rolling data and collections | [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py), [`tests/performance.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py) |
| concurrent | Run benchmark sessions concurrently | [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py), [`tests/performance.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py) |
| dataclasses | Define structured records such as catalogue entries | [`services/recommendations/engine.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/engine.py) |
| datetime | Compute dates, schedules and event durations | [`infra/seed_demo.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/seed_demo.py), [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py), [`services/core/domain/test_garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py), [`services/events/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py), [`services/feed/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/tests.py), [`services/recommendations/engine.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/engine.py), [`tests/location_check.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location_check.py) |
| hashlib | Derive stable search cache keys | [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py) |
| http | Serve HTTP or handle session cookies | [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py), [`tests/production_check.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/production_check.py) |
| io | Buffer image or response bytes | [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py), [`services/core/domain/test_doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py), [`services/core/domain/test_garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py), [`services/core/domain/test_posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py) |
| json | Encode and parse request bodies, responses and metrics | [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py), [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/events.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py), [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/core/domain/recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py), [`services/core/domain/test_recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_recommendations.py), [`services/core/domain/timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py), [`services/events/domain/calendar_api.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py), [`services/events/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py), [`services/feed/domain/ranking.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py), [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py), [`services/marketplace/domain/catalogue.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py), [`services/marketplace/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py), [`services/plant_doctor/test_vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py), [`services/plant_doctor/vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py), [`services/recommendations/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py), [`tests/doctor_fixture.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor_fixture.py), [`tests/performance.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py), [`tests/production_check.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/production_check.py), [`tests/recovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py), [`tests/smoke.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/smoke.py) |
| logging | Report errors and runtime activity | [`services/feed/domain/consumer.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py), [`services/plant_doctor/vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py) |
| math | Check numeric data and calculations | [`services/recommendations/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py), [`tests/performance.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py) |
| os | Read environment variables and handle paths | [`demo.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/demo.py), [`infra/create_production_env.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/create_production_env.py), [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py), [`services/core/config/celery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/config/celery.py), [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/events.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py), [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/core/domain/recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py), [`services/core/domain/timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py), [`services/django/config/asgi.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/asgi.py), [`services/django/config/settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py), [`services/django/manage.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/manage.py), [`services/events/domain/calendar_api.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py), [`services/feed/domain/ranking.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py), [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py), [`services/marketplace/domain/catalogue.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py), [`services/plant_doctor/vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py), [`tests/location_check.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location_check.py), [`tests/test_dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/test_dashboard.py) |
| pathlib | Locate project assets and temporary files | [`demo.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/demo.py), [`infra/create_production_env.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/create_production_env.py), [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py) |
| re | Match patterns in logs, names and input | [`infra/create_production_env.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/create_production_env.py), [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py), [`tests/performance.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py) |
| secrets | Generate private values and compare authenticated inputs | [`infra/create_production_env.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/create_production_env.py), [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py), [`services/events/domain/calendar_api.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py), [`services/feed/domain/ranking.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py), [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py), [`services/marketplace/domain/catalogue.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py), [`services/plant_doctor/vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py), [`tests/performance.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py), [`tests/production_check.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/production_check.py), [`tests/recovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py) |
| shutil | Copy files and manage temporary resources | [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py) |
| ssl | Check TLS connections | [`tests/production_check.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/production_check.py) |
| subprocess | Run Docker commands and supporting tools | [`demo.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/demo.py), [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py), [`tests/performance.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py), [`tests/recovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py) |
| sys | Access process arguments and streams | [`demo.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/demo.py), [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py), [`services/django/manage.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/manage.py), [`tests/performance.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py), [`tests/production_check.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/production_check.py), [`tests/smoke.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/smoke.py) |
| tempfile | Isolate temporary test material | [`services/core/domain/test_doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py), [`services/core/domain/test_garden.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py), [`services/core/domain/test_posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py) |
| threading | Coordinate monitor sampling and refresh | [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py) |
| time | Measure elapsed time and wait between attempts | [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py), [`tests/performance.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py), [`tests/recovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py) |
| typing | Declare type constraints | [`services/plant_doctor/vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py), [`services/recommendations/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py) |
| unittest | Run automated checks and mocks | [`services/core/domain/test_doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py), [`services/core/domain/test_location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_location.py), [`services/core/domain/test_recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_recommendations.py), [`services/core/domain/test_timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_timeline.py), [`services/events/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py), [`services/marketplace/domain/tests.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py), [`services/plant_doctor/test_vision.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py), [`services/recommendations/test_engine.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/test_engine.py), [`tests/test_dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/test_dashboard.py) |
| urllib | Build URLs, encode forms and send HTTP requests | [`infra/seed_demo.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/seed_demo.py), [`services/core/domain/doctor.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py), [`services/core/domain/events.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py), [`services/core/domain/location.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py), [`services/core/domain/market.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py), [`services/core/domain/recommendations.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py), [`services/core/domain/timeline.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py), [`services/django/config/settings.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py), [`services/events/domain/calendar_api.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py), [`services/location/domain/discovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py), [`services/marketplace/domain/catalogue.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py), [`services/recommendations/main.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py), [`tests/performance.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py), [`tests/production_check.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/production_check.py), [`tests/recovery.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py), [`tests/smoke.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/smoke.py) |
| uuid | Generate independent fixture and image identifiers | [`services/core/domain/posts.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py) |
| webbrowser | Open the developer dashboard | [`monitoring/dashboard.py`](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py) |

Node tests use node:assert/strict for checks, node:crypto for unique fixture IDs, node:path and node:fs/promises for files, node:http for test proxying, node:events for event completion and node:child_process to start test processes. Playwright is installed separately by CI.

## Frontend lockfile

Every package entry below comes from frontend/package-lock.json. The “Required by” column follows declared dependency and optional dependency names. Platform-specific binaries describe possible targets. A single machine only installs compatible variants.

| Package | Version | Purpose | Required by |
| --- | --- | --- | --- |
| `@esbuild/aix-ppc64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/android-arm` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/android-arm64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/android-x64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/darwin-arm64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/darwin-x64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/freebsd-arm64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/freebsd-x64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/linux-arm` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/linux-arm64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/linux-ia32` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/linux-loong64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/linux-mips64el` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/linux-ppc64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/linux-riscv64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/linux-s390x` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/linux-x64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/netbsd-arm64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/netbsd-x64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/openbsd-arm64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/openbsd-x64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/openharmony-arm64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/sunos-x64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/win32-arm64` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/win32-ia32` | 0.25.12 | esbuild platform binary | esbuild |
| `@esbuild/win32-x64` | 0.25.12 | esbuild platform binary | esbuild |
| `@fontsource-variable/dm-sans` | 5.3.1 | UI font | frontend |
| `@fontsource/lora` | 5.3.1 | Display font | frontend |
| `@jridgewell/gen-mapping` | 0.3.13 | Source map generation, decoding and path resolution | @jridgewell/remapping |
| `@jridgewell/remapping` | 2.3.5 | Source map generation, decoding and path resolution | @tailwindcss/node |
| `@jridgewell/resolve-uri` | 3.1.3 | Source map generation, decoding and path resolution | @jridgewell/trace-mapping |
| `@jridgewell/sourcemap-codec` | 1.6.0 | Source map generation, decoding and path resolution | @jridgewell/gen-mapping, @jridgewell/trace-mapping, magic-string |
| `@jridgewell/trace-mapping` | 0.3.31 | Source map generation, decoding and path resolution | @jridgewell/gen-mapping, @jridgewell/remapping |
| `@rollup/rollup-android-arm-eabi` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-android-arm64` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-android-x64` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-darwin-arm64` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-darwin-x64` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-freebsd-arm64` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-freebsd-x64` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-arm-gnueabihf` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-arm-musleabihf` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-arm64-gnu` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-arm64-musl` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-loong64-gnu` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-loong64-musl` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-ppc64-gnu` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-ppc64-musl` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-riscv64-gnu` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-riscv64-musl` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-s390x-gnu` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-x64-gnu` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-linux-x64-musl` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-openbsd-x64` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-openharmony-arm64` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-win32-arm64-msvc` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-win32-ia32-msvc` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-win32-x64-gnu` | 4.71.1 | Rollup platform binary | rollup |
| `@rollup/rollup-win32-x64-msvc` | 4.71.1 | Rollup platform binary | rollup |
| `@tailwindcss/node` | 4.3.5 | Tailwind Node integration | @tailwindcss/vite |
| `@tailwindcss/oxide` | 4.3.5 | Find Tailwind class candidates | @tailwindcss/vite |
| `@tailwindcss/oxide-android-arm64` | 4.3.5 | Tailwind scanner binary | @tailwindcss/oxide |
| `@tailwindcss/oxide-darwin-arm64` | 4.3.5 | Tailwind scanner binary | @tailwindcss/oxide |
| `@tailwindcss/oxide-darwin-x64` | 4.3.5 | Tailwind scanner binary | @tailwindcss/oxide |
| `@tailwindcss/oxide-freebsd-x64` | 4.3.5 | Tailwind scanner binary | @tailwindcss/oxide |
| `@tailwindcss/oxide-linux-arm-gnueabihf` | 4.3.5 | Tailwind scanner binary | @tailwindcss/oxide |
| `@tailwindcss/oxide-linux-arm64-gnu` | 4.3.5 | Tailwind scanner binary | @tailwindcss/oxide |
| `@tailwindcss/oxide-linux-arm64-musl` | 4.3.5 | Tailwind scanner binary | @tailwindcss/oxide |
| `@tailwindcss/oxide-linux-x64-gnu` | 4.3.5 | Tailwind scanner binary | @tailwindcss/oxide |
| `@tailwindcss/oxide-linux-x64-musl` | 4.3.5 | Tailwind scanner binary | @tailwindcss/oxide |
| `@tailwindcss/oxide-wasm32-wasi` | 4.3.5 | Tailwind scanner binary | @tailwindcss/oxide |
| `@emnapi/core` | 1.11.3 | Node-API bridge for WebAssembly | @tailwindcss/oxide-wasm32-wasi |
| `@emnapi/runtime` | 1.11.3 | Emulate Node-API at runtime | @tailwindcss/oxide-wasm32-wasi |
| `@emnapi/wasi-threads` | 1.2.3 | WASI thread support | @emnapi/core, @tailwindcss/oxide-wasm32-wasi |
| `@napi-rs/wasm-runtime` | 1.2.2 | Load the WASM variant of a native module | @tailwindcss/oxide-wasm32-wasi |
| `@tybys/wasm-util` | 0.10.3 | WebAssembly runtime helpers | @napi-rs/wasm-runtime, @tailwindcss/oxide-wasm32-wasi |
| `tslib` | 2.8.1 | Shared TypeScript runtime helpers | @emnapi/core, @emnapi/runtime, @emnapi/wasi-threads, @tailwindcss/oxide-wasm32-wasi, @tybys/wasm-util |
| `@tailwindcss/oxide-win32-arm64-msvc` | 4.3.5 | Tailwind scanner binary | @tailwindcss/oxide |
| `@tailwindcss/oxide-win32-x64-msvc` | 4.3.5 | Tailwind scanner binary | @tailwindcss/oxide |
| `@tailwindcss/vite` | 4.3.5 | Tailwind Vite plugin | frontend |
| `@types/estree` | 1.0.11 | JavaScript syntax tree types | rollup |
| `@types/react` | 19.3.4 | React declarations | frontend |
| `@types/react-dom` | 19.3.0 | DOM renderer declarations | frontend |
| `csstype` | 3.2.4 | CSS property types | @types/react |
| `detect-libc` | 2.1.2 | Identify platform C library | lightningcss |
| `enhanced-resolve` | 5.27.3 | Resolve module paths | @tailwindcss/node |
| `esbuild` | 0.25.12 | Compile and transform JS and TS | vite |
| `fdir` | 6.5.0 | Directory traversal | tinyglobby, vite |
| `fsevents` | 2.3.3 | macOS file watching | rollup, vite |
| `graceful-fs` | 4.2.12 | Filesystem wrapper | enhanced-resolve |
| `jiti` | 2.7.0 | Load TypeScript and JS modules | @tailwindcss/node |
| `lightningcss` | 1.33.0 | CSS processing | @tailwindcss/node |
| `lightningcss-android-arm64` | 1.33.0 | CSS platform binary | lightningcss |
| `lightningcss-darwin-arm64` | 1.33.0 | CSS platform binary | lightningcss |
| `lightningcss-darwin-x64` | 1.33.0 | CSS platform binary | lightningcss |
| `lightningcss-freebsd-x64` | 1.33.0 | CSS platform binary | lightningcss |
| `lightningcss-linux-arm-gnueabihf` | 1.33.0 | CSS platform binary | lightningcss |
| `lightningcss-linux-arm64-gnu` | 1.33.0 | CSS platform binary | lightningcss |
| `lightningcss-linux-arm64-musl` | 1.33.0 | CSS platform binary | lightningcss |
| `lightningcss-linux-x64-gnu` | 1.33.0 | CSS platform binary | lightningcss |
| `lightningcss-linux-x64-musl` | 1.33.0 | CSS platform binary | lightningcss |
| `lightningcss-win32-arm64-msvc` | 1.33.0 | CSS platform binary | lightningcss |
| `lightningcss-win32-x64-msvc` | 1.33.0 | CSS platform binary | lightningcss |
| `lucide-react` | 1.94.0 | React SVG icons | frontend |
| `magic-string` | 1.5.1 | Edit code while preserving source positions | @tailwindcss/node |
| `nanoid` | 3.3.20 | Compact unique IDs | postcss |
| `picocolors` | 1.1.1 | Terminal colours | postcss |
| `picomatch` | 4.0.7 | Glob pattern matching | tinyglobby, vite |
| `postcss` | 8.5.35 | CSS parsing and transforms | vite |
| `react` | 19.3.1 | Components and hooks | frontend |
| `react-dom` | 19.3.1 | DOM renderer | frontend |
| `rollup` | 4.71.1 | Production module bundling | vite |
| `scheduler` | 0.28.0 | Schedule React work | react-dom |
| `source-map-js` | 1.3.0 | Source map handling | @tailwindcss/node, postcss |
| `tailwindcss` | 4.3.5 | Utility CSS engine | @tailwindcss/node, @tailwindcss/vite, frontend |
| `tapable` | 2.3.6 | Plugin hooks | enhanced-resolve |
| `tinyglobby` | 0.2.17 | Find files with glob patterns | vite |
| `typescript` | 5.9.3 | Static type checking | frontend |
| `vite` | 6.4.6 | Development server and production build | frontend |
