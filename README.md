# Garden Tile

Garden Tile is a planned web app for gardeners who want to learn from neighbours, care for their plants and share what they grow.

**Project status — Local development.** Accounts, communities, organisation follows, posts and feeds are available. Garden tools are planned.

## Feeds

- **For you** shows your published posts, posts shared in your groups and public posts by organisations you follow, newest first.
- **Public** shows public posts by publication time. **Trending** ranks public posts by `(1 + likes) / (6 + age in hours)^1.2`.
- Each feed loads 12 posts at a time. Scroll down or click **Load more**. Refresh after ten minutes if a page expires, or after changing groups or follows. **Latest** reads directly from Core if ranking is unavailable.

Core writes a feed event in the post transaction. Every three seconds Celery relays pending events to Redis Streams. Feed stores only post IDs, event versions, timestamps and like counts in its schema. It retains deletion markers and ignores duplicate or older events. The initial migration includes existing published posts.

Core sends eligible IDs to Feed over the internal Compose network. Feed snapshots the order in Redis for pagination. Core filters the returned IDs again before returning content. The gateway exposes only Feed's health check. Core streams refresh hints over server-sent events at `/api/core/updates/`. They contain no post details. Readers farther down the page can refresh without an automatic jump to the top.

This local design assumes a single Feed reader, a trusted Compose network and a small candidate set. The stream is untrimmed. Before scaling, add authenticated internal calls, bounded retention with a replay strategy and batched candidate retrieval.

Run `docker compose run --rm --no-deps --build feed python manage.py test domain --settings=config.test_settings` for the isolated ranking tests. Substitute `core` for `feed` to run the Core suite.

## Posts

Under **Garden posts**, create a photo or blog, select groups or everyone, then publish or save a draft. Organisation profiles publish publicly. Drafts, likes and bookmarks belong to the active profile. Open **My posts** to edit or delete. **Latest** shows accessible posts by publication date.

Share a link without changing visibility, or forward public posts into joined groups. Use the group selector to read forwarded posts. Refresh after membership changes. Attach one JPEG, PNG or WebP (5 MB and 16 megapixels maximum). Core re-encodes photos as JPEG and serves them through permission-checked routes from the media volume.

## Communities

With a personal profile, open **Create group**. Expand the group to invite someone by their registered personal email. Invitations appear inside the app. Use **Refresh** to see new invitations or role changes.

Accepting joins the group as a contributor. Admins can invite, remove, promote or demote members and delete the group. The founder remains an admin. Other members can leave. Organisation follows are independent of groups. Organisation managers see a follower count.

GET `/api/core/community/` returns the active profile's community view. POST to the same path using the session CSRF token, active profile ID in `profile`, and an `action`. Group actions use `group` for the group ID and member or follow actions use `target` for the profile ID.

## Accounts

Open [Personal](http://localhost:8080/login), [Business](http://localhost:8080/business/login) or [Organisation](http://localhost:8080/organisation/login). Register once, then use **Add a profile** to use the same credentials across portals. A portal requires a matching profile. Each person can own one personal profile and multiple business or organisation profiles.

Owners can rename their active profile and grant or remove access for registered staff on non-personal profiles. Staff can switch into the assigned profile. Access does not include owner controls. For development, use test addresses only. Email verification, recovery and downstream service tokens are pending.

Core uses Django sessions. Fetch GET `/api/core/auth/session/` and send its csrf value as X-CSRFToken on form POSTs. Use the refreshed value after sign-in or sign-out.

Run `docker compose exec core python manage.py test domain --settings=config.test_settings` for isolated account tests and `python tests/smoke.py` for gateway checks.

## Run locally

Start Docker Desktop in Linux container mode. From the repository root run

```sh
docker compose config --quiet
docker compose up --build --wait
docker compose ps
```

Open [Garden Tile](http://localhost:8080) and select a service. Each Django health check confirms that the database connection uses the expected schema. The two FastAPI checks run inside Compose. Use `docker compose logs --tail 60` for troubleshooting and `docker compose down` to stop while retaining data.

Only Nginx publishes a host port. Copy `.env.example` to `.env` to change GARDEN_PORT before startup. Database credentials and signing keys are for local development only. PostgreSQL applies the schema setup only when the database volume is first created.

## Source layout

- `frontend/` contains React, TypeScript, Vite and Tailwind. Rebuild after source changes.
- `services/django/` provides shared Django settings and startup files. Each Django image adds its own service directory under /app. Put service-specific routes and models in that service's domain package.
- `services/core/` also supplies the Celery worker and scheduler. Background jobs are still pending.
- `services/recommendations/` and `services/plant_doctor/` contain internal FastAPI entry points. The gateway exposes neither service.
- `infra/` contains gateway routing and PostgreSQL initialization.

## What gardeners can do

Imagine finding out that neighbours grow basil, checking a nearby nursery for seedlings and keeping a photo journal of your first harvest. You could share a growing guide publicly while offering spare basil only to your neighbourhood group.

- **My Garden** keeps plant journals, growth photos and care reminders together.
- **Plant recommendations and Plant Doctor** suggest what to grow locally and help identify possible causes of plant problems from photos.
- **Groups and feeds** let members share photos, blogs and articles with selected groups or everyone.
- **Marketplace** shows community produce ads and nearby shop and nursery listings. The current scope covers advertising and discovery. Checkout and delivery are outside the scope.
- **Events** let members invite their groups to garden showcases. Organisations can use public Community Accounts to announce fairs, workshops and competitions.

![How gardeners connect with groups, local sellers and public Community Accounts](docs/Garden-Tile-Connections.png)

## Explore the design

| Resource | What it covers |
| --- | --- |
| [Requirements](docs/Garden-Tile-Requirements.md) · [Word version](docs/Garden-Tile-Requirements.docx) | 23 requirements, 12 services, roles, permissions, traceability and UML use cases |
| [Screen designs](docs/Garden-Tile-Wireframes.docx) · [Download screen images](docs/Garden-Tile-Screens.zip) | 38 desktop and smartphone screen pairs, including mobile menus and a sample event poster |
| [Architecture decision](docs/Garden-Tile-Architecture.docx) | Final service boundaries, account permissions and three alternatives |
| [Mermaid diagrams](docs/Garden-Tile-Architecture-Diagrams.md) | Service boundaries, deployment, community post delivery and location choices |

## Final architecture

React and TypeScript provide one responsive interface. Nginx routes requests to five Django services. Core handles identity, profiles, groups, posts, gardens and notifications. Feed, Location, Marketplace and Events run separately. Only Core calls the two FastAPI services, Recommendations and Plant Doctor.

Personal, business and organisation sign-in routes share one identity system. Core checks access whenever someone switches profiles. Each service enforces permissions for the active profile.

Each Django service owns a PostgreSQL schema. Location uses PostGIS for nearby searches. Redis Streams carries saved events for feed updates. Redis Pub/Sub and server-sent events deliver live refresh signals. Core checks visibility before a reader receives a post.

The Docker Compose setup has 13 containers including the seven backend services, frontend, Nginx, PostgreSQL, Redis, Celery worker and Celery Beat.
