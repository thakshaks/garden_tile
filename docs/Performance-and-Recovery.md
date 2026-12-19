# Garden Tile local performance and recovery

The 13-container Docker Desktop stack ran on x86-64 with four logical CPUs and 3.79 GiB available to Docker. The benchmark used the local Nginx gateway and five new personal accounts. Each active session requested seven endpoints three times with a 150 ms pause after each response. Registration and logout were outside the timed workload.

| Concurrent sessions | Requests | Successful | Elapsed | Requests/s | Median | 95th percentile | Slowest |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 21 | 21 | 6.44 s | 3.26 | 146 ms | 303 ms | 420 ms |
| 3 | 63 | 63 | 8.34 s | 7.55 | 188 ms | 521 ms | 688 ms |
| 5 | 105 | 105 | 11.26 s | 9.32 | 290 ms | 844 ms | 1,206 ms |

## Five-session results by endpoint

Each row covers 15 requests. Times include the full response body and JSON validation.

| Endpoint | Median (ms) | Slowest (ms) |
|---|---:|---:|
| Garden | 223 | 518 |
| Community | 234 | 720 |
| Home feed | 276 | 769 |
| Marketplace | 389 | 1,206 |
| Events | 411 | 1,132 |
| Location | 345 | 826 |
| Recommendations | 217 | 428 |

## Resource snapshots

One Docker Compose stats sample was requested during each stage. Sampling is asynchronous and may extend beyond a short stage. The values are neither averages nor peaks. Docker reports 100% per logical CPU.

| Sessions | Total CPU | Container memory | Highest CPU consumer |
|---:|---:|---:|---|
| 1 | 214.1% | 784.1 MiB | Recommendations |
| 3 | 143.8% | 758.0 MiB | Core |
| 5 | 269.9% | 778.3 MiB | Core |

## Failure and recovery

A disposable Core instance called a disposable recommendation service. Both used the existing Compose network. After the recommendation container stopped, Core returned HTTP 503 for suggestions. The same signed-in user could still read their garden, and the original stack continued to return recommendations. The first successful suggestion arrived 4.58 seconds after the manual start command began, including polling time. This initial run covered manual restart only. The follow-up below covers automatic restart. Both disposable containers were removed.

## Marketplace and Events follow-up

A separate before-and-after run used the same 13-container stack behind the gateway but timed only Marketplace and Events. Each session read each endpoint three times. All 54 requests succeeded on each version.

| Sessions | Marketplace median before → after | Events median before → after | Combined 95th percentile before → after |
|---:|---:|---:|---:|
| 1 | 194 → 169 ms | 225 → 140 ms | 269 → 235 ms |
| 3 | 1,030 → 181 ms | 504 → 213 ms | 1,798 → 274 ms |
| 5 | 389 → 364 ms | 347 → 369 ms | 2,997 → 542 ms |

With five sessions the combined median went from 366 to 369 ms. The slowest requests improved in this sample, while typical response time changed little. Small sample sizes and local CPU contention make the tail timings variable. Repeat on a populated deployment before setting performance targets.

Marketplace now limits listing candidates by seller and calculates photo presence during the listing query. Events limits candidate hosts, computes registration counts in SQL and loads guest names for hosts only. Both still verify exact group access. Core skips distance lookups when no stores or mapped events are present.

## Automatic restart

All 13 services use Docker's `unless-stopped` policy. After a process exits Docker restarts the container. An intentional Docker stop keeps it stopped. A failed health check alone does not trigger a restart. Use `docker compose ps` and `docker compose logs --tail 100 SERVICE` to investigate persistent failures.

The follow-up test ended the main process in a disposable Recommendations container. Docker recorded one restart. Core returned a valid suggestion 9.66 seconds after the termination command began, including startup and polling. The separate manual stop test returned HTTP 503 for suggestions during the outage, kept Garden accessible and recovered in 5.47 seconds after manual start. Neither test stopped the main stack.

## Reproduce from the project root

With the local Compose stack running on port 8080, use Python 3 and Docker Compose.

~~~powershell
python tests/performance.py --stats
# Optional focused run, creates five more local accounts
python tests/performance.py --market-events
python tests/recovery.py
python tests/smoke.py
~~~

Each benchmark creates five local accounts. The recovery test creates one. Both scripts sign out their test accounts. The account records remain. The recovery script stops only its temporary services. Omit --stats to run the request benchmark without Docker telemetry.

## Interpretation

These short checks cover light read traffic on fresh profiles and preference-based recommendations. They exclude browser rendering, large datasets, simultaneous sign-ups, media uploads and live AI calls. The rates include pacing and do not establish maximum capacity. Profile Marketplace and Events first, then repeat with populated accounts on the target ARM host before estimating demo capacity.
