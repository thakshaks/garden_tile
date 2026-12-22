# Garden Tile developer handbook

[Jump to the source index](Developer-Source-Index.md) · [Word handbook](Garden-Tile-Developer-Handbook.docx)

A code walkthrough for v1.1.1 • Git revision 4bb882e

Start with a single action. When a gardener publishes a group photo, Core can return its ID before the ranked feed knows it exists. Sections 04–06 follow that gap from the browser to the database, through Redis and back to the screen.

```mermaid
sequenceDiagram
    autonumber
    participant A0 as Browser
    participant A1 as Gateway
    participant A2 as Core
    participant A3 as Data owner
    A0->>A1: React submits a form or reads a page
    A1->>A2: Nginx removes /api/core/
    A2->>A3: Core checks access, then reads locally or calls a service
    A3->>A2: The service sends results or a failure
    A2->>A0: Core returns authorised data through the gateway
```

### Find your route through the guide

| Question | Read |
| --- | --- |
| How does the application start? | 01–03   Containers, React, sessions and membership |
| Why did a post disappear? | 04–06   Post visibility, feed delivery and Redis |
| Where does a plant photo go? | 07–10   Garden, location, suggestions and Plant Doctor |
| How do stores and events reach the map? | 11–12   Catalogue, calendar and location updates |
| Where is a particular URL or dependency? | 13–18   Route tables, data storage and libraries |
| How do I find the code and tests? | 19 onward   Operations, source atlas and change checklist |

The companion Developer-Source-Index.md links to the exact source revision, definitions, imports, route declarations and locked frontend packages. Examples use fictional IDs. The examples were traced in source.

## 01   How 13 containers become one app

The browser reaches one gateway. The React files and the Python APIs live behind it. The developer monitor is a separate host process and does not count toward the thirteen containers.

| Compose service | What it runs and why |
| --- | --- |
| gateway · frontend | One Nginx instance selects the destination. A second serves the built React application, CSS, fonts and photos. |
| core | Django owns sign-in, active profiles, groups, posts and private gardens. It assembles the authorised input for other services. |
| feed · location | Django ranks eligible posts and searches PostGIS geography respectively. Only Feed starts the stream reader. |
| marketplace · events | Django owns stores and listings in one service and calendars and attendance in another. Each updates Location directly. |
| recommendations · plant-doctor | FastAPI runs the plant scoring rules and the separate photo assessment adapter. Neither service needs a browser session. |
| postgres · redis | One PostgreSQL database contains five application schemas. Redis carries work, stream records, refresh hints and caches. |
| worker · beat | Two more processes use the Core image. Beat schedules work. The Celery worker performs it. |

### Why five services can import domain.urls

services/Dockerfile copies services/django into /app, then overlays one service directory. The SERVICE build argument decides which domain package and extra config files exist inside the image. A single import therefore resolves to different source files in different containers.

Compose waits for database and Redis readiness. Each Django service runs manage.py migrate --noinput before starting Uvicorn with config.asgi:application. The shared config/urls.py handles health and includes domain.urls at the root.

### A useful first check

~~~text
docker compose ps
python tests/smoke.py
~~~

A healthy Core says its schema is reachable. It does not guarantee a healthy external provider, feed reader or scheduled task.

## 02   Browser startup and sign-in

index.html supplies the root element. main.tsx imports the fonts and stylesheet, then mounts Account. Account reads the pathname to choose personal, business or organisation. Shell takes over when a profile is active.

```mermaid
sequenceDiagram
    autonumber
    participant A0 as Account.tsx
    participant A1 as Gateway
    participant A2 as Core views
    participant A3 as PostgreSQL
    A0->>A1: GET /api/core/auth/session/
    A1->>A2: GET /auth/session/
    A2->>A0: Session JSON with csrf, profiles and active
    A0->>A2: POST login form with X-CSRFToken through Nginx
    A2->>A3: Authenticate user and find a matching profile
    A2->>A0: Session cookie and refreshed JSON state
```

### Reproduce the request in a browser

On a local Garden Tile login page, open the browser console. This example only reads session state and reports the active profile. Keep the returned CSRF value in memory.

~~~text
const base = '/api/core/'
const s = await fetch(base + 'auth/session/').then(r => r.json())
console.log(s.active)
~~~

Account.call uses URLSearchParams for a sign-in POST. The browser supplies the session and CSRF cookies. The form contains kind, email and password. Set the X-CSRFToken header from s.csrf. Read the returned token again after authentication.

### Why a screen change may have no HTTP request

Shell reads the fragment after # and selects a component. A link such as /login#garden/journal/7 sends /login to the gateway. The fragment stays in the browser. Garden then fetches the garden data. Finder collects data from authorised feature endpoints to build search and alerts.

## 03   Identity, roles and group membership

User is the login. Profile is the identity currently acting. Staff grants another account access to a business or organisation profile. Membership relates a personal profile to a gardening group. Follow links a person to a public organisation.

| Operation | Core decision and client result |
| --- | --- |
| Register or log in | views.account validates kind and credentials. Registration creates User and Profile together. select cycles the session key and stores active. state returns the accessible profiles. |
| Create or switch | A person may have one personal profile. available includes owned profiles and assigned non-personal profiles. A switch requires an ID from that set. |
| Rename or delegate | Only the current owner can rename. Grant and revoke require a business or organisation profile and another registered user’s email. |
| Create a group | community creates Community and a Membership with role admin. The creator cannot leave through the ordinary leave action. |
| Invite and accept | An admin supplies an email. A pending membership has role invited. Accept changes it to contributor. Decline removes it. |
| Change permissions | An admin can promote or demote an accepted member, remove another eligible member or delete the group. Self and creator changes are blocked by the member controls. |
| Follow | follow and unfollow use target as an organisation profile ID. An organisation reads its follower count. Business profiles cannot enter this endpoint. |

### Walk through an invitation

~~~text
POST /api/core/community/
Content-Type: application/x-www-form-urlencoded
X-CSRFToken: <value from current session>
action=invite&profile=4&group=9&target=0&email=lee%40example.com
~~~

The invited account signs in separately and submits action=accept with its own profile and group=9. The response is a refreshed overview. A repeated invitation can return 409. An invited profile cannot read the group’s private posts.

### Where to put an access check

Use the active profile from the session and verify current access at the server. A profile field from the form is a stale-view check. It cannot grant membership or ownership.

## 04   Follow a group post from click to commit

Posts.tsx builds FormData. The browser sets the multipart boundary. Nginx forwards the request to core:8000/posts/. Django puts ordinary fields in request.POST and uploaded files in request.FILES.

~~~text
POST /api/core/posts/      X-CSRFToken: <current token>
action=publish    profile=4    kind=photo    audience=groups
groups=9          groups=12    title=First harvest
body=Three tomatoes today.     photo=<JPEG file>
200 OK   {"id": 81}
~~~

A repeated groups field is deliberate. write reads getlist("groups"). A single comma-separated value would not represent two IDs. The response contains the post ID. The feed is loaded separately.

