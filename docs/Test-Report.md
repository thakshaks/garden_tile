# Garden Tile test report

**Test date** — 19 December 2026  
**Project** — Original Garden_tile workspace  
**Scope** — Consolidated results from earlier runs. No tests were rerun to prepare this report.

## Summary

The tested local workflows passed after retries. The strongest evidence covers private group access, garden data privacy, marketplace visibility and event participation. Live Plant Doctor diagnosis, sustained load and a fully native OCI deployment remain unverified.

The original stack ran in Docker Desktop on Windows with four logical x86 CPUs and 3.79 GiB available to Docker. Browser tests used Playwright with headless Edge, separate account sessions and mobile emulation. No physical phone was tested. The runs spanned multiple development revisions. Counts below describe individual runs and overlap across suites.

## Functional results

| Area and test script | Result | Evidence |
|---|---|---|
| [Gateway](../tests/smoke.py) | Passed | Frontend and five Django health checks responded. The two private AI routes returned 404 at the gateway. |
| [Account and navigation](../tests/e2e.cjs) | Passed | Registration, plant persistence, group creation, private blog, bookmark, sign-out, mobile sign-in and navigation worked. |
| [Communities](../tests/community-e2e.cjs) | Passed | Outsiders and pending invitees received no private post data. Accepted members could bookmark posts. Removal revoked access through shared links and saved posts. Promotion and demotion changed controls after refresh. |
| [Marketplace](../tests/marketplace-e2e.cjs) | Passed | A nursery published a product with a photo. Buyers saw price and stock changes. A store 1.1 km away appeared inside a 5 km radius. Moving outside the radius excluded it. Group produce access ended after removal. |
| [Events](../tests/events-e2e.cjs) | Passed | Private invitations, public competitions, registration, withdrawal, roster privacy, forwarding, edits and cancellation worked. The downloaded 900 × 1080 PNG matched the generated poster. |
| [Personal garden](../tests/garden-e2e.cjs) | Passed | Journal entries and gallery photos appeared in the expected order. Oversized uploads were rejected. Another account could not retrieve private photos. Due alerts, recurring tasks, care logging and deletion worked. |
| [Location and suggestions](../tests/location-e2e.cjs) | Passed | Three consenting growers made cherry tomato rank first. Reducing the radius from 5 km to 2 km or withdrawing one grower's consent removed the trend. Adding the recommendation persisted it and disabled duplicate addition. |
| [Plant Doctor](../tests/doctor-e2e.cjs) | Passed with simulated provider | The running app showed the missing-key warning. An [offline fixture](../tests/doctor_fixture.py) exercised consent, invalid uploads, unclear images, rate limits, timeouts, journal opt-in, private photo access and follow-up reminders. Failed requests left the journal unchanged. |

Separate live checks returned a Pune city match and a seven-day Open-Meteo forecast. The recommendation tests verified catalogue rules and ranking. They did not establish agricultural accuracy. Plant Doctor sent no photos to a live model.

## Backend and regression checks

| Run | Outcome |
|---|---|
| Core, Marketplace and Events after optimisation | 24 Core, 5 Marketplace and 6 Events tests passed. Both affected browser suites passed again. |
| Location and recommendations | 6 Core checks and 5 engine tests passed. The [PostGIS check](../tests/location_check.py) passed and rolled back its changes. |
| Personal garden | 3 targeted Core tests passed. |
| Plant Doctor | 3 Core and 2 offline vision tests passed. |

Some running images lacked their test modules. Temporary containers loaded the repository tests when required. Registration initially timed out in two browser runs. Longer waits and staggered account creation allowed the runs to complete. Concurrent registration capacity remains unmeasured. Disposable accounts and some earlier sample records remain in the development database.

## Performance and recovery

All 189 measured requests succeeded across seven authenticated endpoints. Registration and logout were outside the timed workload.

| Concurrent sessions | Requests | Median | 95th percentile | Slowest |
|---:|---:|---:|---:|---:|
| 1 | 21 | 146 ms | 303 ms | 420 ms |
| 3 | 63 | 188 ms | 521 ms | 688 ms |
| 5 | 105 | 290 ms | 844 ms | 1,206 ms |

In a separate Marketplace and Events comparison, all 54 requests per version succeeded. With five sessions, the combined 95th percentile fell from 2,997 to 542 ms. The median changed from 366 to 369 ms. The short samples do not establish a reliable percentage improvement or maximum capacity.

Stopping a disposable recommendation service returned HTTP 503 for suggestions while My Garden remained available. After a separate process exit, Docker restarted the container once and a suggestion succeeded after 9.66 seconds. A failed health check alone does not trigger this policy. See [performance measurements and reproduction steps](Performance-and-Recovery.md).

## Production configuration check

An isolated 13-container stack used temporary credentials, fresh volumes and a locally trusted test certificate. [HTTPS verification](../tests/production_check.py) passed for redirects, headers, secure cookies, authentication, service reads and logout. Only the gateway published host ports. Redis rejected unauthenticated access, only the Core application role could access the Core schema, and Celery responded to a ping.

Django reported W005 and W021. HSTS subdomain coverage and preload were deferred pending domain review. An idle feed timeout prompted a longer Redis socket timeout. The subsequent idle read and development smoke checks passed. The temporary production stack was removed. See the [production guide](Production.md).

## Separate OCI compatibility run

These results apply only to the sibling garden_tile_oci copy. All 13 services started locally. Twelve ran as ARM64 under emulation. Redis refused ARM64 startup after a kernel safety warning, so the local test used x86 Redis. The safety check remained enabled. PostgreSQL 16 with PostGIS 3.7.0 passed a spatial proximity query. The quick architecture checks and gateway smoke tests passed. The OCI test stack was shut down afterward.

## Remaining release checks

1. Run the full architecture and dependency checks on a native Ampere VM, including ARM64 Redis.
2. Verify live Plant Doctor responses with approved images and a configured API key.
3. Repeat concurrent registration and sustained traffic tests with populated accounts and media.
4. Check physical phones, production DNS, publicly trusted TLS, certificate renewal and backup restoration.
