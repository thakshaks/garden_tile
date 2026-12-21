# Garden Tile | Codex Evidence Pack

A gardener wants to learn what grows nearby, keep a private photo journal and offer surplus produce to neighbours. Garden Tile lets the gardener choose who sees each contribution.

This solo project record pairs excerpts from the developer’s requests with repository evidence through commit 34ce60b. The brief names Understand and Automate. The six intervening labels are a project mapping pending confirmation against the workshop rubric.

### 01   Understand the problem

> **Prompt excerpt**  “Use simple language.”

The developer separated personal needs from group activities. Codex helped capture four perspectives in the requirements. Gardeners manage plants and groups, organisations publish public updates, shops advertise local stock and organisers promote events. A key privacy rule emerged early. Produce ads belong only in groups the seller has joined.

**Evidence**  `8e5f970` · [Garden-Tile-Requirements.md](Garden-Tile-Requirements.md) · [Garden-Tile-Connections.png](Garden-Tile-Connections.png)

### 02   Plan the work

> **Prompt excerpt**  “I am participating individually. For the AI part we can think later”

The developer prioritised community and garden features before AI. Codex mapped requirements to services and roles. This made it possible to plan separate checks for personal, business and organisation access. The marketplace scope settled on local discovery and seller contact. Checkout and delivery remain outside this release.

**Evidence**  `8e5f970` · [Garden-Tile-Requirements.docx](Garden-Tile-Requirements.docx) · [Garden-Tile-Architecture.docx](Garden-Tile-Architecture.docx)

To follow the history, run git log --oneline --all and git show --stat 8e5f970. The first commit groups several design activities. Commit IDs locate artifacts and do not date individual prompts.

## From screen designs to working services

### 03   Design desktop and mobile flows

> **Prompt excerpt**  “When a user clicks on a shop or nursery tile, it should open a page displaying all the products available in that shop or nursery.”

The developer reviewed alternatives and selected option A with option B’s spacing. The design uses a tile grid for browsing, a dedicated shop page for products and a mobile drawer for secondary actions. The feed leaves the left side free for posts. Compare the two feed previews and the drawer below.

**Evidence**  `8e5f970` · [Garden-Tile-Wireframes.docx](Garden-Tile-Wireframes.docx) · [desktop.png](ui-preview/desktop.png) · [phone.png](ui-preview/phone.png) · [drawer.png](ui-preview/drawer.png)

![desktop preview](ui-preview/desktop.png)

![phone preview](ui-preview/phone.png)

![drawer preview](ui-preview/drawer.png)

### 04   Build the application

> **Prompt excerpt**  “Start with community and group management.”

Codex helped implement group membership and audience checks in Django Core. The developer then requested separate location, marketplace and event services. A React interface connects these features. Core calls an internal recommendation service and handles consent before forwarding a plant photo to Plant Doctor.

**Evidence**  `e8e6aec` · [community.py](../services/core/domain/community.py) · `9731ce6` · [doctor.py](../services/core/domain/doctor.py) · [engine.py](../services/recommendations/engine.py) · [compose.yaml](../compose.yaml)

## Verification and release preparation

### 05   Test the user journeys

> **Prompt excerpt**  “Ok go ahead with location and plant recommendation end-to-end testing”

The recorded browser test put cherry tomato first after three nearby growers opted in. Shrinking the search radius or withdrawing one grower’s consent removed the trend. A separate community test confirmed that a removed member lost access through both saved posts and shared links. These checks connect privacy requirements to visible behaviour.

**Evidence**  `2b77d85` · [Test-Report.md](Test-Report.md) · [location-e2e.cjs](../tests/location-e2e.cjs) · [community-e2e.cjs](../tests/community-e2e.cjs)

The report covers several revisions. Mobile checks used browser emulation. Plant Doctor used a simulated provider to exercise errors, consent and journal saving. These results establish neither diagnostic accuracy nor live model performance.

### 06   Deploy to an isolated environment

