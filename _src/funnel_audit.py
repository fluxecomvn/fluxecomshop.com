# Chặng 17: rà phễu sang sàn – mỗi trang có nút ở vị trí nào, trỏ tới sản phẩm nào. Chạy trong www: python _src/funnel_audit.py
import re, glob, os, sys
sys.stdout.reconfigure(encoding='utf-8')
P = {'1737702762229434241': 'combo-tiet-kiem', '1733055366332385153': 'set5', '1737541442471757697': 'kids',
     '1423942388': 'shopee-shop', 'tokyo.elite.hn': 'tiktok-profile'}
SKIP = ('_src', 'qr', 'tt', 'live', 'zalo', 'fb', 'mail', 'be')
missing = []
for f in sorted(glob.glob('**/index.html', recursive=True)):
    f2 = f.replace(os.sep, '/')
    if f2.split('/')[0] in SKIP: continue
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<main.*?</main>', s, re.S)
    m = m.group(0) if m else s
    hits = []
    for tag in re.findall(r'<a [^>]*href="https://(?:shop\.tiktok|shopee|www\.tiktok)[^"]+"[^>]*>', m):
        pos = re.search(r'data-cta="([^"]+)"', tag)
        prod = next((v for k, v in P.items() if k in tag), '?')
        hits.append(f"{pos.group(1) if pos else '—'}:{prod}")
    positions = {h.split(':')[0] for h in hits}
    if f2.startswith('bai-viet/') and f2 != 'bai-viet/index.html' and not {'top', 'mid', 'end'} <= positions:
        missing.append((f2, sorted({'top', 'mid', 'end'} - positions)))
    print(f2, '|', ', '.join(hits) or 'KHÔNG CÓ NÚT SANG SÀN')
print('\nBài thiếu vị trí đầu/giữa/cuối:', missing or 'không')
