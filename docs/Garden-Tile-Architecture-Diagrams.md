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

## Figure 3 — Option C (alternative)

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
 participant C as Core
 participant R as Redis Streams
 participant F as Feed
 participant M as Member
 A->>C: Publish to group
 C->>C: Verify membership
 C->>C: Save post and outbox together
 C-->>A: Saved
 C->>R: Relay post ID and version
 R->>F: Deliver event
 F->>F: Update ranking once
 F-->>M: Live refresh hint
 M->>F: Fetch feed or reconnect
 F->>C: Check IDs for this member
 C-->>F: Currently visible posts
 F-->>M: Ranked results
```

## Figure 5 — Location choices

```mermaid
flowchart LR
 A[Location choice] --> B[Device permission] & C[Manual area] & D[Skip]
 B & C --> E[PostGIS proximity query]
 E --> F[Nearby ads] & G[Local growing trends]
 D --> H[General plant ideas]
```

## Figure 6 — Final service boundaries

```mermaid
flowchart TB
 UI[React web app] --> NG[Nginx gateway]
 NG --> F[Feed] & M[Marketplace] & C[Core] & E[Events] & L[Location]
 F & M & E -->|Access checks| C
 M -->|Nearby shops| L
 C -->|Local trends| L
 C --> A[Recommendations] & B[Plant Doctor]
 classDef ai fill:#fdefd1,stroke:#bc822d
 class A,B ai
```
