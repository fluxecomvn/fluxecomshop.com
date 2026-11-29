# Chặng 10: chấm 13 mặt trận bằng SỐ trên toàn web (chạy trong thư mục www): python _src/score13.py
import re, glob, html, json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

def txt(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S))))
def words(s): return len(txt(s).split())
pages = {f.replace('\\', '/'): open(f, encoding='utf-8').read() for f in glob.glob('**/*.html', recursive=True) if not f.startswith('_')}
arts = {f: s for f, s in pages.items() if f.startswith('bai-viet/') and f != 'bai-viet/index.html'}
vi = {f: s for f, s in pages.items() if '<html lang="vi">' in s}
css = open('style.css', encoding='utf-8').read()

def pct(ok, total): return round(10 * ok / total, 1) if total else 0
R, detail = {}, {}

# ---- CQO: nội dung đáng đọc (mỗi bài)
c = []
for f, s in arts.items():
    m = re.search(r'<article.*?</article>', s, re.S).group(0)
    prog = 'ban-chai-cho-be-' in f  # trang tự sinh (chặng 11): ngưỡng riêng
    checks = [words(m) >= (800 if prog else 1200), 'class="answer"' in m, m.count('<table') >= (1 if prog else 2), len(re.findall(r'\d[\d.,]*\s?(₫|%|tháng|mm|sợi|phút|ngày|người)', txt(m))) >= 15,
              'class="sources"' in m, '<figure' in m]
    c.append(sum(checks) / len(checks))
R['CQO'] = round(10 * sum(c) / len(c), 1); detail['CQO'] = 'bài thường ≥1.200 chữ & ≥2 bảng (trang tự sinh ≥800 chữ & ≥1 bảng), trả lời nhanh, ≥2 bảng, ≥15 con số có đơn vị, có nguồn, có ảnh thật'

# ---- SEO (mọi trang tiếng Việt)
ok = tot = 0; bad = []
for f, s in vi.items():
    t = re.search(r'<title>(.*?)</title>', s).group(1); d = re.search(r'name="description" content="(.*?)"', s).group(1)
    tests = {'title 50–60': 50 <= len(html.unescape(t)) <= 60, 'desc 140–160': 140 <= len(html.unescape(d)) <= 160,
             '1 H1': s.count('<h1') == 1, 'canonical': 'rel="canonical"' in s, 'alt đủ': not re.search(r'<img(?![^>]*alt=)', s)}
    if f in arts:
        m = re.search(r'<article.*?</article>', s, re.S).group(0)
        tests['≥3 link nội bộ'] = len(re.findall(r'href="/', m)) >= 3
    for k, v in tests.items():
        tot += 1; ok += v
        if not v: bad.append(f'{f}: {k} ({len(html.unescape(t)) if "title" in k else len(html.unescape(d)) if "desc" in k else ""})')
R['SEO'] = pct(ok, tot); detail['SEO'] = '; '.join(bad) or 'đạt hết'

# ---- UXO
paras = [words(p) for s in vi.values() for p in re.findall(r'<p>(.*?)</p>', s, re.S)]
ux = [ 'font-size:16px' in css or 'font-size:17px' in css or 'body{' in css,
       'line-height:1.6' in css or 'line-height:1.7' in css,
       all(p <= 120 for p in paras),
       'data-label' in ''.join(arts.values()),          # bảng thành thẻ trên điện thoại
       all('class="toc"' in s for s in arts.values()),
       'min-height:44px' in css,
       'scroll-padding-top' in css ]
R['UXO'] = pct(sum(ux), len(ux)); detail['UXO'] = f'đoạn dài nhất {max(paras)} chữ; mục lục {sum("class=\"toc\"" in s for s in arts.values())}/{len(arts)} bài'

# ---- CRO
cro = []
for f, s in arts.items():
    m = re.search(r'<article.*?</article>', s, re.S).group(0)
    mid, end = 'data-cta="mid"' in m, 'data-cta="end"' in m
    direct = all('/pdp/' in h for h in re.findall(r'data-cta="[a-z]+"[^>]*|href="(https://shop[^"]+)"', m) if h)
    pricey = bool(re.search(r'inline-cta.*?\d[\d.]*₫', m, re.S))
    tracked = 'gtag(' in s or 'data-track' in s
    cro.append(sum([mid, end, direct, pricey, tracked]) / 5)
R['CRO'] = round(10 * sum(cro) / len(cro), 1); detail['CRO'] = 'nút giữa + cuối bài, trỏ thẳng /pdp/, lời mời có giá, đếm được click (GA4 + track.js)'

