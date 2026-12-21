#!/usr/bin/env bash
# Execute from a unique, unpacked release directory on the deployment host.
set -euo pipefail
root="$HOME/garden-tile"
release=$(pwd -P)
id=${PWD##*/}
[[ "$(uname -m)" == x86_64 ]] || { echo 'This project requires an x86-64 host.'; exit 1; }
[[ "$release" == "$root/releases/$id" && "$id" =~ ^[0-9a-f]{40}-[0-9]+-[0-9]+$ ]]
exec 9>"$root/deploy.lock"
flock -n 9 || { echo 'Deployment already running'; exit 1; }
envfile="$root/shared/.env.production"
tls="$root/shared/tls"
test -s "$envfile" && test -s "$tls/fullchain.pem" && test -s "$tls/privkey.pem" || exit 1
host=$(sed -n 's/^PUBLIC_HOST=//p' "$envfile")
[[ "$host" =~ ^[a-z0-9][a-z0-9.-]*$ ]]
ln -s "$tls" infra/tls

# Keep prior image tags intact so a failed rollout can reuse them without rebuilding.
python3 - "$id" <<'PY'
import json, sys
names = 'core feed events marketplace location recommendations plant-doctor worker beat frontend'
with open('images.json', 'x') as target:
    json.dump({'services': {s: {'image': 'garden-tile-release-'+s+':'+sys.argv[1]}
                            for s in names.split()}}, target)
PY

stack() {
  local directory=$1
  shift
  docker compose --project-directory "$directory" -p garden-tile-production \
    --env-file "$envfile" -f "$directory/compose.yaml" -f "$directory/compose.production.yaml" \
    -f "$directory/images.json" "$@"
}
healthy() {
  local path
  for path in /login /api/core/health/; do
    curl --silent --show-error --fail --retry 5 --retry-all-errors --max-time 15 \
      --resolve "$host:443:127.0.0.1" "https://$host$path" > /dev/null || return 1
  done
  stack "$1" exec -T core python manage.py check --deploy --fail-level ERROR
}
activate() {
  stack "$1" up --no-build --wait --wait-timeout 360 || return 1
  healthy "$1"
}

previous=''
if [[ -L "$root/current" ]]; then
  previous=$(readlink -e "$root/current")
  [[ "$previous" == "$root/releases/"* && -f "$previous/images.json" ]]
fi
stack "$release" config --quiet
stack "$release" build
if activate "$release"; then
  ln -s "$release" "$root/.next-$id"
  mv -Tf "$root/.next-$id" "$root/current"
  echo "Verified release $id"
else
  echo 'Health check failed.'
  if [[ -n "$previous" ]]; then
    echo 'Restoring the previous application images. Database migrations are retained.'
    activate "$previous" || { echo 'Rollback failed. Operator intervention required.'; exit 2; }
  else
    echo 'First release has no managed rollback target. Inspect the deployment host.'
  fi
  exit 1
fi