```mermaid
sequenceDiagram
    autonumber
    participant A0 as Posts.tsx
    participant A1 as Core posts
    participant A2 as Post tables
    participant A3 as Outbox
    A0->>A1: Submit photo and selected groups
    A1->>A2: Resolve active memberships and validate the audience
    A1->>A2: Save Post and selected group links
    A1->>A3: FeedEvent.record stores a version for publication
    A1->>A0: Commit and return the post ID
```

### Publication rules

A public post cannot also specify groups. Only personal profiles can choose groups. A blog needs title and body on publication. A photo needs a new or existing upload. Drafts may be incomplete. A published post cannot return to draft. Only the author can edit or delete it.

### What removal means for saved posts

The visible query starts with the author’s own rows plus published public or joined-group posts. A bookmark filters that query. A direct link and photo fetch use the same visibility boundary. A former member cannot use a bookmark to regain access.

Forwarding attaches a public post to a joined group. Switching the post to private clears forwarded links. A like changes ranking input. A save changes the reader’s collection only.

## 05   The feed write path and recovery

The outbox is a table of pending feed updates in Core. It lets a post commit without waiting for Redis. Read the arrows in order. The browser receives only a refresh hint.

```mermaid
sequenceDiagram
    autonumber
    participant A0 as Core + worker
    participant A1 as Redis
    participant A2 as Feed reader
    participant A3 as Core SSE
    A0->>A1: relay pipelines XADD feed:events
    A2->>A1: XREAD from the last checkpoint
    A1->>A2: Return up to 200 stream entries
    A2->>A2: Apply versions and commit Feed rows
    A2->>A1: SET feed:checkpoint to the last stream ID
    A2->>A1: PUBLISH feed:refresh with the text refresh
    A1->>A3: Forward the hint to subscribed Core connections
```

### Three IDs with different jobs

| Example | How the code uses it |
| --- | --- |
| id = 81 | Identifies the post in Core and the Entry primary key in Feed. |
| version = 245 | The Core FeedEvent primary key orders updates for this post. Entry.apply ignores older or equal versions. |
| Stream ID = 1700000000000-0 | Redis supplies the position used by XREAD. It is independent of both database IDs. |

### What happens on failure

relay locks up to 200 pending rows with skip_locked. It deletes those rows only after the Redis pipeline succeeds. A crash after delivery can repeat a version. The reader checkpoints after its database transaction commits, so a retry can safely replay older data.

A deletion leaves an Entry with published set to null. Its version prevents an older replay from resurrecting the post. A reader error triggers a three-second delay before retrying. A lost refresh hint does not delete a post.

The reader is a task in Feed’s ASGI lifespan. There is no Redis consumer group here. All readers use the same checkpoint key. Review that design before adding replicas.

## 06   Redis keys and feed reads

The logical databases below come from settings.py and the Redis clients. Pub/Sub channels have server-wide scope even when a client selects a database.

| Location and name | Writer, reader and lifetime |
| --- | --- |
| DB 0 · Celery broker | Beat sends domain.tasks.relay every 3 seconds with a 3-second task expiry. garden_alerts runs every 30 seconds. The worker consumes broker messages. No custom queue is named. |
| DB 1 · CHANNEL_LAYERS | channels_redis is configured. The feed code directly uses redis.asyncio. No application group_send or WebSocket route is wired here. |
| DB 2 · feed:events | Redis Stream. relay writes id, version, likes and published. consume uses XREAD with a 5-second block. No stream trimming is specified in the relay. |
| DB 2 · feed:checkpoint | String set by Feed after commit. The reader starts at 0-0 if absent. No explicit expiry. |
| DB 2 · pages:{profile}:{tab}:{cursor} | ranking.rank stores remaining ordered IDs for 600 seconds. A missing cursor entry becomes HTTP 410 at Core. |
| Pub/Sub · feed:refresh | Feed publishes refresh. Core subscribes using a DB 2 connection. This transient signal contains no post ID, author or body. |
| DB 3 · area-search | Location uses SET NX with a two-second expiry. The gate is shared across uncached searches. A second miss can return 429. |
| DB 3 · search digest | The key is the SHA-256 hex digest of the geocoder URL plus normalised, case-folded query. Results expire after 86,400 seconds. |

### From a refresh hint to twelve posts

timeline.updates authenticates the connection and returns text/event-stream with a four-second retry hint and idle pings. Posts.tsx marks the view fresh. It delays an eligible reload by 500 ms and avoids interrupting editing, scrolling or pagination.

timeline.page sends eligible IDs to Feed. Home and public use publication time. Trending sorts by (1 + likes) / (age in hours + 6)¹·². Core rechecks eligibility and serialises at most 12 posts. The Latest tab reads Core directly if ranking is unavailable.

## 07   A private garden and its reminders

Garden.tsx reads one dashboard containing plants and their entries and reminders. The journal, gallery and reminder screens reuse the same data. There is no independent gallery upload service.

```mermaid
sequenceDiagram
    autonumber
    participant A0 as Garden.tsx
    participant A1 as Core garden
    participant A2 as Database
    participant A3 as Media
    A0->>A1: POST garden/ with action=entry and plant=7
    A1->>A2: Lock Plant 7 within the active owner’s garden
    A1->>A3: Re-encode a supplied photo as JPEG
    A1->>A2: Save Journal with day, note and file reference
    A1->>A0: Return the updated plant dashboard
    A0->>A1: GET garden/43/photo/ using the journal entry ID
    A1->>A0: Check ownership and stream the JPEG
```

### Date and ownership checks

| Action | Fields beyond profile and action |
| --- | --- |
| add · edit | name, variety, location, planted. Editing also needs plant. The location here is a growing spot such as a windowsill. |
| entry · erase | entry uses plant, day, note and optional photo. Include a photo or a note. erase uses plant and the journal entry id. |
| schedule · reschedule | plant, task, due and interval in days. Supply the reminder id for reschedule. Zero means one occurrence. |
| done · cancel | plant and reminder id. done also compares due with the stored ISO timestamp and needs a valid day. A stale due value returns 409. |
| remove | plant. Core schedules removal of the related photos and deletes the plant. File deletion waits for transaction commit. |

Every 30 seconds garden_alerts marks due, unnotified rows. Shell’s alert finder reads notified reminders. Completing a task creates a journal entry. Repeating reminders advance past missed intervals and clear notified. One-time reminders disappear.

## 08   Location and nearby discovery

Nearby.tsx accepts a city search, device coordinates or manual coordinates. A label alone cannot drive a distance query. The saved Area stores a geography point, radius and trend-sharing choice.

```mermaid
sequenceDiagram
    autonumber
    participant A0 as Nearby.tsx
    participant A1 as Core
    participant A2 as Location
    participant A3 as Geocoder
    A0->>A1: Submit action=search and query=Pune
    A1->>A2: POST form to /internal/discover/
    A2->>A3: On a cache miss, request up to five matches
    A3->>A2: Return display names and coordinates
    A2->>A0: Return rounded matches through Core
    A0->>A1: Save the selected point and radius
    A1->>A2: Read nearby places and consenting gardeners
    A1->>A0: Replace grower IDs with aggregate trends
```

### Who owns which data

Location validates latitude and longitude, rounds both to two decimals and constructs a WGS84 point with longitude first. Radii are 2, 5, 10, 25 or 50 km. share=yes opts the profile into local trends.

