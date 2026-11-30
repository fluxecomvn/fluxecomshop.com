# Chặng 12: tối ưu tốc độ. Chạy sau build_vi.py (seo_files.py gọi lại phần xử lý trang).
import os, re, glob
D = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(D, '..', 'www')
GA = 'G-PC4XK7FWTZ'
OLD_GA = re.compile(r'<script async src="https://www\.googletagmanager\.com/gtag/js\?id=' + GA + r'"></script>\s*<script>.*?</script>\s*', re.S)
# GA4 nạp SAU khi trang tải xong (không chặn hiển thị); gtag/dataLayer có sẵn ngay để track.js ghi sự kiện.
NEW_GA = ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());"
          f"gtag('config','{GA}',{{allow_google_signals:false,allow_ad_personalization_signals:false}});"
          "addEventListener('load',function(){setTimeout(function(){var s=document.createElement('script');s.async=1;"
          f"s.src='https://www.googletagmanager.com/gtag/js?id={GA}';document.head.appendChild(s)}},1500)}});</script>\n")
FONT_LINKS = re.compile(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*|<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\s*|<link href="https://fonts\.googleapis\.com/css2[^"]*" rel="stylesheet">\s*')
PRELOAD = ('<link rel="preload" href="/fonts/bevietnampro-400-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
           '<link rel="preload" href="/fonts/bevietnampro-400-vietnamese.woff2" as="font" type="font/woff2" crossorigin>\n')

def process_pages():
    import hashlib
    v = hashlib.md5(open(os.path.join(W, 'style.css'), 'rb').read()).hexdigest()[:8]
    vj = hashlib.md5(open(os.path.join(W, 'track.js'), 'rb').read()).hexdigest()[:8]
    n = 0
    for f in glob.glob(os.path.join(W, '**', '*.html'), recursive=True):
        if os.sep + '_src' + os.sep in f: continue
        s = open(f, encoding='utf-8').read(); o = s
        s = FONT_LINKS.sub('', s)
        if 'bevietnampro-400-latin.woff2' not in s:
            s = re.sub(r'(<link rel="stylesheet" href="/?style\.css">)', PRELOAD + r'\1', s, count=1)
        s = OLD_GA.sub('', s)
        if "s.src='https://www.googletagmanager.com" not in s:
            s = s.replace('</head>', NEW_GA + '</head>', 1)
        s = re.sub(r'href="(/?)style\.css(\?v=[0-9a-f]+)?"', lambda m: f'href="{m.group(1)}style.css?v={v}"', s)
        s = re.sub(r'src="/track\.js(\?v=[0-9a-f]+)?"', f'src="/track.js?v={vj}"', s)
        if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
    return n

def process_css():
    p = os.path.join(W, 'style.css'); s = open(p, encoding='utf-8').read()
    if '@font-face' not in s:
        s = open(os.path.join(W, 'fonts', 'fonts.css'), encoding='utf-8').read() + s
    s = s.replace('--accent:#e63a24', '--accent:#c8321d')  # tương phản ≥4,5:1 trên mọi nền (WCAG AA)
    if '.crumbs a{color:var(--muted);text-decoration:none;display:inline-block;padding:8px 0}' in s:
        s = s.replace('.crumbs a{color:var(--muted);text-decoration:none;display:inline-block;padding:8px 0}',
                      '.crumbs a{color:var(--muted);text-decoration:none;display:inline-block;padding:10px 4px;min-height:44px;line-height:24px}')
    open(p, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    process_css()
    # sửa nguồn để các lần build sau không gắn lại Google Fonts / GA kiểu cũ
    a = os.path.join(D, 'add_ga4.py'); t = open(a, encoding='utf-8').read()
    if 'speed' not in t:
        t = t.replace("def inject_all():", "def inject_all():\n    from speed import process_pages\n    return process_pages()\n\ndef _old_inject_all():", 1)
        open(a, 'w', encoding='utf-8').write(t)
    # ảnh bé: nhẹ hơn
    from PIL import Image
    k = os.path.join(W, 'img', 'kids.webp'); im = Image.open(k).convert('RGB')
    if im.width > 600: im = im.resize((600, round(im.height * 600 / im.width)), Image.LANCZOS)
    im.save(k, 'WEBP', quality=62, method=6); print('kids.webp', os.path.getsize(k) // 1024, 'KB')
    print('pages processed', process_pages())
