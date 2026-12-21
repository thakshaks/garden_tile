# Garden Tile v1.0.0 submission review

## What a judge can verify

| Challenge deliverable | Review |
| --- | --- |
| Public repository with history and agent instructions | [Repository](https://github.com/thakshaks/garden_tile) is public. [Six commits through the release](https://github.com/thakshaks/garden_tile/commits/v1.0.0/) include [AGENTS.md](../AGENTS.md). Several activities share a commit. |
| Codex evidence across eight stages and models used | [Evidence pack](Codex-Evidence-Pack.md) contains eight stages, prompt excerpts and supporting files. Exact development model names are missing. Verify the six intermediate labels against the workshop rubric. |
| Live URL or runnable release | [v1.0.0](https://github.com/thakshaks/garden_tile/releases/tag/v1.0.0) passed a fresh installation from the public source archive. It needs Docker Compose and an internet connection for the first build. |

## Reproduction record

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

## Submission action

Attach original session records identifying the Codex models used for the corresponding tasks. Keep the application’s Plant Doctor model separate from those development records. Submit the release page alongside the repository so judges can find the named archive and installation guide.