nearby uses PostGIS distance filtering, excludes expired places and orders up to 100 by distance and ID. It finds other consenting profiles inside the selected radius. Core removes growers before returning the result and counts distinct owners of trimmed, lowercased plant names. A trend needs at least three owners.

### Example save request

~~~text
POST /api/core/location/     application/x-www-form-urlencoded
action=save&profile=4&lat=18.52&lon=73.85&radius=5&label=Pune
~~~

Omitting share saves an unshared area. The response can contain area, places and trends. With no stored area, a read returns area=null. clear removes the Area. It does not remove a business or event Place.

Search uses the configured GEOCODER_URL, normally Nominatim. A cache hit avoids external traffic. When search is unavailable, the manual coordinate path remains useful.

## 09   Why a plant is recommended

Recommendations.tsx submits preferences to Core. A personal owner can ask for ideas without saving an area. Two choices have different effects. area=yes allows a local lookup. weather=yes can also allow a forecast request.

```mermaid
sequenceDiagram
    autonumber
    participant A0 as React
    participant A1 as Core
    participant A2 as Recommendations
    participant A3 as Open-Meteo
    A0->>A1: POST space, light and climate preferences
    A1->>A1: Optionally combine location with local trends
    A1->>A2: Send JSON to /suggest/
    A2->>A3: Optional forecast for automatic outdoor conditions
    A3->>A2: Seven daily lows and highs
    A2->>A1: Return ranked suggestions and basis
    A1->>A0: Append area label and warnings
```

### Example without a forecast

~~~text
Browser form   profile=4   space=Balcony   light=sun   climate=warm
Core JSON      {"space":"Balcony","light":"sun",
                "climate":"warm","trends":[]}
~~~

Preferences validates the JSON. Indoor space forces indirect light. Outdoor and Balcony accept partial or sun. The other climate choices are cool, mild and auto. For automatic outdoor conditions Core adds latitude from a saved area and sends longitude only when weather is selected.

### Read the score in engine.py

conditions uses indoor rules, a manual selection, a usable forecast or a broad latitude and season estimate. A failed forecast adds a warning. With no location, general suggestions still work.

suggest filters the 14-plant catalogue for growing space, sunlight and temperature. A compatible local match avoids a two-point penalty. The distance is three times the squared heat gap plus the squared light gap plus that penalty. The four lowest scores win.

Each result has name, reasons and care. The response also contains band, basis and warnings. Adding a result creates a private plant through the ordinary garden flow. The ranking code never writes a garden row.

## 10   Plant Doctor and image privacy

A status check asks whether the service is configured. It does not send a photo or establish that a live request will succeed. The local judge demo disables the live provider key.

```mermaid
sequenceDiagram
    autonumber
    participant A0 as Doctor.tsx
    participant A1 as Core
    participant A2 as Plant Doctor
    participant A3 as OpenAI
    A0->>A1: GET doctor/ then submit consent and a photo
    A1->>A1: Verify profile, plant, day, notes and image
    A1->>A2: POST /analyse/ with JSON and X-Doctor-Key
    A2->>A3: Responses API with a structured Assessment
    A3->>A2: Return observations and possible causes
    A2->>A1: Validate the model output
    A1->>A1: Only save=yes creates a journal entry
    A1->>A0: Return assessment and saved flag
```

### Data crossing each boundary

The multipart form contains profile, plant, day, consent=yes, symptoms, photo and optional save=yes. Core requires an owned plant, an ISO date and at most 1,000 characters of symptoms. posts.prepare checks 5 MB and 16 megapixels, applies orientation, converts to RGB, fits within 1,800 pixels per side and writes a JPEG.

The internal JSON carries plant name, symptoms and base64 image bytes. The provider call uses store=False, a 35-second SDK timeout and no SDK retries. The default model is gpt-5.4-mini. The private service key and the provider key serve different purposes.

### Reading the response

Status is possible_issue, no_obvious_issue, uncertain or needs_photo. The report contains observations, possible_causes, care, questions and supplies. The browser can separately query Market and match terms against in-stock nearby listings.

Core rechecks plant existence before saving. A removed plant can produce 409. Provider limits, invalid assessments, missing configuration and timeouts can surface as 429, 502, 503 and 504. Offline tests exercise the transport and privacy flow without validating diagnostic accuracy.

## 11   Marketplace and nursery pages

Businesses and gardeners share one endpoint. Core supplies the seller identity and current group memberships.

```mermaid
sequenceDiagram
    autonumber
    participant A0 as Market.tsx
    participant A1 as Core
    participant A2 as Marketplace
    participant A3 as Location
    A0->>A1: POST market/ with action=store
    A1->>A2: JSON to /internal/catalogue/
    A2->>A3: Form action=store and a seller ID
    A3->>A2: Update or remove the map record
    A2->>A0: Return success through Core
    A0->>A1: GET market/ for a fresh catalogue
    A1->>A2: Read visible stores and listings
    A1->>A3: Look up distances for a personal profile
    A1->>A0: Return groups, stores and items
```

### How a tile becomes a shop

Market.tsx links a tile to #market/store/{seller}. It filters the returned items by seller in the browser. No separate HTTP endpoint is needed for the shop page. A listing photo uses /api/core/market/{id}/photo/ and Marketplace validates visibility before serving bytes.

### Fields to trace

| Command | Meaning of the form |
| --- | --- |
| store | name, kind (shop or nursery), address, contact, lat, lon and active. A seller has one Store keyed by its profile ID. |
| create · edit | name, price, unit, description, available, contact and optional photo. Edit also sends id. Business listings require a store. Personal listings need contact and repeated groups. |
| delete | id identifies the listing. Only its seller may delete it. Product photos live as bytes in Listing rather than in the garden media volume. |

Location matches market-{seller} to km. Failed lookups can set locationError. Failed store synchronisation rolls back the local write. There is no checkout.

## 12   Events, invitations and posters

Events.tsx renders both the Events section and selected feed cards. It loads a separate calendar and can show up to three upcoming events in a feed. Events do not enter the ranked post stream.

```mermaid
sequenceDiagram
    autonumber
    participant A0 as Events.tsx
    participant A1 as Core
    participant A2 as Events
    participant A3 as Location
    A0->>A1: POST events/ with the active profile and dates
    A1->>A2: JSON to /internal/calendar/
    A2->>A2: Check host type, audience and EventForm
    A2->>A3: Sync a public mapped event by its ID
    A2->>A0: Return success through Core
    A0->>A1: GET events/ to refresh the calendar
    A1->>A0: Add distances and return visible events
```

### Creation, registration and changes

| Action | Data and authorisation |
| --- | --- |
| create · edit | title, category, theme, venue, details, start, end and optionally lat and lon. The browser converts dates to ISO. edit also supplies the event id. End must be after start and in the future. |
| Group invitation | A personal host chooses groups and Fair or Showcase. The service clears coordinates. A membership change can block later reads. |
| Public event | Organisations can also select Workshop, Competition or Meetup. Theme is Leaf or Harvest. Public map records use event-{id}. |
| join · withdraw | A personal attendee sends id. Registration is unique per event and person. Other users see counts. The host can see guest names. |
| forward · cancel | Forward a public event using id and group. Only its host can cancel. Cancellation removes the public map record when applicable and deletes the event. |

