# Báo IndexNow (Bing, Yandex, Seznam... – Cốc Cốc dùng chỉ mục Bing) mọi URL trong sitemap. python gen/indexnow.py
import json, re, os, urllib.request, sys
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
key = open(os.path.join(D, 'indexnow_key.txt')).read().strip()
urls = re.findall(r'<loc>([^<]+)</loc>', open(os.path.join(D, '..', 'www', 'sitemap.xml'), encoding='utf-8').read())
body = json.dumps({'host': 'www.fluxecomshop.com', 'key': key, 'keyLocation': f'https://www.fluxecomshop.com/{key}.txt', 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={'Content-Type': 'application/json; charset=utf-8'})
try:
    r = urllib.request.urlopen(req, timeout=30); print('IndexNow', r.status, f'{len(urls)} URL')
except urllib.error.HTTPError as e:
    print('IndexNow', e.code, e.read()[:200])
