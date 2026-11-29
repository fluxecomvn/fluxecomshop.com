# Chặng 9: bò toàn web từ / và /vi/, tìm trang mồ côi, link chết nội bộ & ngoài, đếm link giữa các bài.
# python gen/crawl.py [base]   (mặc định http://localhost:8534)
import re, sys, urllib.request, urllib.parse, collections, ssl
sys.stdout.reconfigure(encoding='utf-8')
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8534').rstrip('/')
UA = {'User-Agent': 'Mozilla/5.0 (link-check)'}
ctx = ssl.create_default_context()

def get(url, method='GET'):
    req = urllib.request.Request(url, headers=UA, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
            return r.status, (r.read().decode('utf-8', 'ignore') if method == 'GET' else '')
    except urllib.error.HTTPError as e:
        return e.code, ''
    except Exception as e:
        return str(e)[:40], ''

seen, queue, inbound, external, dead = set(), ['/', '/vi/'], collections.defaultdict(set), collections.defaultdict(set), []
art_links = {}
while queue:
    p = queue.pop(0)
    if p in seen: continue
    seen.add(p)
    st, body = get(BASE + p)
    if st != 200:
        dead.append((p, st)); continue
    main = re.search(r'<article.*?</article>', body, re.S)
    for href in re.findall(r'href="([^"#]+)', body):
        if href.startswith(('mailto:', 'tel:')): continue
        u = urllib.parse.urljoin(p, href)
        if u.startswith('http'):
            if 'fluxecomshop.com' in u: u = urllib.parse.urlparse(u).path or '/'
            else: external[u].add(p); continue
        if re.search(r'\.(css|ico|png|jpg|webp|xml|txt)$', u): continue
        if u != p: inbound[u].add(p)
        if u not in seen: queue.append(u)
    if p.startswith('/bai-viet/') and p != '/bai-viet/' and main:
        others = {h for h in re.findall(r'href="(/bai-viet/[^"#]+/)"', main.group(0)) if h != p}
        art_links[p] = sorted(others)

sm = re.findall(r'<loc>https://www\.fluxecomshop\.com([^<]+)</loc>', get(BASE + '/sitemap.xml')[1])
print('Trang bò được:', len(seen), '| trong sitemap:', len(sm))
print('Trang trong sitemap mà KHÔNG trang nào trỏ tới (mồ côi):', [u for u in sm if not inbound.get(u)] or 'không có')
print('Trang trong sitemap nhưng bò không tới:', [u for u in sm if u not in seen] or 'không có')
print('Link nội bộ chết:', dead or 'không có')
print('\nLink sang bài khác trong thân bài:')
for a, l in art_links.items(): print(f'  {a}: {len(l)} -> {l}')
print(f'\nKiểm {len(external)} link ngoài…')
bad = []
for u, src in sorted(external.items()):
    st, _ = get(u, 'HEAD')
    if st in (405, 403, 400) or not isinstance(st, int): st, _ = get(u)
    ok = isinstance(st, int) and st < 400
    if not ok: bad.append((u, st, sorted(src)[:2]))
print('Link ngoài lỗi:', bad or 'không có')