### Where the PNG comes from

Poster in Events.tsx draws a 900 × 1080 canvas from event details. The browser downloads the rendered image. To change typography or layout, edit the component and check tests/events-e2e.cjs. There is no poster-generation API.

## 13   HTTP reference for the browser

Prefix each path below with /api/core/. Preserve trailing slashes. Every state-changing browser request uses POST and X-CSRFToken. Account and Community use URL-encoded forms. Nearby uses the same encoding. Other feature forms use FormData.

| Method and relative path | Inputs and return value |
| --- | --- |
| GET auth/session/ | No form. Returns csrf, active and profiles, with email and staff when applicable. |
| POST auth/register/ or auth/login/ | kind, email and password. Registration adds name. Returns session state. Kinds are personal, business and organisation. |
| POST auth/create/ or auth/switch/ | Create adds a profile using kind and name. Switch takes id. Both select a profile and return state. |
| POST auth/rename/ or auth/logout/ | Rename takes active id and name. Logout clears the session and returns fresh state. |
| POST auth/grant/ or auth/revoke/ | Active id and staff email. Owner-only access for non-personal profiles. |
| GET or POST community/ | Read groups, invites and organisations or the follower count. Write create, invite, accept, decline, leave, delete, remove, admin, contributor, follow or unfollow. See 03. |
| GET or POST posts/ | Read by tab, group, id or cursor. Write publish, draft, delete, forward, like, unlike, save or unsave with profile and relevant fields. See 04. |
| GET updates/ | Authenticated SSE. A refresh hint tells React to fetch a fresh page. Stop the subscription when the view unmounts. |

### Query examples

~~~text
GET /api/core/posts/?tab=group&group=9
GET /api/core/posts/?tab=link&id=81
GET /api/core/posts/?tab=trending&cursor=<returned-token>
~~~

home, public and trending go through Feed. latest, drafts, saved, following, groups, group, mine and link use Core directly. Group membership is checked again even if a URL was valid earlier.

## 14   Garden, market and operations routes

For the first six rows use /api/core/ as the base. Feature POSTs include profile. Pass an action for garden, location, market and events. Doctor and Recommendations determine the operation from the HTTP method.

| Method and relative path | Request and response contract |
| --- | --- |
| GET or POST garden/ | Read or return the complete plants array after a mutation. Actions are add, edit, remove, entry, erase, schedule, reschedule, cancel and done. See 07. |
| GET or POST location/ | Read saved area, places and trends. Use search with query, save with coordinates, label, radius and share, or clear. Search returns matches. |
| POST recommendations/ | space, light, climate, area and weather. Returns ranked suggestions, basis, band, warnings and area label. |
| GET or POST doctor/ | Read configured and model. Submit multipart fields from 10 for assessment and saved. The internal service never receives a browser cookie. |
| GET or POST market/ | Read groups, stores and items. Write store, create, edit or delete. Mutations return ok. React reads the catalogue again. |
| GET or POST events/ | Read groups and events. Write create, edit, join, withdraw, forward or cancel. Mutations return ok. React reads the calendar again. |
| GET photo routes | Under the same base use posts/{post_id}/photo/, garden/{entry_id}/photo/ or market/{listing_id}/photo/. The response is JPEG bytes. A missing or inaccessible image can return 404. |

### Other entry points

GET /login, /business/login and /organisation/login serve the same frontend index. GET / serves frontend content. GET /api/core/health/ goes through Core. Development also forwards /api/{service}/health/ for feed, marketplace, location and events. Other /api/ routes fall through to 404. Production forwards Core and blocks the other API paths.

The separate loopback monitor on port 8091 uses GET / for the UI and GET /metrics or /refresh with a Bearer token for data. The refresh route signals the sampler. Never put the private dashboard URL in a report.

## 15   Service-to-service API contracts

Container DNS names below resolve on the Compose network. The Python services listen on port 8000. Public React code calls Core instead of constructing any of these URLs. The table lists application routes and excludes framework-generated schema pages.

| Destination and method | Caller, body and trust boundary |
| --- | --- |
| feed • POST /internal/rank/ | timeline.rank sends JSON ids, profile, tab and cursor. X-Feed-Key is checked in production. Returns ids and next, or expired. Core timeout 4 s. |
| marketplace • POST /internal/catalogue/ | market.py sends JSON with X-Market-Key. Includes actor context, optional base64 image and target. Returns a catalogue, ok or JPEG. Timeout 10 s. |
| events • POST /internal/calendar/ | events.py sends JSON with X-Events-Key. Includes actor context and target. Returns events or ok. Timeout 9 s. |
| location • POST /internal/discover/ | Core, Marketplace and Events send URL-encoded fields with X-Location-Key. Actions are read, save, clear, search, store and event. Timeout 5 s. |
| recommendations • POST /suggest/ | Core sends preference JSON. There is no application key check on this internal route. Pydantic validates the payload. Timeout 8 s. |
| plant-doctor • GET /status/ and POST /analyse/ | Core uses X-Doctor-Key on both calls. Status has no body. Analysis uses JSON. Core timeouts are 4 and 45 seconds respectively. |
| All seven • GET /health/ | Django checks current_schema() against SERVICE. FastAPI reports that the application responds. No paid analysis is run. |

### One translation in detail

A personal seller’s POST contains profile=4, groups=9 and action=create. Core derives id=4, kind and name from the session. The JSON includes fields, groups as a list, members as a mapping of group IDs to profile IDs, and target for existing items. Marketplace can therefore check both seller and viewer membership without querying Core tables.

Errors are often JSON with an error field. A gateway, CSRF or framework rejection can return a different body. Inspect status and Content-Type before assuming JSON.

## 16   Data ownership and file storage

PostgreSQL runs a database named garden. infra/postgres/init.sql gives each gt_{service} role a schema and sets its search path to the service schema and public. The production bootstrap has its own credential handling. A matching numeric ID in two schemas is an application reference.

| Owner | Relationships and storage |
| --- | --- |
| Core • accounts | User owns Profile. One personal profile is enforced per owner. Staff links a user and delegated profile. Django sessions hold the active ID. |
| Core • community | Community points to its creator. Membership holds a person, group and role. Follow is a person–organisation pair. Post has an author plus groups, forwarded, likes and saves relations. |
| Core • garden | Plant belongs to a personal profile. Journal and Reminder belong to a plant. Journal.assessment is optional JSON. Photo fields store paths under the /media volume. |
| Core → Feed | FeedEvent holds a pending version. Feed’s Entry stores post_id, version, published and likes only. A deletion retains the version. Core always supplies the content. |
| Location | Area is keyed by profile. Place is unique on kind and source_id. Geography points support radius queries. Store and event records use distinct source prefixes. |
| Marketplace | Store is keyed by seller. Listing records seller, price, unit, availability, image bytes and group IDs. The contact comes from the listing for produce and the store for products. |
| Events | Event stores host, public flag, group lists, theme, venue, time and optional point coordinates. Registration enforces one row per event and person. |

### Where consistency stops