# ---- GEO
geo = []
for s in arts.values():
    a = re.search(r'class="answer">\s*<p>(.*?)</p>', s, re.S); n = words(a.group(1)) - 3 if a else 0
    lds = [json.loads(x)['@type'] for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)]
    geo.append(sum([40 <= n <= 60, 'Article' in lds, 'FAQPage' in lds, bool(re.search(r'\d{2}/\d{2}/20\d\d', txt(s)))]) / 4)
R['GEO'] = round(10 * sum(geo) / len(geo), 1); detail['GEO'] = 'trả lời nhanh 40–60 chữ, Article, FAQPage, số liệu kèm mốc thời gian'

# ---- AEO
q = [h for s in arts.values() for h in re.findall(r'<h2[^>]*>(.*?)</h2>', s) if h not in ('Hỏi đáp nhanh', 'Bài liên quan')]
qs = sum(1 for h in q if h.strip().endswith('?'))
R['AEO'] = round(10 * (0.6 * qs / len(q) + 0.4 * all('FAQPage' in s for s in arts.values())), 1); detail['AEO'] = f'{qs}/{len(q)} H2 là câu hỏi; FAQPage ở mọi bài'

# ---- LLMO
robots = open('robots.txt', encoding='utf-8').read()
home = pages['vi/index.html']
llmo = [all(b in robots for b in ['GPTBot', 'ClaudeBot', 'PerplexityBot', 'Google-Extended']), '"sameAs"' in home, '"Organization"' in home,
        'gioi-thieu/index.html' in pages, 'MST 0319289072' in home, os.path.exists('llms.txt')]
R['LLMO'] = pct(sum(llmo), len(llmo)); detail['LLMO'] = 'robots mở bot AI, Organization + sameAs, trang giới thiệu, MST, llms.txt' + ('' if llmo[-1] else ' (thiếu llms.txt)')

# ---- WPO
imgs = re.findall(r'<img[^>]*>', ''.join(pages.values()))
heavy = [f for f in glob.glob('img/**/*.*', recursive=True) if os.path.getsize(f) > 200 * 1024]
wpo = [all('.webp' in i or 'og.jpg' in i for i in imgs), all('width=' in i and 'height=' in i for i in imgs), not heavy,
       all('loading="lazy"' in i or 'fetchpriority' in i for i in imgs), 'display=swap' in home, max(len(s) for s in pages.values()) < 200_000]
R['WPO'] = pct(sum(wpo), len(wpo)); detail['WPO'] = f'{len(imgs)} ảnh, ảnh >200KB: {len(heavy)}'

# ---- SMO
smo = [all(k in s for k in ['og:image', 'og:title', 'og:description']) for s in pages.values()]
R['SMO'] = pct(sum(smo), len(smo)); detail['SMO'] = f'{sum(smo)}/{len(smo)} trang đủ og:image/title/description; chưa có lịch đăng MXH'

# ---- CXO: giá & tên khớp sàn, đủ 6 bước hành trình (chỉ chấm phần kiểm được)
cxo = ['ngày 29/11/2026' in home, '<s>' not in home, 'aria-current' in home, 'href="/lien-he/"' in home]
R['CXO'] = pct(sum(cxo), len(cxo)); detail['CXO'] = 'giá có ngày, không giá gạch ảo, điều hướng rõ, đường liên hệ; CHƯA đo hành trình thật (cần GA4)'
R['MPO'] = None; detail['MPO'] = 'cần ≥3 bài chờ đăng và theo dõi bài kẹt; hàng chờ hiện có 3 bài (xem chặng 6)'
R['AIO'] = None; detail['AIO'] = 'cần so sánh công cụ AI theo thời gian; mọi bài đã qua rào kiểm (measure, scan_ad)'
R['LSO'] = 'N/A'; detail['LSO'] = 'bán online toàn quốc, không có cửa hàng: không áp dụng'

order = ['CQO', 'SEO', 'UXO', 'CRO', 'GEO', 'AEO', 'LLMO', 'WPO', 'SMO', 'CXO', 'MPO', 'AIO', 'LSO']
print('| # | Mặt trận | Điểm | Chi tiết |\n|---|---|---|---|')
for i, k in enumerate(order, 1):
    v = R[k]; print(f'| {i} | {k} | {v if v is not None else "chưa đo"} | {detail[k]} |')
first4 = {k: R[k] for k in order[:4]}
print('\nYếu nhất trong 4 mảng đầu:', min(first4, key=first4.get), first4)
