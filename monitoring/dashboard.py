"""Local developer console. Run python monitoring/dashboard.py from the repository."""
from collections import Counter, deque
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import subprocess
import sys
import threading
import time
import webbrowser

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SQL = (HERE/'overview.sql').read_text(encoding='utf-8-sig')
PORT = int(os.getenv('GARDEN_MONITOR_PORT', '8091'))
KEY = secrets.token_urlsafe(32)
refresh = threading.Event()
snapshot = None
history = deque(maxlen=60)


def compose(*args, stdin=None):
    return subprocess.run(['docker', 'compose', *args], cwd=ROOT, input=stdin, text=True,
                          encoding='utf-8', errors='replace', capture_output=True,
                          timeout=35, check=True).stdout


def memory(value):
    match = re.fullmatch(r'([\d.]+)([KMGT]?i?B)', value)
    if not match:
        return None
    return round(float(match[1]) * 1024**('BKMGT'.index(match[2][0])-2), 1)


def resources():
    out = compose('stats','--no-stream','--format','{{.Name}} {{.CPUPerc}} {{.MemUsage}}')
    result = {}
    for row in out.splitlines():
        name, cpu, used, _, limit = row.split()
        if limit != '0B':
            result[name] = dict(cpu=float(cpu.rstrip('%')), ram=memory(used), limit=memory(limit))
    return result


def traffic():
    lines = compose('logs','--no-color','--no-log-prefix','--since','15m','--tail','5000','gateway')
    counts = Counter()
    for code in re.findall(r' HTTP/[\d.]+" (\d{3}) ', lines):
        counts[code[0]+'xx'] += 1
    return dict(total=sum(counts.values()), client=counts['4xx'], server=counts['5xx'])


def ai():
    logs = compose('logs','--no-color','--no-log-prefix','--since','15m','--tail','5000','plant-doctor')
    calls = re.findall(r'"POST /analyse/ HTTP/[\d.]+" (\d{3})', logs)
    tokens = re.findall(r'garden_tokens input=(\d+) output=(\d+)', logs)
    inputs = sum(int(a) for a,b in tokens)
    outputs = sum(int(b) for a,b in tokens)
    cost = None
    if tokens and all(os.getenv(k) for k in ('INPUT_USD_PER_M','OUTPUT_USD_PER_M')):
        cost = round((inputs*float(os.environ['INPUT_USD_PER_M']) +
                      outputs*float(os.environ['OUTPUT_USD_PER_M']))/1e6, 6)
    return {'calls':len(calls),'failures':sum(c[0]!='2' for c in calls),
            'input tokens':inputs if tokens else None,'output tokens':outputs if tokens else None,
            'estimated USD':cost}


def database():
    start = time.monotonic()
    data = json.loads(compose('exec','-T','postgres','psql','-U','postgres','-d','garden',
                              '-XqAt','-v','ON_ERROR_STOP=1',stdin=SQL))
    data['probe ms'] = round((time.monotonic()-start)*1000)
    return data


def inventory():
    names = sorted(compose('config','--services').split())
    raw = compose('ps','--all','--format','json').strip()
    rows = json.loads(raw) if raw.startswith('[') else [json.loads(s) for s in raw.splitlines()]
    rows = {r['Service']:r for r in rows}
    items = []
    for name in names:
        row = rows.get(name,{})
        state = row.get('State','missing')
        if state == 'running':
            state = row.get('Health') or state
        items.append(dict(name=name, container=row.get('Name'), state=state,
                          uptime=row.get('RunningFor') if state in ('running','healthy') else None,
                          status=row.get('Status','')))
    return items


def collect():
    alerts = []
    data = {}
    with ThreadPoolExecutor(5) as pool:
        jobs = {key:pool.submit(fn) for key,fn in (
            ('services', inventory),('stats', resources),('traffic',traffic),('ai',ai),('db',database))}
        for key,job in jobs.items():
            try:
                data[key] = job.result()
            except (OSError, subprocess.SubprocessError, ValueError, KeyError):
                alerts.append(key.capitalize()+' unavailable')
    stats = data.pop('stats',{})
    items = data.get('services',[])
    for item in items:
        item.update(stats.get(item.pop('container'),{}))
        if item['state'] not in ('running','healthy'):
            alerts.append(item['name']+' is '+item['state'])
    used = [i for i in items if i.get('ram') is not None]
    cpu = round(sum(i['cpu'] for i in used),1) if used else None
    ram = round(sum(i['ram'] for i in used),1) if used else None
    limit = max((i['limit'] or 0 for i in used),default=0)
    disk = shutil.disk_usage(ROOT)
    disk_pct = round(disk.used/disk.total*100,1)
    if disk_pct >= 85:
        alerts.append('Project drive above 85%')
    if limit and ram >= limit*.85:
        alerts.append('Memory above 85% of Docker limit')
    for item in used:
        if item['cpu'] >= 90:
            alerts.append(item['name']+' using at least 90% of one CPU')
    if data.get('traffic',{}).get('server'):
        alerts.append('Gateway returned server errors')
    if data.get('ai',{}).get('failures'):
        alerts.append('Plant Doctor returned errors')
    now = int(time.time())
    history.append(dict(time=now,cpu=cpu,ram=ram))
    return dict(**data, time=now, history=list(history), alerts=alerts, cpu=cpu, ram=ram,
                limit=limit, disk=disk_pct)


def sampler():
    global snapshot
    while True:
        try:
            snapshot = collect()
        except Exception:
            snapshot = dict(time=int(time.time()),alerts=['Collection failed'],history=[])
        refresh.wait(60)
        refresh.clear()


class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass

    def do_GET(self):
        if self.headers.get('Host') != f'127.0.0.1:{PORT}':
            return self.send_error(403)
        if self.path == '/':
            body = (HERE/'index.html').read_bytes()
            mime = 'text/html; charset=utf-8'
        elif self.path in ('/metrics','/refresh'):
            if not secrets.compare_digest(self.headers.get('Authorization','').encode(),
                                          ('Bearer '+KEY).encode()):
                return self.send_error(403)
            if self.path == '/refresh':
                refresh.set()
            body = json.dumps(snapshot).encode()
            mime = 'application/json'
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type',mime)
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Security-Policy',
                         "default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'")
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1',PORT),Handler) as server:
        url = f'http://127.0.0.1:{PORT}/#{KEY}'
        if '--open' in sys.argv:
            webbrowser.open(url)
        else:
            print('Private dashboard URL:', url, flush=True)
        threading.Thread(target=sampler,daemon=True).start()
        server.serve_forever()
