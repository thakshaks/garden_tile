"""Run against a disposable local TLS deployment. Creates one test account."""
import json
import secrets
import ssl
import sys
from http.client import HTTPConnection, HTTPSConnection
from http.cookies import SimpleCookie
from urllib.parse import urlencode


def check(certificate):
    host = '127.0.0.1'
    plain = HTTPConnection(host, 18082, timeout=15)
    plain.request('GET', '/login')
    response = plain.getresponse()
    assert response.status == 308 and response.getheader('Location') == 'https://127.0.0.1/login'
    plain.close()
    trust = ssl.create_default_context(cafile=certificate)
    jar = SimpleCookie()
    token = ''

    def call(path, fields=None, expected=200):
        conn = HTTPSConnection(host, 18443, context=trust, timeout=30)
        headers = {'Cookie': '; '.join(k+'='+m.value for k, m in jar.items())}
        if fields:
            headers.update({'Content-Type': 'application/x-www-form-urlencoded',
                            'X-CSRFToken': token, 'Origin': 'https://127.0.0.1:18443'})
        conn.request('POST' if fields else 'GET', path,
                     urlencode(fields) if fields else None, headers)
        r = conn.getresponse()
        content = r.read()
        conn.close()
        assert r.status == expected, (path, r.status)
        assert r.getheader('Strict-Transport-Security')
        assert r.getheader('X-Frame-Options') == 'DENY'
        for key, value in r.getheaders():
            if key.lower() == 'set-cookie':
                jar.load(value)
        if r.getheader('Content-Type','').startswith('application/json'):
            return json.loads(content)
        return content

    assert b'Garden Tile' in call('/login')
    call('/api/plant-doctor/health/', expected=404)
    call('/api/marketplace/health/', expected=404)
    call('/api/core/garden/', expected=401)
    token = call('/api/core/auth/session/')['csrf']
    user = call('/api/core/auth/register/', dict(name='TLS check', kind='personal',
                email=secrets.token_hex(10)+'@example.com', password=secrets.token_urlsafe(24)))
    token = user['csrf']
    for name in ('gt_session', 'csrftoken'):
        cookie = jar[name]
        assert cookie['secure'] and cookie['httponly'] and cookie['samesite'] == 'Lax'
    print('PASS redirect, TLS, response headers, private routes and secure cookies')
    for path, field in [('garden/', 'plants'), ('events/', 'events'), ('market/', 'items'),
                        ('posts/?tab=home', 'posts'), ('location/', 'area'), ('doctor/', 'configured')]:
        assert field in call('/api/core/'+path)
    ideas = call('/api/core/recommendations/', dict(profile=user['active'], space='Indoor'))
    assert ideas['suggestions']
    call('/api/core/auth/logout/', dict(profile=user['active']))
    call('/api/core/garden/', expected=401)
    print('PASS authenticated service reads, recommendations and logout')


if __name__ == '__main__':
    check(sys.argv[1])
