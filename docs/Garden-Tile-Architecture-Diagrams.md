# Garden Tile — Architecture diagrams

## Figure 1 — Independent services

```mermaid
flowchart TB
 A[React browser client] --> G[API gateway]
 G --> B["Independent services<br/>S01 Authentication<br/>S02 Profile<br/>S03 Groups<br/>S04 Content<br/>S05 Feed"]
 G --> C["Independent services<br/>S06 Location<br/>S07 Recommendations<br/>S08 Plant Doctor<br/>S09 My Garden"]
 G --> D["Independent services<br/>S10 Marketplace<br/>S11 Events<br/>S12 Notifications"]
 B & C & D -.-> R[(Redis messaging)]
```

## Figure 2 — Grouped services

```mermaid
flowchart TB
 G[React via Nginx] --> A[Accounts • S01–02] & S[Social • S03–05] & T[Garden • S06, S09]
 G --> M[Market • S10] & E[Events • S11] & N[Alerts • S12]
 T --> I[FastAPI • S07–08]
```

## Figure 3 — Recommended architecture

```mermaid
flowchart TB
 U[Browser or installed PWA] -->|HTTPS and WebSocket| N[1 • Nginx]
 N -->|Interface| F[2 • React]
 N -->|API and live updates| D[3 • Django + Channels]
 D --> A[4 • FastAPI]
 A --> L[External AI provider]
 D --> P[(7 • PostgreSQL + PostGIS)]
 D <--> R[(8 • Redis)]
 B[6 • Celery Beat] --> R
 R --> W[5 • Celery worker]
 W --> P
 D --> O[Media storage]
 W --> O
```

## Figure 4 — Community post delivery

```mermaid
sequenceDiagram
 participant A as Author
 participant D as Django
 participant P as PostgreSQL
 participant R as Redis / Channels
 participant M as Member
 A->>D: Publish to group
 D->>P: Check membership and save
 P-->>D: Commit successful
 D-->>A: Post saved
 D->>R: Signal feed change
 R-->>M: Refresh if connected
 M->>D: Fetch feed or reconnect
 D->>P: Check access and query posts
 P-->>D: Permitted results
 D-->>M: Updated feed
```

## Figure 5 — Location choices

```mermaid
flowchart LR
 A[Location choice] --> B[Device permission] & C[Manual area] & D[Skip]
 B & C --> E[PostGIS proximity query]
 E --> F[Nearby ads] & G[Local growing trends]
 D --> H[General plant ideas]
```