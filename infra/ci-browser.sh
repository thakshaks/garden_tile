set -euo pipefail
for suite in e2e community-e2e marketplace-e2e events-e2e garden-e2e location-e2e dashboard-e2e; do
  echo "::group::$suite"
  node "tests/$suite.cjs"
  echo "::endgroup::"
done

# Only the model transport is simulated. The fixture cannot use a real API key.
vision=$(docker compose run -d --rm --no-deps --name gt-vision-e2e \
  -e OPENAI_API_KEY=offline -e DOCTOR_MODEL=offline-fixture \
  -v "$PWD/tests/doctor_fixture.py:/app/doctor_fixture.py:ro" plant-doctor python doctor_fixture.py)
trap 'docker stop "${core:-}" "$vision" >/dev/null || true' EXIT
core=$(docker compose run -d --rm --no-deps --name gt-core-e2e \
  -e PLANT_DOCTOR_URL=http://gt-vision-e2e:8000 -p 127.0.0.1:18081:8000 \
  core uvicorn config.asgi:application --host 0.0.0.0)
for id in "$vision" "$core"; do
  for attempt in {1..30}; do
    if [[ $(docker inspect --format '{{.State.Health.Status}}' "$id") == healthy ]]; then break; fi
    sleep 2
  done
  [[ $(docker inspect --format '{{.State.Health.Status}}' "$id") == healthy ]]
done
node tests/doctor-e2e.cjs
