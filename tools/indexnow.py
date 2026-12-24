#!/usr/bin/env python3
"""Tells Bing, Yandex, Naver, Seznam and Yep which pages changed (https://www.indexnow.org).

Runs from .github/workflows/indexnow.yml after a change to docs/ reaches main. It waits until
the new sitemap is live, then submits the pages whose lastmod is the newest date in it."""
import json, os, re, sys, time, urllib.error, urllib.request
from seo import INDEXNOW_KEY, SITE, DOCS

local = open(os.path.join(DOCS, 'sitemap.xml'), encoding='utf-8').read()


def fetch(url, data=None):
    req = urllib.request.Request(url, data, {'User-Agent': 'sithara-properties-indexnow/1.0', 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-cache'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read().decode('utf-8', 'replace')


def live():
    try:
        return (fetch('%s/sitemap.xml?t=%d' % (SITE, time.time()))[1].strip() == local.strip()
                and fetch('%s/%s.txt?t=%d' % (SITE, INDEXNOW_KEY, time.time()))[1].strip() == INDEXNOW_KEY)
    except OSError as e:
        print('Not live yet:', e)
        return False


for _ in range(30):
    if live():
        break
    time.sleep(20)
else:
    print('::warning::The new sitemap was not live after 10 minutes, so nothing was submitted.')
    sys.exit(0)

pages = re.findall(r'<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>', local)
newest = max(d for _, d in pages)
urls = [u for u, d in pages if d == newest]
body = json.dumps({'host': SITE.split('//')[1], 'key': INDEXNOW_KEY, 'keyLocation': '%s/%s.txt' % (SITE, INDEXNOW_KEY), 'urlList': urls}).encode()
try:
    print('IndexNow answered', fetch('https://api.indexnow.org/indexnow', body)[0], 'for', len(urls), 'pages:', *urls, sep='\n  ')
except urllib.error.HTTPError as e:
    print('::warning::IndexNow answered %d: %s' % (e.code, e.read(300).decode('utf-8', 'replace')))
except OSError as e:
    print('::warning::IndexNow could not be reached: %s' % e)