Core writes Post and FeedEvent in one local transaction. Feed catches up later. Store and event changes call Location over HTTP inside local transactions. A remote update and local commit can fail independently. When a map pin looks wrong, compare the source record with its Place.

The media volume and PostgreSQL are separate backup targets. Restoring the database alone cannot recover a journal photo. Redis stores operational state. A checkpoint without matching Feed rows is not a full restore.

## 17   Libraries used by the application

Versions below are constraints from the source. The source index gives exact frontend lockfile resolutions. Python images install ranges. Only a package listing taken from a specific running image can establish every resolved Python version.

| Runtime or package | What the project uses it for |
| --- | --- |
| React and react-dom ^19.1.0 | Components, hooks and browser state. createRoot mounts Account. Hash navigation and native fetch are implemented in the app. |
| lucide-react ^1.94.0 | SVG icon components for navigation, content and actions. |
| @fontsource-variable/dm-sans ^5.3.1 and @fontsource/lora ^5.3.1 | Bundle the UI and display fonts. main.tsx imports the variable face and Lora weight 700. |
| Vite ^6.4.1 and TypeScript ^5.8.0 | The build checks types with tsc --noEmit and bundles assets with Vite. @types/react and @types/react-dom ^19.1.0 supply declarations. |
| tailwindcss and @tailwindcss/vite ^4.1.0 | The Vite plugin compiles utility styles alongside custom layout rules in style.css. |
| Django 5.2.x and psycopg[binary] ≥3.2, <4 | Models, migrations, forms, auth, sessions, CSRF, views and PostgreSQL access. GeoDjango uses PostGIS and the Location image’s native GIS libraries. |
| djangorestframework ≥3.16, <4 | Installed as rest_framework. The reviewed domain routes use Django functions and JsonResponse directly. Look in the views for validation and response fields. |
| Pillow ≥11.3, <13 | The PIL namespace decodes photos, corrects orientation, resizes and re-encodes images before storage or forwarding. |
| Uvicorn ≥0.34, <1 | Serves both ASGI applications and manages Feed startup. The Django image requests the standard extras. asgiref.sync moves synchronous projection work off the async reader loop. |

## 18   Jobs, AI and development dependencies

| Runtime or package | Where it enters the code |
| --- | --- |
| celery[redis] ≥5.5, <6 | Creates the scheduler and task worker. The Redis extra supplies transport support. redis-py provides Redis and redis.asyncio for direct stream, Pub/Sub and cache calls. |
| channels-redis ≥4.2, <5 | Supplies the configured Django channel layer. Its presence does not turn the SSE endpoint into a WebSocket. |
| FastAPI ≥0.115, <1 and Pydantic | FastAPI mounts the internal API handlers. Pydantic validates Preferences, Photo and Assessment. Installed via FastAPI and the SDK dependency tree. |
| openai ≥2.15, <3 and HTTPX | Dockerfile.ai installs OpenAI only for plant_doctor. responses.parse requests a typed assessment. HTTPX MockTransport supplies simulated provider responses in tests. |
| PostgreSQL 16, PostGIS 3.4, Redis 7 | Development Compose images supply storage, geography functions, task transport, streams and caches. Redis starts with append-only persistence. |
| Python 3.12 and Node 22 | Backend Dockerfiles use slim Python images. Frontend Docker builds with Node 22 and ships static files via Nginx. Node also runs the browser tests. |
| Playwright 1.56.1 in CI | The workflow installs it separately from the frontend lockfile. Chromium exercises independent accounts and mobile emulation. Local tests default to Edge. |
| Browser APIs | FormData transports files. URLSearchParams encodes simple fields. EventSource receives refresh hints. IntersectionObserver loads pages. Canvas draws posters. Geolocation supplies optional coordinates. |

### What ships with the interpreter

urllib.request performs internal HTTP calls. json, base64 and io carry structured data and photos. asyncio and threading serve different purposes in Feed and the host monitor. subprocess runs Docker commands. The companion index lists imports by file, including standard-library modules.

## 19   Local setup, demo and monitoring

For a clean checkout, start Docker and run docker compose up --build --wait. Sign in at http://localhost:8080/login. Rebuild after changing copied code. A Core change can affect the API, worker and scheduler together.

~~~text
docker compose up --build --wait core worker beat
docker compose logs --tail 60 core worker beat feed
~~~

### The populated environment

```mermaid
sequenceDiagram
    autonumber
    participant A0 as Developer
    participant A1 as demo.py
    participant A2 as Core shell
    participant A3 as Services
    A0->>A1: python demo.py
    A1->>A2: Start garden-tile-demo on port 8081
    A1->>A2: Pipe infra/seed_demo.py into manage.py shell
    A2->>A2: Create accounts, groups, photos and feed events
    A2->>A3: Call Location, Marketplace and Events via Core views
    A2->>A2: Write the completion marker after success
```

The demo uses separate Compose volumes and an empty provider key. The seed combines direct Core ORM writes with Django test-client calls to local views. Photos are fetched from the frontend container. A Django auth Group acts as the completion marker. It is distinct from a gardening Community.

An existing marker preserves edits. A nonempty unmarked database stops the import. A failed cross-service import can leave a partial demo. Inspect the demo README before resetting anything. python demo.py stop retains its data.

### Monitor without changing the app

Start python monitoring/dashboard.py --open on the host. dashboard.py samples Docker state, resource usage and recent gateway and Plant Doctor logs. overview.sql runs aggregate queries in a read-only transaction. The HTML client reads the sampler rather than connecting to Docker.

The monitor expects the original Compose project. It does not automatically select the judge demo. Its rolling samples and log-derived counts can disappear after restarts. Token cost estimates depend on supplied rates and recorded usage.

## 20   Verification and release

A feature can pass a unit test and still fail at the gateway. Test the narrowest boundary first, then run the affected journey with a second profile. Use disposable data for browser, performance and recovery checks.

| What changed | How to check it |
| --- | --- |
| Django feature | Inside Core, run the domain test command below. Swap core for feed, marketplace or events. Use makemigrations --check --dry-run with the test settings to catch missing migrations. |
| Location | Pipe tests/location_check.py into the Location management shell. Its PostGIS assertions roll back their changes. |
| Frontend | In frontend run npm ci and npm run build. Run the relevant Playwright script at both desktop and phone widths. The demo suite targets port 8081. |
| AI adapter | Run test_engine and test_vision in their respective containers. The offline fixture substitutes the provider transport while exercising request and error handling. |
| Gateway or monitor | Run tests/smoke.py and the dashboard unit tests. Verify that the internal AI paths still return 404 at the gateway. |

~~~text
docker compose exec -T core python manage.py test domain --settings=config.test_settings
docker compose exec -T recommendations python -m unittest test_engine
docker compose exec -T plant-doctor python -m unittest test_vision
~~~

### What GitHub Actions does

The workflow verifies sources, Compose configuration and rollback behaviour. It builds images, starts a disposable stack, runs service and browser checks, tests recovery and cleans up. The separate demo browser suite needs a populated demo and is outside ci-browser.sh.

A successful main push or manual run also packages tracked source and a checksum. An Actions artifact expires after 14 days. A tagged GitHub Release is published separately. Production deployment requires a manual main run with deploy selected and environment configuration.

