"""From repo root: python tests/recovery.py. Only disposable containers are stopped."""
import json
import secrets
import subprocess
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request
from performance import Client, BASE

tag = 'gt-check-'+secrets.token_hex(5)
containers = []


def docker(*args):
    return subprocess.check_output(['docker', *args], text=True, timeout=90).strip()


def start(name, *args):
    ident = docker('compose','run','--no-deps','-d','--name',name,*args)
    containers.append(ident)
    return ident


def wait(check):
    deadline = time.monotonic()+65
    while True:
        try:
            if check():
                return
        except (URLError, ConnectionError, TimeoutError):
            pass
        if time.monotonic() >= deadline:
            raise TimeoutError('Service did not recover')
        time.sleep(.5)


def main():
    rec = start(tag, 'recommendations')
    core = start(tag+'-core', '-p','127.0.0.1::8000','-e',
                 'RECOMMENDATIONS_URL=http://'+tag+':8000','core','uvicorn',
                 'config.asgi:application','--host','0.0.0.0')
    binding = docker('port',core,'8000/tcp')
    assert binding.startswith('127.0.0.1:')
    base = 'http://'+binding+'/'
    user = Client()
    try:
        # Mirror the gateway's /api/core/ prefix removal for this test session only.
        request = Request(BASE)
        for handler in user.http.handlers:
            if hasattr(handler,'cookiejar'):
                handler.cookiejar.add_cookie_header(request)
        user.http.addheaders = [('Cookie',request.get_header('Cookie'))]
        def ready():
            return user.recommend(base)['suggestions']
        wait(ready)
        print('Baseline OK',flush=True)
        docker('stop','-t','5',rec)
        try:
            user.recommend(base)
        except HTTPError as exc:
            assert exc.code==503 and 'unavailable' in json.load(exc)['error']
        else:
            raise AssertionError('Expected unavailable response')
        assert 'plants' in user.call('garden/',base=base)
        assert user.recommend()['suggestions']
        print('Expected 503, garden and normal stack OK',flush=True)
        then = time.monotonic()
        docker('start',rec)
        wait(ready)
        print('Recovery after manual start (s):',round(time.monotonic()-then,2))
        # One-off Compose containers can omit service restart policies.
        services = json.loads(docker('compose', 'config', '--format', 'json'))['services']
        assert all(s.get('restart') == 'unless-stopped' for s in services.values())
        docker('update', '--restart', services['recommendations']['restart'], rec)
        time.sleep(11)
        def restarts():
            return int(docker('inspect', '--format', '{{.RestartCount}}', rec))
        before = restarts()
        then = time.monotonic()
        # End only the disposable server process, without a Docker stop request.
        docker('exec', rec, 'sh', '-c', 'kill -TERM 1')
        wait(lambda: restarts() > before)
        wait(ready)
        print('Automatic restart to successful suggestion (s):',round(time.monotonic()-then,2))
        assert restarts() == before + 1
    finally:
        user.http.addheaders = []
        user.call('auth/logout/',dict(profile=user.profile))


if __name__=='__main__':
    try:
        main()
    finally:
        if containers:
            docker('rm','-f',*reversed(containers))

