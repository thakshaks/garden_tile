"""Generate a new production environment without overwriting existing secrets."""
import argparse
import os
from pathlib import Path
import re
import secrets


def create(host, path):
    if len(host) > 253 or '.' not in host or not all(
        re.fullmatch(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?', label)
        for label in host.split('.')
    ):
        raise ValueError("Use a DNS hostname without a protocol, port or path")
    names = ['POSTGRES_PASSWORD', 'REDIS_PASSWORD', 'FEED_KEY', 'EVENTS_KEY',
             'MARKET_KEY', 'LOCATION_KEY', 'DOCTOR_KEY']
    for service in ('CORE', 'FEED', 'MARKETPLACE', 'LOCATION', 'EVENTS'):
        names.extend([service+'_SECRET', service+'_DB_PASSWORD'])
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as output:
        print('PUBLIC_HOST='+host, file=output)
        for name in names:
            print(name+'='+secrets.token_hex(32), file=output)
        print('OPENAI_API_KEY=', file=output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('hostname')
    args = parser.parse_args()
    create(args.hostname.lower(), Path(__file__).resolve().parents[1]/'.env.production')
