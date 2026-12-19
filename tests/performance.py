"""python tests/performance.py [--stats] [--market-events] from repo root. Creates 5 local test accounts."""
import json
import math
import re
import secrets
import subprocess
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import build_opener, HTTPCookieProcessor, Request

BASE = 'http://127.0.0.1:8080/api/core/'
ROUTES = {'garden/':'plants', 'community/':'groups', 'posts/?tab=home':'posts',
          'market/':'items', 'events/':'events', 'location/':'area',
          'recommendations/':'suggestions'}


if '--market-events' in sys.argv:
    ROUTES = {k: ROUTES[k] for k in ('market/', 'events/')}


class Client:
    def __init__(self):
        self.http = build_opener(HTTPCookieProcessor())
        self.csrf = ''
        self.csrf = self.call('auth/session/')['csrf']
        session = self.call('auth/register/', dict(kind='personal', name='Performance test',
            email='perf-'+secrets.token_hex(8)+'@example.com', password=secrets.token_urlsafe(24)))
        self.csrf = session['csrf']
        self.profile = session['active']

    def call(self, path, fields=None, base=BASE):
        data = urlencode(fields).encode() if fields else None
        req = Request(base+path, data=data, headers={'X-CSRFToken':self.csrf})
        with self.http.open(req, timeout=20) as response:
            return json.load(response)

    def recommend(self, base=BASE):
        return self.call('recommendations/', dict(profile=self.profile, space='Balcony',
                         light='sun', climate='warm'), base)

    def exercise(self, offset):
        paths = list(ROUTES)
        rows = []
        for path in (paths[offset:]+paths[:offset])*3:
            start = time.perf_counter()
            status = 'ok'
            try:
                data = self.recommend() if path=='recommendations/' else self.call(path)
                if ROUTES[path] not in data or ('suggestions' in data and not data['suggestions']):
                    status = 'bad response'
            except HTTPError as exc:
                status = str(exc.code)
            except Exception as exc:
                status = type(exc).__name__
            rows.append((path, round((time.perf_counter()-start)*1000), status))
            time.sleep(0.15)
        return rows


def summary(rows):
    times = sorted(ms for _,ms,_ in rows)
    return dict(requests=len(times), median_ms=times[(len(times)-1)//2],
                p95_ms=times[math.ceil(len(times)*.95)-1], max_ms=max(times),
                outcomes=dict(Counter(status for _,_,status in rows)))


def stats():
    lines = subprocess.check_output(['docker','compose','stats','--no-stream','--format',
                                     '{{.Name}} {{.CPUPerc}} {{.MemUsage}}'], text=True, timeout=60)
    cpu, mem = {}, 0
    for line in lines.splitlines():
        name, percent, used, *_ = line.split()
        cpu[name] = float(percent.strip('%'))
        n, unit = re.fullmatch(r'([0-9.]+)([A-Za-z]+)',used).groups()
        mem += float(n)*dict(B=2**-20,KiB=1/1024,MiB=1,GiB=1024)[unit]
    return dict(cpu_percent=round(sum(cpu.values()),1), memory_MiB=round(mem,1),
                busiest=max(cpu,key=cpu.get), containers=len(cpu))


def main():
    clients = []
    failed = False
    try:
        for _ in range(5):
            clients.append(Client())
        with ThreadPoolExecutor(max_workers=6) as pool:
            for count in (1,3,5):
                start = time.perf_counter()
                jobs = [pool.submit(c.exercise,i) for i,c in enumerate(clients[:count])]
                sample = pool.submit(stats) if '--stats' in sys.argv else None
                rows = [row for job in jobs for row in job.result()]
                elapsed = time.perf_counter()-start
                failed |= any(r[2]!='ok' for r in rows)
                result = dict(users=count, seconds=round(elapsed,2), rps=round(len(rows)/elapsed,2),
                              **summary(rows))
                if sample:
                    result['snapshot'] = sample.result()
                result['routes'] = {path:summary([r for r in rows if r[0]==path]) for path in ROUTES}
                print(json.dumps(result),flush=True)
                if failed:
                    break
    finally:
        for client in clients:
            client.call('auth/logout/',dict(profile=client.profile))
    if failed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()

