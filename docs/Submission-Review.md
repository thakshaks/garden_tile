# Garden Tile submission review

**Submission route** · [Public repository](https://github.com/thakshaks/garden_tile) · [Runnable release v1.2.0](https://github.com/thakshaks/garden_tile/releases/tag/v1.2.0) · [Current evidence pack](Codex-Evidence-Pack.md)

## What a judge can verify

| Requirement | Evidence and scope |
| --- | --- |
| Solo project and timing | The developer describes a solo build. The earliest cited planning prompt is 14 December 2026 UTC. The [first commit](https://github.com/thakshaks/garden_tile/commit/8e5f970) is dated 18 December. The workshop date is needed to confirm eligibility. |
| Source and development history | [Commit history](https://github.com/thakshaks/garden_tile/commits/main/), [agent instructions](../AGENTS.md), [service tests](../services/core/domain/test_community.py) and [browser tests](../tests/). |
| Eight stages and Codex capabilities | The [evidence pack](Codex-Evidence-Pack.md) maps each stage to work and artifacts. A separate table identifies the model for each verified prompt. |
| Runnable submission | [Installation guide](https://github.com/thakshaks/garden_tile/releases/download/v1.2.0/INSTALL.md) and [demo instructions](../README.md#explore-a-populated-demo). The app runs locally using Docker and Python. |
| Public safety | The demo uses fictional accounts. Keep the demo on loopback. The [production guide](Production.md) covers separate secrets and TLS. |

## Release verification

The [v1.2.0 workflow](https://github.com/thakshaks/garden_tile/actions/workflows/garden-tile.yml) checks a fresh install and an upgrade from the original v1.1.1 seed on isolated runners. Each path seeds twice and checks 14 profiles, 20 posts and five account journeys. The upgrade test also checks that a saved edit survives. See the release notes for the run tied to the shipped commit.

### Previous release

The public v1.1.1 source archive matched the published SHA-256 checksum and contained AGENTS.md, demo.py and tests/demo-e2e.cjs. [CI passed](https://github.com/thakshaks/garden_tile/actions/runs/50863828963) on [4bb882e](https://github.com/thakshaks/garden_tile/commit/4bb882e). The updated evidence pack is separate from those release assets.

For a short walkthrough, run `python demo.py` from the extracted release. Use the [three demo sign-ins](../README.md#explore-a-populated-demo). Open Cherry tomato as the gardener, inspect Fern Lane stock as the nursery and open the workshop guest list as the organiser. Sign out between roles. Stop with `python demo.py stop`.

## Publication checks

A local history scan found no tracked .env, PEM, .key, SQLite or media paths and no matches for the selected private-key, OpenAI and GitHub token patterns. Four offline dashboard tests passed. These checks cannot establish ownership of code or images, or rule out confidential information in documents. Review provenance and the workshop date before submitting.

## Historical fresh installation of v1.0.0

These results apply only to v1.0.0. The v1.1.1 check above verified the download and archive contents without repeating the fresh installation.

Downloaded the four named assets anonymously. The archive, installation guide and release notes matched SHA256SUMS.txt. The published tag resolved to [34ce60b](https://github.com/thakshaks/garden_tile/commit/34ce60b624099c448e60bc339b33d22e9c486a14), the commit tested by [GitHub Actions](https://github.com/thakshaks/garden_tile/actions/runs/50854477872).

Extracted the archive in a fresh temporary directory on Windows. Used a separate Compose project with new volumes, port 18086 and an empty OpenAI key. Docker reused cached build layers. This checks a new installation on an existing Docker host. A completely uncached build could take longer.

Compose configuration and startup passed. All 13 containers ran. The gateway smoke test reached the frontend and five Django health endpoints. Both internal AI routes returned the expected 404. The release browser scripts ran with only the target port changed in temporary copies. They used headless Edge and mobile emulation.

### Browser results

All six suites exited successfully on the extracted release.

| Suite | Verified behaviour |
| --- | --- |
| [Account and navigation](../tests/e2e.cjs) | Registration, plant persistence, group blog, saved post after mobile sign-in and mobile journal |
| [Location](../tests/location-e2e.cjs) | Manual growing conditions, local trend threshold, consent withdrawal and adding recommendations |
| [Garden](../tests/garden-e2e.cjs) | Photo privacy, gallery order, reminders, care logs and deletion |
| [Community](../tests/community-e2e.cjs) | Pending and accepted invitations, role changes and revoked access through saved posts and shared links |
| [Marketplace](../tests/marketplace-e2e.cjs) | Nearby nursery filtering, price and stock changes, private produce listings |
| [Events](../tests/events-e2e.cjs) | Private invitations, poster download, registration, attendee privacy, edits and cancellation |

## Suggested judging walkthrough

1. Register a personal account. Choose Personal Space → Suggestions and set growing conditions manually. Add a suggested plant to My Garden. This works without location permission or a paid model key.
2. Record growth in the journal. Create a group and publish a group-only blog. Bookmark it, then sign out and sign back in at phone width to show the saved post.
3. Use a second account to demonstrate the difference between a pending invitation and confirmed membership. Show how removal prevents access to a private post.

Fresh accounts start with little local content. Prepare synthetic accounts and sample listings before a timed presentation. For a short demo, prioritise the recommended plant and private group journey. Live Plant Doctor results, physical phones and a public production deployment were outside this review.
