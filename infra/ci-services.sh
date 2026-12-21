set -euo pipefail
python tests/smoke.py
for service in core feed marketplace events; do
  echo "::group::$service"
  docker compose exec -T "$service" python manage.py test domain --settings=config.test_settings
  docker compose exec -T "$service" python manage.py makemigrations --check --dry-run --settings=config.test_settings
  echo "::endgroup::"
done
docker compose exec -T location python manage.py shell < tests/location_check.py
docker compose exec -T recommendations python -m unittest test_engine
docker compose exec -T plant-doctor python -m unittest test_vision
