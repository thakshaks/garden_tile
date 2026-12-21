# GitHub Actions and deployment

The [workflow](../.github/workflows/garden-tile.yml) belongs to the original Garden Tile project. It runs on GitHub-hosted x86-64 Ubuntu runners. The separate OCI checkout is outside its scope.

## Checks and release

Pull requests run verification with a read-only repository token. Pushes to main and manual runs also produce a downloadable source release after all checks succeed. Select the successful run under **Actions → Garden Tile CI and deployment**. Download the artifact named for the commit and unzip it. It contains a source archive and SHA-256 checksum. On Linux run the following in an empty folder containing those two files.

~~~sh
sha256sum -c garden-tile.sha256
tar -xzf garden-tile.tar.gz
docker compose up --build --wait
python3 tests/smoke.py
~~~

Open http://localhost:8080/login. The release needs Docker Compose and network access to build. Artifacts expire after 14 days. The source archive contains tracked files only. Include the monitoring directory, dashboard tests and the other application changes when publishing the workflow.

The verification job checks Python and browser script syntax, runs dashboard unit tests and simulates deployment rollback. It validates both Compose files, builds the frontend and backend, starts an isolated database, runs Django suites and migration checks, exercises PostGIS, tests both AI services offline, runs eight Chromium suites and verifies restart recovery. No paid model key is required. Test containers, including the offline vision fixture, run on an ephemeral runner. Avoid running CI cleanup against a development database.

## One-time production setup

Use a dedicated x86-64 Linux host with Docker Compose supporting !override, SSH, Bash, tar, flock, Python 3 and curl. The original PostGIS image is AMD64-only. Do not target an Ampere VM with this workflow.

1. Create a restricted deployment account with access to Docker. Treat that permission as privileged. Prepare ~/garden-tile/shared in its home directory. Keep environment files, certificates and private keys outside Git.
2. Follow [Production setup](Production.md) to prepare the hostname, DNS, firewall, TLS and credentials. Place the environment file at ~/garden-tile/shared/.env.production and the certificate files at ~/garden-tile/shared/tls/fullchain.pem and ~/garden-tile/shared/tls/privkey.pem. Use Linux line endings and the generated PUBLIC_HOST format. Keep database backups and verify restore procedures.
3. Configure the GitHub environment named **production**. Limit deployments to main and configure required reviewers where available. A manual run is the deployment trigger. A separate reviewer approval depends on the repository environment settings. Protect main and review workflow changes.
4. Add the following environment secrets. Keep deployment credentials out of repository-wide secrets.

| Secret | Value |
|---|---|
| DEPLOY_HOST | Server DNS name or IPv4 address on SSH port 22 |
| DEPLOY_USER | Linux deployment account |
| DEPLOY_KEY | Dedicated private SSH key for the deployment account |
| DEPLOY_KNOWN_HOSTS | Matching SSH known_hosts entry verified independently with the server administrator |

## Deploy and recover

Select **Run workflow** on main and enable **Deploy the tested main revision to production**. Without that opt-in the job ends after verification and packaging. The deployment job sends the same Git revision over SSH, builds release-specific application images on the host and reuses the garden-tile-production volumes. It does not publish images to a registry. The build resolves dependencies again, so a release is identified by its source revision rather than a prebuilt image digest.

The [deployment script](../infra/deploy.sh) waits for Compose readiness, checks HTTPS locally using the configured hostname and runs Django deployment checks. It advances ~/garden-tile/current only after success. It attempts to restore the previous managed application release on a failed rollout and reports the job as failed. The first deployment has no automatic fallback. Database migrations, external data and base service images are not rolled back. Use backward-compatible migrations, keep the previous release directory and images, and back up data before deployment.

The [offline test](../tests/deploy.sh) checks success and a simulated HTTPS failure without contacting a server. A real deployment still requires an external HTTPS check and verification of the application after release.
