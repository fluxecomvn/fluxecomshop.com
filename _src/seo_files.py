# Chặng 9: sinh sitemap.xml + robots.txt, gắn hreflang và link "Tiếng Việt" cho trang tiếng Anh.
# Chạy sau build_vi.py:  python gen/seo_files.py
import os, re, glob, datetime
ROOT = os.path.join(os.path.dirname(__file__), '..', 'www')
SITE = 'https://www.fluxecomshop.com'
os.chdir(ROOT)

def url_of(f):
    f = f.replace('\\', '/')
    if f == 'index.html': return '/'
    if f.endswith('/index.html'): return '/' + f[:-len('index.html')]
    return '/' + f

PRIORITY = {'/': '0.6', '/vi/': '1.0', '/bai-viet/': '0.8'}
pages = []
for f in sorted(glob.glob('**/*.html', recursive=True)):
    if f.replace('\\', '/').startswith('_'): continue
    s = open(f, encoding='utf-8').read()
    if 'noindex' in s: continue
    u = url_of(f)
    m = re.search(r'"dateModified": "([0-9-]+)"', s)
    last = m.group(1) if m else datetime.date.today().isoformat()
    pr = PRIORITY.get(u, '0.7' if u.startswith('/bai-viet/') else '0.4')
    pages.append((u, last, pr))

xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u, last, pr in pages:
    xml.append(f'  <url><loc>{SITE}{u}</loc><lastmod>{last}</lastmod><priority>{pr}</priority></url>')
xml.append('</urlset>')
open('sitemap.xml', 'w', encoding='utf-8').write('\n'.join(xml) + '\n')

open('robots.txt', 'w', encoding='utf-8').write(f'''# fluxecomshop.com – mở cho công cụ tìm kiếm và bot AI đọc và trích dẫn nội dung
User-agent: *
Allow: /
Disallow: /_src/

# Bot AI (cho phép đọc để trích dẫn nguồn khi trả lời người dùng)
User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: CCBot
Allow: /

Sitemap: {SITE}/sitemap.xml
''')

# hreflang giữa trang chủ EN và VI
ALT = f'<link rel="alternate" hreflang="en" href="{SITE}/">\n<link rel="alternate" hreflang="vi" href="{SITE}/vi/">\n<link rel="alternate" hreflang="x-default" href="{SITE}/vi/">\n'
for f in ['index.html', 'vi/index.html']:
    s = open(f, encoding='utf-8').read()
    if 'hreflang="vi"' not in s.split('</head>')[0]:
        s = s.replace('<link rel="icon"', ALT + '<link rel="icon"', 1)
        open(f, 'w', encoding='utf-8').write(s)

# Link "Tiếng Việt" ở chân trang các trang tiếng Anh (để /vi/ không mồ côi khi vào từ trang EN)
for f in ['index.html', 'privacy.html', 'returns.html', 'terms.html']:
    s = open(f, encoding='utf-8').read()
    if 'href="/vi/"' not in s:
        s = s.replace('<a href="terms.html">Terms of Service</a>', '<a href="terms.html">Terms of Service</a><a href="/vi/" hreflang="vi" lang="vi">Tiếng Việt</a>', 1)
        open(f, 'w', encoding='utf-8').write(s)

print(f'sitemap: {len(pages)} URL'); [print(' ', u, last, pr) for u, last, pr in pages]

# GA4 trên mọi trang
import sys as _s; _s.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from add_ga4 import inject_all
print('GA4 gắn thêm vào', inject_all(), 'trang')