deploy.sh activates an unpacked revision, checks HTTPS and can restore previous images. Applied migrations remain. Design backwards-compatible schema changes before relying on image rollback.

## 21   Project entry points and packaging

Select any filename in this atlas to open its source at the documented revision. Use the companion index to jump to individual declarations and inspect imports.

| Source file | Responsibility and connection |
| --- | --- |
| [.env.example](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.env.example) | Lists development overrides for Compose. Real environment files stay local. |
| [.gitattributes](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.gitattributes) | Gives Git line-ending and binary-file rules for scripts and documents. |
| [.gitignore](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.gitignore) | Excludes secrets, private media, local databases, build output and caches from ordinary staging. |
| [.github/workflows/garden-tile.yml](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/.github/workflows/garden-tile.yml) | Connects checkout, CI scripts, artifacts and the gated production deployment. |
| [compose.yaml](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/compose.yaml) | Defines the local network, health checks, commands, ports and persistence for 13 services. |
| [compose.production.yaml](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/compose.production.yaml) | Overrides credentials, environment, gateway and TLS settings for the production stack. |
| [demo.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/demo.py) | Starts or stops the isolated demo. Sends the seed script to the Core management shell. |
| [services/.dockerignore](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/.dockerignore) | Filters the backend build context before Docker copies shared and service code. |
| [services/Dockerfile](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/Dockerfile) | Installs Django dependencies, adds GIS support for Location and overlays the selected service. |
| [services/Dockerfile.ai](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/Dockerfile.ai) | Builds each FastAPI service. Adds the OpenAI SDK to the doctor image only. |
| [services/requirements.txt](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/requirements.txt) | Specifies shared Django image dependency ranges and extras. |
| [services/requirements-ai.txt](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/requirements-ai.txt) | Specifies FastAPI and Uvicorn ranges shared by the two internal APIs. |

## 22   Frontend build and application shell

| Source file | Responsibility and connection |
| --- | --- |
| [frontend/.dockerignore](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/.dockerignore) | Keeps local dependencies, private configuration and artifacts outside the build context. |
| [frontend/Dockerfile](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/Dockerfile) | Runs npm ci and the build. Copies dist into the frontend Nginx image. |
| [frontend/index.html](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/index.html) | Provides the root DOM element and loads the application module. |
| [frontend/package.json](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/package.json) | Defines development and production scripts and direct package constraints. |
| [frontend/package-lock.json](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/package-lock.json) | Pins the resolved npm tree used by npm ci, including optional platform binaries. |
| [frontend/tsconfig.json](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/tsconfig.json) | Defines the TypeScript and JSX checks run before Vite bundles the app. |
| [frontend/vite.config.mts](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/vite.config.mts) | Configures Vite with the Tailwind plugin. |
| [frontend/src/main.tsx](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/main.tsx) | Loads fonts and global CSS. Renders Account into the root element. |
| [frontend/src/style.css](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/style.css) | Defines typography, navigation, tiles, forms, dialogs and responsive breakpoints. |
| [frontend/src/Account.tsx](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Account.tsx) | Owns session state, chooses the login portal and passes an active identity to Shell. |
| [frontend/src/Shell.tsx](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Shell.tsx) | Maps URL fragments to components, builds navigation and aggregates search and alert results. |

## 23   Frontend feature components

| Source file | Responsibility and connection |
| --- | --- |
| [frontend/src/Community.tsx](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Community.tsx) | Renders groups, invitations, member controls and organisation follows. Posts updates to community/. |
| [frontend/src/Posts.tsx](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Posts.tsx) | Reads feed tabs, renders cards, handles editing and reactions, opens SSE and embeds Events. |
| [frontend/src/Garden.tsx](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Garden.tsx) | Owns garden state, journal and reminder forms. Passes callbacks to Recommendations and Doctor. |
| [frontend/src/Nearby.tsx](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Nearby.tsx) | Combines browser coordinates or search matches with radius and sharing preferences. |
| [frontend/src/Recommendations.tsx](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Recommendations.tsx) | Submits growing conditions and calls the Garden add callback for selected suggestions. |
| [frontend/src/Doctor.tsx](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Doctor.tsx) | Checks provider configuration, submits a photo and consent, displays Report and matches Supplies against the market. |
| [frontend/src/Market.tsx](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Market.tsx) | Reads stores and items. Applies filters, opens store and item detail routes and submits listing and store edits. |
| [frontend/src/Events.tsx](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/frontend/src/Events.tsx) | Draws cards and posters. Handles calendar publishing, forwarding, registrations, guest lists and cancellations. |

## 24   Django runtime and Core

| Source file | Responsibility and connection |
| --- | --- |
| [services/django/manage.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/manage.py) | Runs Django administration, migrations, tests and the demo shell for the chosen image. |
| [services/django/config/settings.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/settings.py) | Chooses Django apps, sessions, credentials, database role, media root and Redis connections. |
| [services/django/config/urls.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/urls.py) | Mounts health/ and the selected service’s domain.urls at the root. |
| [services/django/config/asgi.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/django/config/asgi.py) | Delegates HTTP to Django. Starts and cancels the asynchronous stream reader in Feed. |
| [services/core/config/celery.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/config/celery.py) | Loads settings, discovers tasks and defines the two Beat schedules. |
| [services/core/domain/urls.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/urls.py) | Binds browser-facing paths to Core views including photos and the updates stream. |
| [services/core/domain/models.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/models.py) | Defines identity, social and garden records. FeedEvent.record captures post snapshots. |
| [services/core/domain/views.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/views.py) | Authenticates users and manages profiles and staff. Other handlers reuse available and error. |
| [services/core/domain/community.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/community.py) | Builds membership overviews, checks roles and mutates invitations and follows. number parses numeric IDs. |
| [services/core/domain/posts.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/posts.py) | Checks post audiences, serialises posts, stores photos and calls FeedEvent.record. prepare is shared with garden, market and doctor. |

## 25   Core integrations

| Source file | Responsibility and connection |
| --- | --- |
| [services/core/domain/timeline.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/timeline.py) | Selects eligible feed IDs, calls rank and restores post order. updates translates Redis signals into SSE. |
| [services/core/domain/tasks.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tasks.py) | Runs relay and garden_alerts. Uses a locked outbox batch for Feed and updates due reminders in Core. |
| [services/core/domain/garden.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/garden.py) | Validates PlantForm, CareForm and EntryForm. Returns a dashboard and gates journal photo reads. |
| [services/core/domain/location.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/location.py) | Encodes discovery forms. Replaces nearby profile IDs with plant-name trends for other Core views. |
| [services/core/domain/recommendations.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/recommendations.py) | Checks personal preferences and consent. Calls discover and trends before requesting suggestions. |
| [services/core/domain/doctor.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/doctor.py) | Checks ownership, prepares the image, calls status or analyse and optionally writes Journal. |
| [services/core/domain/market.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/market.py) | Constructs group membership data and the seller context, forwards catalogue calls and adds distances. |
| [services/core/domain/events.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/events.py) | Supplies actor and group information to calendar and adds location distances to the returned events. |

## 26   Feed and Location services

