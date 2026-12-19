"""Run with python tests/smoke.py [gateway-url] after Compose startup."""
import json
import sys
from urllib.error import HTTPError
from urllib.request import urlopen

base = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://127.0.0.1:8080"
with urlopen(base, timeout=10) as response:
    assert b"<title>Garden Tile</title>" in response.read()
print("Frontend OK")

for name in ("core", "feed", "location", "marketplace", "events"):
    with urlopen(f"{base}/api/{name}/health/", timeout=10) as response:
        assert json.load(response) == {"service": name, "ready": True}, name
    print(name, "OK")

for name in ("plant-doctor", "recommendations"):
    try:
        urlopen(f"{base}/api/{name}/health/", timeout=10)
    except HTTPError as error:
        if error.code != 404:
            raise
    else:
        raise AssertionError(f"Unexpected public route for {name}")
    print(name, "private route OK")
