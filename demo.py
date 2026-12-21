"""Start an independent, local-only judge demo. Requires Python 3 and Docker Compose."""
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
COMPOSE = ["docker", "compose", "-p", "garden-tile-demo", "-f", "compose.yaml"]


def compose(*args, **kwargs):
    subprocess.run(COMPOSE + list(args), cwd=ROOT, check=True,
                   env=dict(os.environ, GARDEN_PORT="8081", OPENAI_API_KEY=""), **kwargs)


def main():
    if sys.argv[1:] == ["stop"]:
        compose("down")
        return
    if sys.argv[1:]:
        sys.exit("Usage: python demo.py [stop]")
    compose("up", "--wait")
    compose("exec", "-T", "core", "python", "manage.py", "shell",
            input=(ROOT / "infra/seed_demo.py").read_bytes())
    print("Open http://127.0.0.1:8081/login")
    print("Gardener: demo@example.com   Password: Balcony!2026")
    print("Use nursery@example.com or events@example.com in the business or organisation portal.")


if __name__ == "__main__":
    main()