| Source file | Responsibility and connection |
| --- | --- |
| [services/feed/domain/urls.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/urls.py) | Routes internal/rank/ to ranking.rank. |
| [services/feed/domain/ranking.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/ranking.py) | Orders IDs by time or score and caches the rest of each page in Redis. |
| [services/feed/domain/consumer.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/consumer.py) | Reads feed:events, applies a transaction, saves the cursor and publishes the refresh hint. |
| [services/feed/domain/models.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/models.py) | Entry.apply handles insertions, newer versions and deletion markers by post ID. |
| [services/location/domain/urls.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/urls.py) | Routes internal/discover/ to discovery.discover. |
| [services/location/domain/discovery.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/discovery.py) | Resolves coordinates, caches city lookups, queries radius matches and synchronises public map records. |
| [services/location/domain/models.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/models.py) | Defines Area for each personal location and Place for active stores and public events. |
| [services/feed/domain/migrations/0001_initial.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/migrations/0001_initial.py) | Creates Entry with ranking inputs, version and publication time. |
| [services/location/domain/migrations/0001_initial.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/migrations/0001_initial.py) | Creates geography-backed Area and Place tables and uniqueness constraints. |

## 27   Marketplace, Events and internal APIs

| Source file | Responsibility and connection |
| --- | --- |
| [services/marketplace/domain/urls.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/urls.py) | Routes internal/catalogue/ to catalogue.market. |
| [services/marketplace/domain/catalogue.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/catalogue.py) | Checks visibility, validates StoreForm and ListingForm, serves images and syncs store locations. |
| [services/marketplace/domain/models.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/models.py) | Defines Store by seller and Listing with product or produce fields. |
| [services/events/domain/urls.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/urls.py) | Routes internal/calendar/ to calendar_api.calendar. |
| [services/events/domain/calendar_api.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/calendar_api.py) | Validates events, filters guests, manages attendance and updates public location entries. |
| [services/events/domain/models.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/models.py) | Defines Event and its Registration rows with a unique event-person pair. |
| [services/recommendations/main.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/main.py) | Defines Preferences, health and suggest endpoints. Fetches and validates optional forecast data. |
| [services/recommendations/engine.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/engine.py) | Defines the catalogue, computes temperature bands and ranks compatible plants. |
| [services/plant_doctor/main.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/main.py) | Creates the FastAPI application, includes the vision router and exposes health. |
| [services/plant_doctor/vision.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/vision.py) | Validates Photo, checks internal authentication and invokes the provider with an Assessment schema. |

## 28   Migrations and database bootstrap

| Source file | Responsibility and connection |
| --- | --- |
| [infra/postgres/init.sql](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/init.sql) | Initialises local PostGIS, service roles, schemas and search paths on a new volume. |
| [infra/postgres/production.sql](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/postgres/production.sql) | Bootstraps the production database using deployment-specific credentials. |
| [services/core/domain/migrations/0001_initial.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0001_initial.py) | Creates the original profile and staff records for account management. |
| [services/core/domain/migrations/0002_community_follow_membership.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0002_community_follow_membership.py) | Adds groups, follows and membership constraints. |
| [services/core/domain/migrations/0003_post.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0003_post.py) | Adds Post and its audience and reaction relations. |
| [services/core/domain/migrations/0004_feedevent.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0004_feedevent.py) | Creates the outbox and backfills existing published posts. |
| [services/core/domain/migrations/0005_plant_journal_reminder.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0005_plant_journal_reminder.py) | Creates private plants, journal entries and reminders. |
| [services/core/domain/migrations/0006_journal_assessment.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/0006_journal_assessment.py) | Adds optional assessment JSON to a journal entry. |
| [services/marketplace/domain/migrations/0001_initial.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/migrations/0001_initial.py) | Creates stores and listings in the marketplace schema. |
| [services/events/domain/migrations/0001_initial.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/migrations/0001_initial.py) | Creates events and their registration relationship. |

## 29   Infrastructure and monitoring

| Source file | Responsibility and connection |
| --- | --- |
| [infra/nginx/default.conf](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/nginx/default.conf) | Routes development traffic to the frontend or Core and allows selected internal health checks. |
| [infra/nginx/production.conf.template](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/nginx/production.conf.template) | Provides production HTTPS routing, security headers and the Core gateway. |
| [infra/create_production_env.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/create_production_env.py) | Validates the hostname and generates private deployment configuration without overwriting existing secrets. |
| [infra/seed_demo.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/seed_demo.py) | Creates fictional accounts, photos, posts and plans. Uses Core endpoints for the other services and marks completion. |
| [infra/ci-services.sh](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-services.sh) | Runs gateway, Django, migration, PostGIS and offline AI checks against the CI stack. |
| [infra/ci-browser.sh](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/ci-browser.sh) | Runs browser journeys and starts temporary services for offline Plant Doctor tests. |
| [infra/deploy.sh](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/infra/deploy.sh) | Locks deployment, builds and activates a release, checks HTTPS and attempts rollback on failure. |
| [monitoring/Start-Dashboard.cmd](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/Start-Dashboard.cmd) | Windows launcher for the local developer dashboard. |
| [monitoring/dashboard.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/dashboard.py) | Collects service, traffic, AI and database statistics and serves a loopback HTTP interface. |
| [monitoring/index.html](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/index.html) | Displays monitor snapshots and handles authentication, locking and manual refresh. |
| [monitoring/overview.sql](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/monitoring/overview.sql) | Reads aggregate application statistics across schemas for the monitor. |

## 30   Backend test coverage

| Source file | Responsibility and connection |
| --- | --- |
| [services/core/domain/tests.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/tests.py) | Exercises account login, profile selection and delegated staff access. |
| [services/core/domain/test_community.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_community.py) | Checks group roles, invitations and following behaviour. |
| [services/core/domain/test_posts.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_posts.py) | Checks post creation, visibility, editing, uploads and reactions. |
| [services/core/domain/test_timeline.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_timeline.py) | Exercises ranked page integration and visibility checks. |
| [services/core/domain/test_garden.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_garden.py) | Checks private plants, journals, photos and reminders. |
| [services/core/domain/test_location.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_location.py) | Checks location proxy behaviour and private trend aggregation. |
| [services/core/domain/test_recommendations.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_recommendations.py) | Checks preferences and the boundary between Core and the recommendation service. |
| [services/core/domain/test_doctor.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/test_doctor.py) | Checks consent, assessment handling and journal persistence. |
| [services/feed/domain/tests.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/tests.py) | Checks ranking and handling of versioned stream entries. |
| [services/marketplace/domain/tests.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/tests.py) | Checks store and listing behaviour and seller permissions. |
| [services/events/domain/tests.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/tests.py) | Checks event visibility, publishing and participation rules. |
| [services/plant_doctor/test_vision.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/plant_doctor/test_vision.py) | Uses HTTPX mock responses to test the vision integration offline. |
| [services/recommendations/test_engine.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/recommendations/test_engine.py) | Checks catalogue filtering, weather and the ranking rules. |

## 31   Browser test journeys