> **Prompt excerpt**  “Create the project folder structure and Docker Compose configuration based on our finalised architecture.”

Codex helped package 13 containers and document startup. The recorded local production rehearsal used temporary credentials and a test certificate. HTTPS redirects, secure cookies, sign-in and logout passed. The developer deferred HSTS subdomain coverage and preload pending domain review. The temporary stack was removed. No public deployment is claimed.

**Evidence**  `2b77d85` · [compose.production.yaml](../compose.production.yaml) · [production_check.py](../tests/production_check.py) · [Production.md](Production.md)

To reproduce the local launch from the repository root, run docker compose up --build --wait and then python tests/smoke.py. Open http://localhost:8080/login. Use docker compose down to stop while keeping the local data.

## Operations and model evidence

### 07   Monitor and improve reliability

> **Prompt excerpt**  “Go ahead with developing a developer monitoring dashboard”

The local dashboard tracks service health, resource use and error counts. Four offline dashboard tests passed during pack preparation. In an earlier recovery drill, My Garden stayed available while suggestions returned HTTP 503. After a process exit, Docker restarted the service and suggestions succeeded after 9.66 seconds.

**Evidence**  `cbf1740` · [dashboard.py](../monitoring/dashboard.py) · [test_dashboard.py](../tests/test_dashboard.py) · [Performance-and-Recovery.md](Performance-and-Recovery.md) · [Test-Report.md](Test-Report.md)

A separate five-session comparison recorded 54 successful requests per version. Marketplace and Events combined had a 95th percentile of 2,997 ms before changes and 542 ms after. Median latency moved from 366 to 369 ms. This short run cannot establish capacity.

### 08   Automate verification and releases

> **Prompt excerpt**  “Ok go ahead with CI/CD automation using GitHub Actions in the original project.”

GitHub Actions verified commit 34ce60b. Service tests, browser journeys with simulated vision and recovery checks passed. The run uploaded a source archive and checksum. Production deployment requires a separate manual request on main.

**Evidence**  `34ce60b` · [garden-tile.yml](../.github/workflows/garden-tile.yml) · [ci-services.sh](../infra/ci-services.sh) · [ci-browser.sh](../infra/ci-browser.sh) · [CI-CD.md](CI-CD.md)

## Codex model attribution

All eight quoted requests used the same Codex model, gpt-6.3-astra, with reasoning effort set to low. The table follows the stage numbers in this pack. Dates reflect when each request was made, so their order differs from the stage sequence.

| Stage | Request time (UTC) | Codex model | Effort |
| --- | --- | --- | --- |
| 01  Understand | 2026-12-17 17:16:04 | gpt-6.3-astra | low |
| 02  Plan | 2026-12-14 13:58:46 | gpt-6.3-astra | low |
| 03  Design | 2026-12-17 19:44:19 | gpt-6.3-astra | low |
| 04  Build | 2026-12-18 18:08:40 | gpt-6.3-astra | low |
| 05  Test | 2026-12-19 17:23:03 | gpt-6.3-astra | low |
| 06  Deploy | 2026-12-18 17:37:03 | gpt-6.3-astra | low |
| 07  Monitor | 2026-12-20 05:37:30 | gpt-6.3-astra | low |
| 08  Automate | 2026-12-20 05:57:06 | gpt-6.3-astra | low |

### How to verify the record

Each prompt excerpt was matched to its original user message in the local Garden Tile Codex session history. The time comes from that message in UTC. The model and effort come from the corresponding turn_context record. The table covers the eight cited requests. Raw transcripts and private session identifiers are excluded.

### Application models

Plant Doctor uses gpt-5.4-mini as its configured default for optional photo analysis. The browser tests simulated the provider. Plant suggestions use local scoring rules. These application features are separate from the Codex development record.

[Public repository](https://github.com/thakshaks/garden_tile) · [Successful CI run](https://github.com/thakshaks/garden_tile/actions/runs/50854477872)

[Download Garden Tile v1.0.0](https://github.com/thakshaks/garden_tile/releases/tag/v1.0.0)
