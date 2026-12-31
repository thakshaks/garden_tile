# Garden Tile

Garden Tile helps gardeners choose plants for their area, track growth and share produce with neighbours. One account can switch between personal, business and organisation profiles.

[![CI](https://github.com/thakshaks/garden_tile/actions/workflows/garden-tile.yml/badge.svg?branch=main)](https://github.com/thakshaks/garden_tile/actions/workflows/garden-tile.yml)

[Download v1.2.0](https://github.com/thakshaks/garden_tile/releases/tag/v1.2.0) · [Try the demo](#explore-a-populated-demo) · [Run locally](#run-locally) · [Developer documentation](#developer-documentation) · [Codex Evidence Pack](docs/Codex-Evidence-Pack.md)

## One-Month Build Challenge

I built Garden Tile solo to answer two questions. What grows well near me? Who in my neighbourhood could use my extra produce? The demo lets you see how local recommendations, private journals and group-only listings work together.

| For judges | Where to start |
| --- | --- |
| Run the project | [Runnable release v1.2.0](https://github.com/thakshaks/garden_tile/releases/tag/v1.2.0) and [setup below](#explore-a-populated-demo). No cloud account or API key is required. |
| Follow the eight stages | [Codex Evidence Pack](docs/Codex-Evidence-Pack.md) · [Word copy](docs/Codex-Evidence-Pack.docx) · [Submission review](docs/Submission-Review.md) |
| Inspect the work | [Commit history](https://github.com/thakshaks/garden_tile/commits/main/) · [AGENTS.md](AGENTS.md) · [Tests](tests/) · [Release checks](https://github.com/thakshaks/garden_tile/actions/workflows/garden-tile.yml) |

Version 1.2.0 expands the Pune demo and maps the Codex Evidence Pack to all eight challenge stages.

The default stack uses HTTP and development credentials. Follow the [production guide](docs/Production.md) before exposing it to the internet.

## Explore a populated demo

Start Docker with Linux containers, Docker Compose v2 and Python 3.10+ installed. The first build needs internet access and a free port 8081. No API key is required.

Download [garden-tile-1.2.0.tar.gz](https://github.com/thakshaks/garden_tile/releases/download/v1.2.0/garden-tile-1.2.0.tar.gz) and follow the [installation and checksum instructions](https://github.com/thakshaks/garden_tile/releases/download/v1.2.0/INSTALL.md). From the download folder, run the commands below. If you already have a checkout, run just the last command from the repository root.

```sh
tar -xzf garden-tile-1.2.0.tar.gz
cd garden-tile-1.2.0
python demo.py
```

Wait for the sign-in instructions, then open the [gardener demo](http://127.0.0.1:8081/login). The v1.2.0 demo creates an isolated project called `garden-tile-demo` with 14 accounts, six communities, twenty posts, nine journal entries, twenty listings and four upcoming events in a fictional Pune neighbourhood.

Use **Balcony!2026** for these local demo accounts. Keep this sandbox on your machine and use only fictional data. Live Plant Doctor calls are disabled.

| Sign-in | Email | Try this |
| --- | --- | --- |
| [Gardener](http://127.0.0.1:8081/login) | demo@example.com | Open Cherry tomato in My Garden, compare group posts, browse the nearby nurseries and join a workshop. |
| [Nursery](http://127.0.0.1:8081/business/login) | nursery@example.com | View the three Fern Lane products and change availability. |
| [Organiser](http://127.0.0.1:8081/organisation/login) | events@example.com | Open the herb workshop to see the guest list and event poster. |

Sign out between accounts. Use a separate browser profile if you already use Garden Tile on the same hostname because cookies can span ports. The demo uses port 8081 and its own database, cache and photos. It requires enough Docker memory for a separate stack.

Run `python demo.py stop` to stop the demo while keeping changes. Run `python demo.py` again to resume. The first restart of a v1.1.1 demo adds the extra sample accounts and content once. Later restarts preserve your edits. Sign in as isha@example.com to see the Kitchen Herb Circle as its admin. If setup was interrupted or you want fresh dates, first confirm the demo contains nothing to keep. **This deletes all data in the demo project** including edits. Run `docker compose -p garden-tile-demo -f compose.yaml down --volumes`, then `python demo.py`.

With Playwright and Edge installed, run `node tests/demo-e2e.cjs` against a freshly populated demo to verify both layouts and five demo accounts.

## Run locally

Choose this setup to start with your own accounts and data on port 8080. It runs independently of the populated demo. Start Docker Desktop in Linux container mode and run these commands from the repository root.

```sh
docker compose config --quiet
docker compose up --build --wait
docker compose ps
```

Open [personal sign-in](http://localhost:8080/login) and register with a test email. If you changed `GARDEN_PORT`, use that port in the links below. Each Django health check confirms that the database connection uses the expected schema. The two FastAPI checks run inside Compose. Use `docker compose logs --tail 60` for troubleshooting and `docker compose down` to stop while retaining data.

Only Nginx publishes a host port. If you need a different port, copy [.env.example](.env.example) to `.env` only if the file is missing, then edit it to change GARDEN_PORT before startup. Database credentials and signing keys are for local development only. PostgreSQL applies the schema setup only when the database volume is first created.

## Try a neighbourhood garden

1. In **Personal Space**, open **Suggestions**, choose a growing space and add a suggested plant to **My Garden**. You can enter a temperature band without sharing your location.
2. Add a private journal photo and schedule a care reminder. Live Plant Doctor analysis is optional and requires a separate API key.
3. Create a group in **Community**. Invite another test account and accept the invitation in a second browser profile.
4. Publish a photo to that group. Check the second account's feed, then create a produce listing for the same group in **Market**.

For a visual tour, see the [desktop feed](docs/ui-preview/desktop.png) and [mobile feed](docs/ui-preview/phone.png).

## What gardeners can do

Imagine finding out that neighbours grow basil, checking a nearby nursery for seedlings and keeping a photo journal of your first harvest. You could share a growing guide publicly while offering spare basil only to your neighbourhood group.

- **My Garden** keeps plant journals, growth photos and care reminders together.
- **Plant recommendations and Plant Doctor** suggest what to grow locally and help identify possible causes of plant problems from photos.
- **Groups and feeds** let members share photos, blogs and articles with selected groups or everyone.
- **Marketplace** shows community produce ads and nearby shop and nursery listings. The current scope covers advertising and discovery. Checkout and delivery are outside the scope.
- **Events** let members invite their groups to garden showcases. Organisations can use public Community Accounts to announce fairs, workshops and competitions.

![How gardeners connect with groups, local sellers and public Community Accounts](docs/Garden-Tile-Connections.png)

## Developer documentation

The handbook and source listings describe [revision 4bb882e](https://github.com/thakshaks/garden_tile/commit/4bb882e4b9f267958d8e1400ac9134dc6bd6764a). They were prepared after the v1.1.1 archive was published and are available in this working tree.

| Resource | When to use it |
| --- | --- |
| [Developer setup guide](docs/Garden-Tile-Developer-Guide.docx) · [Agent instructions](AGENTS.md) | Set up the project and choose checks for a change. |
| [Developer handbook](docs/Garden-Tile-Developer-Handbook.md) · [Word](docs/Garden-Tile-Developer-Handbook.docx) · [PDF](docs/Garden-Tile-Developer-Handbook.pdf) | Trace requests through React, Django, FastAPI, PostgreSQL and Redis with 11 sequence diagrams. |
| [Source index](docs/Developer-Source-Index.md) | Jump to route handlers, imports, Redis operations and dependency versions. |
| [Source code in Word](docs/Garden-Tile-Source-Code.docx) · [PDF](docs/Garden-Tile-Source-Code.pdf) | Browse 133 files by chapter, including both Compose configurations and all three Dockerfiles. |
| [Test report](docs/Test-Report.md) · [GitHub Actions](docs/CI-CD.md) | Review recorded results, automated checks, release packaging and deployment. |

## Explore the design

| Resource | What it covers |
| --- | --- |
| [Competitor analysis (Word)](docs/Garden-Tile-Competitor-Analysis.docx) | Compares Garden Tile with seven gardening apps across 13 features and prioritises 12 improvements. |
| [Requirements](docs/Garden-Tile-Requirements.md) · [Word version](docs/Garden-Tile-Requirements.docx) | 23 requirements, 12 services, roles, permissions, traceability and UML use cases |
| [Screen designs](docs/Garden-Tile-Wireframes.docx) · [Download screen images](docs/Garden-Tile-Screens.zip) | 38 desktop and smartphone screen pairs, including mobile menus and a sample event poster |
| [Architecture decision](docs/Garden-Tile-Architecture.docx) | Final service boundaries, account permissions and three alternatives |
| [Mermaid diagrams](docs/Garden-Tile-Architecture-Diagrams.md) | Service boundaries, deployment, community post delivery and location choices |

## Final architecture

React and TypeScript provide one responsive interface. Nginx serves the frontend and forwards browser API requests to Django Core. Core handles identity, profiles, groups, posts, gardens and notifications. It calls the separate Feed, Location, Marketplace and Events services. Marketplace and Events also send map updates to Location. Only Core calls the two FastAPI services, Recommendations and Plant Doctor.

Personal, business and organisation sign-in routes share one identity system. Core checks access whenever someone switches profiles. Each service enforces permissions for the active profile.

Each Django service owns a PostgreSQL schema. Location uses PostGIS for nearby searches. Redis Streams carries saved events for feed updates. Redis Pub/Sub and server-sent events deliver live refresh signals. Core checks visibility before a reader receives a post.

The Docker Compose setup has 13 containers including the seven backend services, frontend, Nginx, PostgreSQL, Redis, Celery worker and Celery Beat.

## Source layout

- `frontend/` contains React, TypeScript, Vite and Tailwind. Rebuild after source changes.
- `services/django/` provides shared Django settings and startup files. Each Django image adds its own service directory under /app. Put service-specific routes and models in that service's domain package.
- `services/core/` also supplies the Celery worker and scheduler. Rebuild all three together after Core changes with `docker compose up --build --wait core worker beat`.
- `services/recommendations/` and `services/plant_doctor/` contain internal FastAPI entry points. The gateway exposes neither service.
- `infra/` contains gateway routing and PostgreSQL initialization.

## Verify a build

With Python 3.10+ and the local stack running on the default port, start with the gateway and dashboard checks.

```sh
python tests/smoke.py
python -m unittest discover -s tests -p test_dashboard.py
```

[Service checks](infra/ci-services.sh) cover Django, migrations, PostGIS and both FastAPI services. The [browser suites](infra/ci-browser.sh) create test data. Use a disposable stack for those tests and recovery drills. CI simulates the vision provider so it needs no paid API key.

| Resource | What to look for |
| --- | --- |
| [Test report](docs/Test-Report.md) · [Word version](docs/Test-Report.docx) | Recorded scenarios, outcomes and limitations |
| [Performance and recovery](docs/Performance-and-Recovery.md) | Measurements and restart checks |
| [Workflow](.github/workflows/garden-tile.yml) · [Release guide](docs/CI-CD.md) | Pull request checks, downloadable source archive and manual production deployment |

A successful main push or manual workflow run produces a source archive and checksum. The archive requires Docker Compose to build and run. Production deployment is a separate manual action.

## Developer monitoring

With Docker Desktop and the original Compose project running, double-click
[Start-Dashboard.cmd](monitoring/Start-Dashboard.cmd) on Windows or run
`python monitoring/dashboard.py --open` from this directory with Python 3.10+.
Keep the terminal open. Stop the monitor with Ctrl+C. Without `--open`, the
terminal prints a private link. Treat that link as a password. Restart the
monitor to rotate it. The Lock button clears the current tab's key.

The monitor listens only on 127.0.0.1 port 8091 (override with
`GARDEN_MONITOR_PORT`). Run it as a trusted developer with Docker access.
Do not publish this port or forward it through the application gateway.
It reads Compose status, resource samples, log summaries and
[aggregate SQL](monitoring/overview.sql) in a read-only transaction using
the local PostgreSQL administrator. It does not mount the Docker socket
in the application. Keep this tool on the local development machine.

- Each sample takes several seconds. The last 60 samples live in memory.
  The monitor waits one minute between collections. Alerts appear in the
  dashboard for unavailable services, server errors, AI failures, CPU at
  90% of one logical core or memory or project-drive usage at 85%.
- Profiles and accounts are counted separately. Recent sign-ins count
  accounts whose last login was within 24 hours, including test accounts.
  The database probe duration includes Docker and psql startup time.
- Gateway and Plant Doctor counts use the most recent 5,000 log lines
  per service in 15 minutes. Counts can reset on container replacement.
  Token totals require the updated Plant Doctor image. Set
  `INPUT_USD_PER_M` and `OUTPUT_USD_PER_M` in the monitor's environment
  to your model's per-million-token prices for an approximate USD cost.
  Discounts and charges without reported token totals are excluded.
- Run `python -m unittest discover -s tests -p test_dashboard.py` for
  offline checks. With Playwright, Node, Edge and the stack running, use
  `node tests/dashboard-e2e.cjs` for the desktop and mobile browser checks.

## Accounts

Open [Personal](http://localhost:8080/login), [Business](http://localhost:8080/business/login) or [Organisation](http://localhost:8080/organisation/login). Register once, then use **Add a profile** to use the same credentials across portals. A portal requires a matching profile. Each person can own one personal profile and multiple business or organisation profiles.

Owners can rename their active profile and grant or remove access for registered staff on non-personal profiles. Staff can switch into the assigned profile. Access does not include owner controls. For development, use test addresses only. Email verification, recovery and downstream service tokens are pending.

Core uses Django sessions. Fetch GET `/api/core/auth/session/` and send its csrf value as X-CSRFToken on form POSTs. Use the refreshed value after sign-in or sign-out.

Run `docker compose exec core python manage.py test domain --settings=config.test_settings` for isolated account tests and `python tests/smoke.py` for gateway checks.

## Responsive interface

The desktop header and smartphone bottom bar open Personal Space, Feeds, Community, Market and Events according to the active profile. Open the initials button for account settings, saved posts and drafts. Use the section menu on small screens to reach the desktop sidebar options. Tap a post to read it or press and hold a post tile for quick actions.

Preview the [desktop feed](docs/ui-preview/desktop.png), [phone feed](docs/ui-preview/phone.png), [phone menu](docs/ui-preview/drawer.png) and [garden](docs/ui-preview/garden.png). Previews use sample records. The app loads your actual content. The design uses bundled DM Sans and Lora fonts, Lucide icons and illustrative cover photos from the design phase.

## Communities

With a personal profile, open **Create group**. Expand the group to invite someone by their registered personal email. Invitations appear inside the app. Use **Refresh** to see new invitations or role changes.

Accepting joins the group as a contributor. Admins can invite, remove, promote or demote members and delete the group. The founder remains an admin. Other members can leave. Organisation follows are independent of groups. Organisation managers see a follower count.

GET `/api/core/community/` returns the active profile's community view. POST to the same path using the session CSRF token, active profile ID in `profile`, and an `action`. Group actions use `group` for the group ID and member or follow actions use `target` for the profile ID.

## Posts

Under **Feeds**, create a photo or blog, select groups or everyone, then publish or save a draft. Organisation profiles publish publicly. Drafts, likes and bookmarks belong to the active profile. Open **My posts** to edit or delete. **Latest** shows accessible posts by publication date.

Share a link without changing visibility, or forward public posts into joined groups. Use the group selector to read forwarded posts. Refresh after membership changes. Attach one JPEG, PNG or WebP (5 MB and 16 megapixels maximum). Core re-encodes photos as JPEG and serves them through permission-checked routes from the media volume.

## Feeds

- **For you** shows your published posts, posts shared in your groups and public posts by organisations you follow, newest first.
- **Public** shows public posts by publication time. **Trending** ranks public posts by `(1 + likes) / (6 + age in hours)^1.2`.
- Each feed loads 12 posts at a time. Scroll down or click **Load more**. Refresh after ten minutes if a page expires, or after changing groups or follows. **Latest** reads directly from Core if ranking is unavailable.

Core writes a feed event in the post transaction. Every three seconds Celery relays pending events to Redis Streams. Feed stores only post IDs, event versions, timestamps and like counts in its schema. It retains deletion markers and ignores duplicate or older events. The initial migration includes existing published posts.

Core sends eligible IDs to Feed over the internal Compose network. Feed snapshots the order in Redis for pagination. Core filters the returned IDs again before returning content. The gateway exposes only Feed's health check. Core streams refresh hints over server-sent events at `/api/core/updates/`. They contain no post details. Readers farther down the page can refresh without an automatic jump to the top.

This local design assumes a single Feed reader, a trusted Compose network and a small candidate set. The stream is untrimmed. Before scaling, add authenticated internal calls, bounded retention with a replay strategy and batched candidate retrieval.

Run `docker compose run --rm --no-deps --build feed python manage.py test domain --settings=config.test_settings` for the isolated ranking tests. Substitute `core` for `feed` to run the Core suite.

## My Garden

Sign in with a personal profile and choose **Personal Space → My Garden**. Add a plant, then select its card to edit details, record care or upload a growth photo. The journal shows recent entries first. The gallery shows photos from oldest to newest. Only the owner can access the garden and its images.

Set a local date and time for each care task. Use 0 for a one-time reminder or 1–365 for an interval in days. Celery Beat schedules a check every 30 seconds and the open app refreshes every 30 seconds. Allow about a minute for in-app alerts. Alerts remain visible until completed, cancelled or rescheduled.

**Mark done** logs care in the journal. Repeating tasks advance to the next scheduled time, skipping missed occurrences. Removing a plant deletes its journal, photos and reminders. These alerts are in-app only.

## Nearby

Open **Personal Space → Nearby** on your personal profile. Choose a city, enter coordinates or request a one-time device location. Review the rounded coordinates and select a 2, 5, 10, 25 or 50 km radius. Use **Save area and preferences** to persist the area or **Forget area and stop sharing** to remove it. A location is optional.

Device coordinates are rounded to two decimals in the browser. City searches send the typed query to a configurable Nominatim endpoint. Use public area names only. Search results are cached for a day, with a shared two-second limit between uncached searches. Map links open [OpenStreetMap](https://www.openstreetmap.org/copyright) with the selected coordinates.

Sharing is off by default. Trends include plant names shared by at least three distinct other personal profiles within the radius. Matching ignores case and surrounding spaces. Avoid personal information in plant names. The browser never receives grower IDs, garden locations or journal entries from the trends query.

Core authenticates requests at `/api/core/location/`. Location stores preferences in PostGIS and queries active public Place records by distance. Published shops, nurseries and public events with coordinates appear here. Configure `LOCATION_KEY` and `GEOCODER_URL` in the local environment to replace development defaults. To check proximity filtering on the local stack in PowerShell, run

```powershell
Get-Content -Raw tests/location_check.py | docker compose exec -T location python manage.py shell
```

## Plant recommendations

Open **Personal Space → Suggestions** with a personal profile. Choose a growing space and light level. Use the saved area from Nearby or select a temperature band manually. Select **Add to My Garden** to create a private plant record with the suggested name and growing spot.

Core checks the active profile and aggregates opted-in trends before calling the internal FastAPI service. No profile IDs, photos or journal entries are sent to the recommender. The local model ranks 14 curated plants by weighted distance across temperature, light and local popularity, after filtering incompatible growing spaces. It requires no model key or training data. Its weights and temperature thresholds are heuristics, not validated local planting calendars.

Automatic outdoor mode uses latitude, hemisphere and month for a rough estimate. With explicit forecast consent, the service sends rounded coordinates to [Open-Meteo](https://open-meteo.com/en/docs) and uses seven days of forecast lows and highs instead. This is a short-term check, not long-term climate data. Without location the app offers general ideas. Indoor mode assumes bright indirect light.

Reference material includes University of Minnesota Extension's [herb guide](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-herbs) and [vegetable planting guide](https://extension.umn.edu/som/node/8861). Run recommendation tests with `python -m unittest discover -s services/recommendations` in an environment with the FastAPI dependencies installed.

## Plant Doctor

In a personal profile, choose **Personal Space → My Garden**, choose a plant and open **Plant Doctor**. Select a JPEG, PNG or WebP up to 5 MB and 16 megapixels. Include optional symptom notes, confirm external processing and choose whether to keep the result. The app re-encodes the photo and sends the photo, plant name and notes to OpenAI through the internal FastAPI service. Avoid identifying details. Each analysis can incur API charges.

To enable live analysis, set OPENAI_API_KEY in the repository root's untracked .env using [.env.example](.env.example) as a guide. Keep the key out of Git and the frontend. DOCTOR_MODEL defaults to gpt-5.4-mini. Set a private DOCTOR_KEY for the shared Core and Plant Doctor internal connection. After changing credentials run

```sh
docker compose up -d --build core plant-doctor
```

The app checks configuration without sending an image. A configured key still needs valid billing and model access. The service uses [structured responses](https://developers.openai.com/api/docs/guides/structured-outputs) with store disabled. Review [provider data controls](https://developers.openai.com/api/docs/guides/your-data) for retention details.

Saved assessments appear with the photo in the private journal. Delete the entry to remove it from Garden Tile. Unsaved results stay on screen only. Use the follow-up form to schedule a care check. Supply matches use available nearby listings. Assessments are tentative and do not confirm disease or prescribe treatments.

Run the simulated SDK tests without a key in PowerShell with

```powershell
Get-Content -Raw services/plant_doctor/test_vision.py | docker compose exec -T plant-doctor python -
```

## Marketplace

Use a business profile to register a shop or nursery. Supply a public address, coordinates and contact details. Add products with rupee prices, units, availability, descriptions and an optional photo. Uncheck **Publish store and catalogue** to hide the store from shoppers and Nearby. Authorised business staff can manage the same catalogue.

On a personal profile, open **Marketplace**. Select a store tile to browse its catalogue, search by seller or product, or filter by stock and category. Nearby stores appear first after saving a location. Use **Within my saved radius** for nearby results only. Contact sellers directly. The app does not process payments or orders.

Use **Sell produce** to advertise in selected joined groups. Buyers see the contact details you supply. A buyer and seller must both still belong to a selected group to access the ad or its photo. Refresh after changing groups or location.

Core checks profile access and group membership. Marketplace owns storefronts, listing photos and ads. Location indexes published store coordinates. Configure a private MARKET_KEY and LOCATION_KEY outside local development. Run the isolated tests with `docker compose exec marketplace python manage.py test domain --settings=config.test_settings`.

## Events

Choose **Events** from the main navigation. Personal hosts invite selected groups to fairs and garden showcases. Organisation profiles publish public events including workshops, competitions and meetups. Enter local times and optionally add public venue coordinates for Nearby discovery.

Choose **Leaf** or **Harvest** and open **View poster** on the published card. Public posters can be downloaded as PNGs or forwarded to joined groups. Private invitations have no forwarding or download controls.

Personal profiles can register, withdraw and filter by Going, Invitations or Nearby. Hosts can view participants, edit or cancel. Refresh Events for current registrations and access. The Coming up section shows up to three events ordered by start time above the feed, separately from ranked posts. Group views include invitations and forwarded announcements.

Core checks the active profile and memberships at /api/core/events/. Set EVENTS_KEY outside local development. Run the isolated suite with `docker compose run --rm --no-deps --build events python manage.py test domain --settings=config.test_settings`.