| Source file | Responsibility and connection |
| --- | --- |
| [tests/e2e.cjs](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/e2e.cjs) | Registers an account, creates a plant and private post, then checks mobile persistence. |
| [tests/community-e2e.cjs](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/community-e2e.cjs) | Checks an outsider, invitation, accepted member, changed role and removal. |
| [tests/garden-e2e.cjs](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/garden-e2e.cjs) | Exercises plant edits, private photos, journal ordering, reminders and deletion. |
| [tests/location-e2e.cjs](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location-e2e.cjs) | Uses multiple gardeners to test sharing, radius, trend thresholds and preferences. |
| [tests/marketplace-e2e.cjs](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/marketplace-e2e.cjs) | Checks a seller and buyer, nearby storefronts, stock changes and private group ads. |
| [tests/events-e2e.cjs](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/events-e2e.cjs) | Checks invitations, poster bytes, registration privacy and cancellation. |
| [tests/doctor-e2e.cjs](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor-e2e.cjs) | Exercises the doctor UI against temporary Core and the simulated provider fixture. |
| [tests/dashboard-e2e.cjs](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/dashboard-e2e.cjs) | Checks desktop and mobile monitoring behaviour and access to the local dashboard. |
| [tests/demo-e2e.cjs](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/demo-e2e.cjs) | Reads populated pages as gardener, nursery and organiser. Run separately after demo.py. |

## 32   Integration checks and test settings

| Source file | Responsibility and connection |
| --- | --- |
| [tests/doctor_fixture.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/doctor_fixture.py) | Intercepts SDK traffic with HTTPX and simulates success, limits and timeout responses. |
| [tests/location_check.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/location_check.py) | Runs spatial service assertions in a rollback-only database transaction. |
| [tests/performance.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/performance.py) | Times repeated local requests across synthetic sessions and compares market and event reads. |
| [tests/recovery.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/recovery.py) | Uses disposable services for outage and process restart checks. |
| [tests/production_check.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/production_check.py) | Checks an isolated HTTPS deployment, headers, login and service boundaries. |
| [tests/smoke.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/smoke.py) | Checks the frontend, five Django health endpoints and two blocked AI health paths. |
| [tests/test_dashboard.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/test_dashboard.py) | Tests monitoring calculations and offline behaviour without a live app stack. |
| [tests/deploy.sh](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/tests/deploy.sh) | Simulates deployment behaviour and image rollback in a controlled test environment. |
| [services/core/config/test_settings.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/config/test_settings.py) | Selects the Core test database and settings for the domain suite. |
| [services/events/config/test_settings.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/config/test_settings.py) | Selects the Events test database for calendar tests. |
| [services/feed/config/test_settings.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/config/test_settings.py) | Selects the Feed test database for projection and ranking tests. |
| [services/marketplace/config/test_settings.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/config/test_settings.py) | Selects the Marketplace test database for visibility and listing tests. |

## 33   Package markers

| Source file | Responsibility and connection |
| --- | --- |
| [services/core/domain/__init__.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/__init__.py) | Defines the service-local domain package imported by shared Django settings. |
| [services/core/domain/migrations/__init__.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/core/domain/migrations/__init__.py) | Makes the migration directory importable for Django discovery. |
| [services/events/domain/__init__.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/__init__.py) | Defines the service-local domain package imported by shared Django settings. |
| [services/events/domain/migrations/__init__.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/events/domain/migrations/__init__.py) | Makes the migration directory importable for Django discovery. |
| [services/feed/domain/__init__.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/__init__.py) | Defines the service-local domain package imported by shared Django settings. |
| [services/feed/domain/migrations/__init__.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/feed/domain/migrations/__init__.py) | Makes the migration directory importable for Django discovery. |
| [services/location/domain/__init__.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/__init__.py) | Defines the service-local domain package imported by shared Django settings. |
| [services/location/domain/migrations/__init__.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/location/domain/migrations/__init__.py) | Makes the migration directory importable for Django discovery. |
| [services/marketplace/domain/__init__.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/__init__.py) | Defines the service-local domain package imported by shared Django settings. |
| [services/marketplace/domain/migrations/__init__.py](https://github.com/thakshaks/garden_tile/blob/4bb882e4b9f267958d8e1400ac9134dc6bd6764a/services/marketplace/domain/migrations/__init__.py) | Makes the migration directory importable for Django discovery. |

## 34   Trace a change before you edit

Suppose a user can see an old saved card after leaving a group. First determine whether the old content is still in browser memory, whether Core returns it on a fresh request, or whether a photo URL remains accessible.

### Reproduce the boundary

| Check | Expected path |
| --- | --- |
| 1   See the original content | With two disposable accounts, invite the second, accept, open a private group post and save it. Record the synthetic post ID. |
| 2   Remove the member | Use the founder’s community controls. The membership row should disappear from Core. |
| 3   Reload each entry point | The saved tab, tab=link with the ID and the post photo all consult current visibility. Only the owner or another authorised viewer should still see the content. |
| 4   Diagnose stale ordering | If Latest works but Home lags, inspect the outbox, relay schedule, Feed reader and checkpoint. Ranking cannot grant access. |
| 5   Extend the regression test | Update test_posts.py and tests/community-e2e.cjs. Cover a positive read, a denied read and a fresh browser session. |

### What the inventory covers

The atlas covers 133 tracked source, runtime, configuration and test files in revision 4bb882e. It excludes existing design documents and static photographs. The companion index resolves Python and frontend definitions to GitHub lines and inventories the npm lockfile. Library descriptions describe project use, not every internal routine of third-party packages.

Treat the URLs and class names as a snapshot. A new checkout may have changed. Compare the matching commit before debugging line numbers. The examples describe application logic and do not establish a live deployment or a model accuracy claim.

## 35   Try a complete API round trip

On the local app, sign in with a personal profile. Run this example in that tab’s developer console. It requests suggestions using manual conditions. It does not write to the garden, send a photo or request a forecast.

~~~text
async function trySuggestions() {
  const base = '/api/core/'
  const session = await fetch(base + 'auth/session/')
  if (!session.ok) throw Error('Session unavailable')
  const { active, csrf } = await session.json()
  if (!active) throw Error('Sign in first')
  const body = new FormData()
  body.set('profile', String(active))
  body.set('space', 'Balcony')
  body.set('light', 'sun')
  body.set('climate', 'warm')
  const res = await fetch(base + 'recommendations/', {
    method: 'POST', headers: { 'X-CSRFToken': csrf }, body
  })
  if (!res.ok) throw Error('HTTP ' + res.status)
  const data = await res.json()
  console.table(data.suggestions)
}
trySuggestions()
~~~

### Trace it in the Network panel

Filter by recommendations. Check the URL and multipart fields. Core receives the session cookie automatically on a same-origin request. The browser shows the request to Core. The second network hop is visible in the service logs.

~~~text
docker compose logs --tail 30 core recommendations
~~~

Compare recommendations.py with main.py in services/recommendations. The former handles the browser profile, form and optional location. The latter expects JSON, validates Preferences and calls engine.suggest. Only the final result returns to the browser.

### Confirm the installed Python environment

~~~text
docker compose exec -T core python -m pip list
docker compose exec -T recommendations python -m pip list
docker compose exec -T plant-doctor python -m pip list
~~~

The Docker engine was unavailable during this documentation review. These read-only commands let you compare installed versions with the declared constraints once the containers are running.
