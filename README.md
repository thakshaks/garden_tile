# Garden Tile

Garden Tile is a planned web app for gardeners who want to learn from neighbours, care for their plants and share what they grow.

**Project status — Design phase.** This solo hackathon project currently contains requirements, screen designs and a proposed architecture. There is no runnable application yet.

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
| [Architecture proposal](docs/Garden-Tile-Architecture.docx) | Three backend options, their trade-offs and the recommended starting point |
| [Mermaid diagrams](docs/Garden-Tile-Architecture-Diagrams.md) | Service boundaries, deployment, community post delivery and location choices |

## Proposed architecture

The recommended design pairs a React and TypeScript frontend with a modular Django backend. Ten services share the Django project. FastAPI handles plant recommendations and Plant Doctor separately.

PostgreSQL with PostGIS stores application data and supports nearby searches. Redis and Django Channels deliver live feed updates. Celery handles background work and reminders. Docker Compose brings the components together for local development.
