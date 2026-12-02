# Generates the Vietnamese pages (Stage 5) into ../www
import json, os
from PIL import Image

ROOT = os.path.join(os.path.dirname(__file__), '..', 'www')
SITE = 'https://www.fluxecomshop.com'
SHOPEE = 'https://shopee.vn/shop/1423942388'
TIKTOK = 'https://www.tiktok.com/@tokyo.elite.hn'

def img(name, alt, lazy=True, cls=''):
    im = Image.open(os.path.join(ROOT, 'img', name))
    c = f' class="{cls}"' if cls else ''
    l = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    base = name.rsplit('.', 1)[0]
    vs = []
    for w in (480, 1600):
        fp = os.path.join(ROOT, 'img', f'{base}-{w}.webp')
        if os.path.exists(fp):
            vs.append((Image.open(fp).width, f'/img/{base}-{w}.webp'))
    ss = ''
    if vs:
        ss = ' srcset="' + ', '.join([f'{u} {w}w' for w, u in vs if w < im.width] + [f'/img/{name} {im.width}w'] + [f'{u} {w}w' for w, u in vs if w > im.width]) + '" sizes="(max-width: 760px) 100vw, 760px"'
    return f'<img src="/img/{name}"{ss} width="{im.width}" height="{im.height}"{l} decoding="async" alt="{alt}"{c}>'

ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "FLUXECOM Corporation",
       "legalName": "CÔNG TY CỔ PHẦN FLUXECOM", "url": SITE + "/", "logo": SITE + "/img/logo.webp",
       "email": "fluxecomvn@fluxecomshop.com", "telephone": "+84935954094", "taxID": "0319289072",
       "address": {"@type": "PostalAddress", "streetAddress": "Số 38, Đường 53, Phường Tân Hưng",
                   "addressLocality": "TP. Hồ Chí Minh", "addressCountry": "VN"},
       "sameAs": [TIKTOK, SHOPEE]}

NAV = [('/vi/', 'Trang chủ'), ('/vi/#san-pham', 'Sản phẩm'), ('/bai-viet/', 'Bài viết'), ('/cong-cu/lich-thay-ban-chai/', 'Công cụ'),
       ('/gioi-thieu/', 'Giới thiệu'), ('/lien-he/', 'Liên hệ')]

def page(path, title, desc, body, schemas=(), active='', og='/img/og.jpg'):
    nav = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    sticky = ('<div class="buybar" role="region" aria-label="Mua nhanh"><a class="btn primary" href="https://shop.tiktok.com/vn/pdp/1737702762229434241" target="_blank" rel="noopener" data-cta="sticky">Mua trên TikTok Shop</a>'
              + '<a class="btn" href="' + SHOPEE + '" target="_blank" rel="noopener" data-cta="sticky">Shopee</a></div>') if (path == '/vi/' or (path.startswith('/bai-viet/') and path != '/bai-viet/')) else ''
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    html = f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#faf9f7">
<meta property="og:type" content="website">
<meta property="og:locale" content="vi_VN">
<meta property="og:site_name" content="TokyoElite · FLUXECOM">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}{og}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{ld}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#noi-dung">Bỏ qua, tới nội dung</a>
<header class="site">
  <div class="wrap">
    <a class="brand" href="/vi/"><span class="dot"></span>TokyoElite</a>
    <nav>{nav}<a class="lang" href="/" hreflang="en">EN</a><a class="nav-cta" href="{SHOPEE}" target="_blank" rel="noopener" data-cta="nav">Mua ngay</a></nav>
  </div>
</header>
<main id="noi-dung">
{body}
</main>
<footer>
  <div class="wrap">
    <div>© 2026 CÔNG TY CỔ PHẦN FLUXECOM · MST 0319289072<br>Giấy CNĐKDN số 0319289072 do Phòng Đăng ký kinh doanh – Sở Tài chính TP. Hồ Chí Minh cấp lần đầu ngày 01/12/2025<br>Số 38, Đường 53, P. Tân Hưng, TP. Hồ Chí Minh · <a href="tel:0935954094">0935 954 094</a> · <a href="mailto:fluxecomvn@fluxecomshop.com">fluxecomvn@fluxecomshop.com</a><br><span class="muted">Ảnh linh vật và một số ảnh minh hoạ trên website được tạo bằng công cụ AI.</span></div>
    <div><a href="/gioi-thieu/">Giới thiệu</a><a href="/lien-he/">Liên hệ</a><a href="/chinh-sach-doi-tra/">Bảo hành &amp; đổi trả</a><a href="/chinh-sach-bao-mat/">Bảo mật</a><a href="/dieu-khoan/">Điều khoản</a><a href="#" onclick="fxCookieSettings();return false">Cài đặt cookie</a></div>
  </div>
</footer>
{sticky}<script src="/track.js" defer></script>
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html)
    print('wrote', out)

# ---------- shared blocks ----------
PRODUCTS = [
    ('pack3_shop.webp', 'Vỉ 3 bàn chải TokyoLife 10.000 sợi lông siêu mềm mịn', 'Bàn chải 10.000 sợi – Pack 3 cây',
     'Đầu chải lớn, 10.000 sợi lông mảnh khoảng 0,1–0,12 mm. Chải êm, phù hợp người có nướu nhạy cảm.',
     ['Trắng', 'Hồng', 'Xanh lá'], '115.000₫', '169.000₫', 'Chọn phân loại "Pack 3 bàn chải"', 'https://shop.tiktok.com/vn/pdp/1737702762229434241', 'Mua trên TikTok Shop'),
    ('mau_hong.webp', 'Vỉ bàn chải TokyoLife 1 cán kèm 5 đầu thay màu hồng pastel', 'Bàn chải 1 cán + 5 đầu thay',
     'Hết hạn dùng thì chỉ thay đầu, giữ lại cán. Tiết kiệm hơn và bớt rác nhựa.',
     ['Hồng', 'Xanh dương', 'Trắng'], '115.000₫', '169.000₫', 'Chọn phân loại theo màu', 'https://shop.tiktok.com/vn/pdp/1733055366332385153', 'Mua trên TikTok Shop'),
    ('combo_tinhte.webp', 'Combo TokyoLife: vỉ 3 bàn chải 10.000 sợi và bộ 1 cán 5 đầu thay màu xanh hoặc hồng', 'Combo 3 cây + bộ 1 cán 5 đầu',
     'Vỉ 3 bàn chải 10.000 sợi kèm 1 bộ 1 cán 5 đầu thay, chọn màu xanh, hồng hoặc trắng. Đủ cho cả nhà.',
     ['Xanh', 'Hồng', 'Trắng'], '171.000₫', '249.000₫', 'Chọn phân loại "Combo 3 + Set 1 thân 5 đầu thay"', 'https://shop.tiktok.com/vn/pdp/1737702762229434241', 'Mua trên TikTok Shop'),
    ('kids.webp', 'Vỉ bàn chải TokyoLife cho bé 2 đến 6 tuổi, ảnh chụp thật', 'Bàn chải cho bé 2–6 tuổi',
     'Đầu nhỏ, lông mềm, cán xoắn vừa tay bé. Bao bì nhiều màu, dễ thương.',
     ['2–6 tuổi', 'Xanh dương', 'Hồng'], '99.000₫', '169.000₫', 'Giá cho 1 cây', 'https://shop.tiktok.com/vn/pdp/1737541442471757697', 'Mua trên TikTok Shop'),
]

AI_IMGS = ('mau_hong.webp', 'mau_xanh.webp', 'mau_trang.webp', 'combo_tinhte.webp')

def product_cards():
    out = []
    for f, alt, name, desc, tags, price, was, old, link, cta in PRODUCTS:
        t = ''.join(f'<span class="tag">{x}</span>' for x in tags)
        p = (f'<div class="price">{price} <s class="was" aria-label="Giá gốc {was}">{was}</s></div>'
             f'<div class="price-note">Giá khuyến mãi trên TikTok Shop, đã gồm VAT · {old}</div>') if price else '<div class="price">Có sẵn tại shop</div>'
        badge = '<span class="ai-badge">Ảnh minh hoạ AI</span>' if f in AI_IMGS else ''
        out.append(f'''<article class="product">
          {badge}{img(f, alt)}
          <div class="body">
            <h3>{name}</h3>
            <p>{desc}</p>
            <div class="tags">{t}</div>
            {p}
            <a class="btn" href="{link}" target="_blank" rel="noopener" data-cta="card">{cta}</a>
          </div>
        </article>''')
    return '\n'.join(out)

TOPICS = [
    ('hieu-san-pham', 'Hiểu về sản phẩm', '10.000 sợi nghĩa là gì, đầu thay có tiết kiệm không, cách nhận hàng chính hãng.'),
    ('chon-ban-chai', 'Chọn bàn chải theo tình trạng răng', 'Răng nhạy cảm, nướu dễ chảy máu, đang niềng răng: nên chọn lông và đầu chải thế nào.'),
    ('thoi-quen', 'Thói quen & bảo quản', 'Bao lâu thay bàn chải, đánh răng mấy phút, cất bàn chải sao cho sạch.'),
    ('cho-be', 'Bàn chải cho bé 2–6 tuổi', 'Chọn bàn chải theo tuổi, dạy bé tự đánh răng mà không khóc.'),
]

FAQ = [
    ('Bàn chải 10.000 sợi khác bàn chải thường ở điểm nào?',
     'Bàn chải thường có khoảng 2.000–4.000 sợi lông. Bàn chải TokyoLife có khoảng 10.000 sợi, mỗi sợi mảnh khoảng 0,1–0,12 mm, xếp dày trên đầu chải. Lông dày và mảnh nên khi chải êm hơn, chạm được vào kẽ răng và viền nướu mà không cần ấn mạnh.'),
    ('Bao lâu nên thay bàn chải hoặc đầu thay một lần?',
     'Nên thay sau 2–3 tháng sử dụng. Thay sớm hơn khi lông đã loe ra, sau khi bạn bị ốm, hoặc khi bàn chải rơi xuống sàn nhà vệ sinh. Với bộ 1 cán + 5 đầu, bạn chỉ cần thay đầu và giữ lại cán.'),
    ('Mua ở đâu để chắc chắn là hàng chính hãng?',
     'TokyoElite là cửa hàng phân phối trực tuyến của CÔNG TY CỔ PHẦN FLUXECOM, bán trên TikTok Shop (@tokyo.elite.hn) và Shopee. Mọi đơn hàng đều có hoá đơn VAT khi bạn yêu cầu.'),
    ('Nhận hàng bị lỗi thì đổi trả thế nào?',
     'Sản phẩm lỗi do nhà sản xuất, hoặc bị nứt vỡ, biến dạng khi vận chuyển, được đổi mới hoặc hoàn tiền trong 7–15 ngày. Bạn nhắn cho shop trên sàn đã mua, hoặc gọi hotline 0935 954 094.'),
]

def faq_html():
    items = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    return f'<div class="faq">{items}</div>'

FAQ_LD = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}


from posts import POSTS
TOPIC_NAME = {k: t for k, t, d in TOPICS}

def post_cards(cat=None):
    items = [p for p in POSTS if cat is None or p['cat'] == cat]
    if not items:
        return '<p class="empty">Bài đầu tiên của nhóm này đang được biên tập.</p>'
    return ''.join(f'''<a class="post-card" href="/bai-viet/{p['slug']}/">{thumb(p['image'], p['image_alt'])}<div><span class="meta">{TOPIC_NAME[p['cat']]} · {p['read']} phút đọc</span><h3>{p['h1']}</h3><p>{p['desc']}</p></div></a>''' for p in items)


def latest_cards(n=3):
    items = sorted([p for p in POSTS if p['cat'] != 'cho-be'], key=lambda p: p['date'], reverse=True)[:n]
    return ''.join('<a class="post-card" href="/bai-viet/' + p['slug'] + '/">' + thumb(p['image'], p['image_alt'])
                   + '<div><span class="meta">' + TOPIC_NAME[p['cat']] + ' · ' + p['date_vi'] + '</span><h3>' + p['h1'] + '</h3></div></a>' for p in items)

from PIL import ImageDraw, ImageFont

def thumb(name, alt, w=480):
    os.makedirs(os.path.join(ROOT, 'img', 'thumb'), exist_ok=True)
    out = os.path.join(ROOT, 'img', 'thumb', name)
    im = Image.open(os.path.join(ROOT, 'img', name)).convert('RGB')
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(out, 'WEBP', quality=78, method=6)
    return f'<img src="/img/thumb/{name}" width="{im.width}" height="{im.height}" loading="lazy" decoding="async" alt="{alt}">'

def _wrap(draw, text, font, width):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]

def make_og(p):
    os.makedirs(os.path.join(ROOT, 'img', 'og'), exist_ok=True)
    bg = Image.new('RGB', (1200, 630), (250, 249, 247))
    ph = Image.open(os.path.join(ROOT, 'img', p['image'])).convert('RGB')
    ph = ph.resize((round(ph.width * 630 / ph.height), 630), Image.LANCZOS)
    if ph.width > 460: ph = ph.crop(((ph.width - 460) // 2, 0, (ph.width - 460) // 2 + 460, 630))
    bg.paste(ph, (1200 - ph.width, 0))
    d = ImageDraw.Draw(bg)
    F = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 54)
    f2 = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 28)
    d.ellipse((60, 64, 82, 86), fill=(230, 58, 36)); d.text((96, 56), 'TokyoElite · fluxecomshop.com', font=f2, fill=(29, 29, 31))
    y = 150
    for line in _wrap(d, p['h1'].split('?')[0] + ('?' if '?' in p['h1'] else ''), F, 640)[:4]:
        d.text((60, y), line, font=F, fill=(29, 29, 31)); y += 70
    d.text((60, 540), TOPIC_NAME[p['cat']] + f" · {p['read']} phút đọc", font=f2, fill=(230, 58, 36))
    path = f"/img/og/{p['slug']}.jpg"
    bg.save(os.path.join(ROOT, path.lstrip('/')), quality=84)
    return path

def related(p, n=3):
    same = [q for q in POSTS if q['slug'] != p['slug'] and q['cat'] == p['cat']]
    other = [q for q in POSTS if q['slug'] != p['slug'] and q['cat'] != p['cat']]
    items = (same + other)[:n]
    if not items:
        return ''
    links = ''.join(f'<li><a href="/bai-viet/{q["slug"]}/">{q["h1"]}</a></li>' for q in items)
    return f'<section class="related"><h2>Bài liên quan</h2><ul>{links}</ul></section>'

def render_post(p):
    import re
    body = p['body']
    body = re.sub(r'\{IMG:([^|]+)\|([^}]+)\}', lambda m: img(m.group(1), m.group(2)), body)
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in p['faq'])
    body = body.replace('{FAQ}', f'<div class="faq">{faq}</div>')
    if p.get('top_cta'):
        txt, link = p['top_cta']
        tc = f'<p class="top-cta">{txt} <a href="{link}" target="_blank" rel="noopener" data-cta="top">Xem trên TikTok Shop →</a></p>'
        body = re.sub(r'(<div class="answer">.*?</div>)', lambda m: m.group(1) + tc, body, count=1, flags=re.S)
    def _label(tm):
        t = tm.group(0)
        heads = re.findall(r'<th>(.*?)</th>', t)
        def _row(rm):
            cells = iter(heads)
            return re.sub(r'<td>', lambda _: f'<td data-label="{re.sub("<[^>]+>", "", next(cells, ""))}">', rm.group(0))
        return re.sub(r'<tr>(?:(?!</tr>).)*<td>.*?</tr>', _row, t, flags=re.S)
    body = re.sub(r'<table>.*?</table>', _label, body, flags=re.S)
    url = f"{SITE}/bai-viet/{p['slug']}/"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": p['h1'], "description": p['desc'],
           "image": [f"{SITE}/img/{p['image']}", f"{SITE}/img/og/{p['slug']}.jpg"], "datePublished": p['date'], "dateModified": p['date'], "inLanguage": "vi",
           "author": {"@type": "Organization", "name": "TokyoElite · FLUXECOM", "url": SITE + "/gioi-thieu/"},
           "publisher": {"@type": "Organization", "name": "FLUXECOM Corporation", "logo": {"@type": "ImageObject", "url": SITE + "/img/logo.webp"}},
           "mainEntityOfPage": url}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": SITE + "/vi/"},
        {"@type": "ListItem", "position": 2, "name": "Bài viết", "item": SITE + "/bai-viet/"},
        {"@type": "ListItem", "position": 3, "name": p['h1'], "item": url}]}
    html = f'''
  <article class="wrap article">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/vi/">Trang chủ</a> › <a href="/bai-viet/">Bài viết</a> › <a href="/bai-viet/#{p['cat']}">{TOPIC_NAME[p['cat']]}</a></nav>
    <h1>{p['h1']}</h1>
    <p class="lead">{p['lead']}</p>
    <p class="byline">Đội ngũ TokyoElite · Cập nhật {p['date_vi']} · {p['read']} phút đọc</p>
    <figure class="cover">{img(p['image'], p['image_alt'], lazy=False)}{'<figcaption>Ảnh minh hoạ tạo bằng AI.</figcaption>' if p['image'] in AI_IMGS else ''}</figure>
    {body}
    {related(p)}
    <aside class="more">
      <b>Xem thêm</b>
      <a href="/bai-viet/">Tất cả bài viết</a><a href="/cong-cu/lich-thay-ban-chai/">Công cụ: lịch thay bàn chải cả nhà</a><a href="/vi/#san-pham">Sản phẩm TokyoLife</a><a href="/lien-he/">Hỏi trực tiếp TokyoElite</a>
    </aside>
  </article>
'''
    page(f"/bai-viet/{p['slug']}/", p['title'], p['desc'], html, [art, faq_ld, crumbs], active='/bai-viet/', og=make_og(p))

VIDEO_LD = {"@context": "https://schema.org", "@type": "VideoObject", "name": "Review bàn chải TokyoLife 10.000 sợi lông siêu mềm", "description": "Mở vỉ 3 bàn chải TokyoLife 10.000 sợi, cận cảnh lông và chải thử trên mô hình hàm răng.", "thumbnailUrl": "https://www.fluxecomshop.com/img/video_review_poster.webp", "uploadDate": "2026-12-01", "duration": "PT1M2S", "contentUrl": "https://www.fluxecomshop.com/video/review-ban-chai-10000-soi.mp4"}

# ---------- 1. Trang chủ tiếng Việt ----------
home = f'''
  <div class="wrap hero">
    <div>
      <div class="eyebrow">TokyoElite · Nhà phân phối TokyoLife</div>
      <h1>Bàn chải lông siêu mềm cho cả nhà</h1>
      <p class="lead">10.000 sợi lông mảnh khoảng 0,1–0,12 mm, chải sạch mà vẫn êm với răng nhạy cảm. Hàng chính hãng TokyoLife, phân phối bởi <b>CÔNG TY CỔ PHẦN FLUXECOM</b>.</p>
      <div class="btns">
        <a class="btn primary" href="{SHOPEE}" target="_blank" rel="noopener" data-cta="hero">Mua trên Shopee</a>
        <a class="btn" href="{TIKTOK}" target="_blank" rel="noopener" data-cta="hero">Mua trên TikTok Shop</a>
      </div>
    </div>
    {img('hero.webp', 'Ba bàn chải TokyoLife 10.000 sợi màu hồng, xanh lá và trắng', lazy=False)}
  </div>

  <div class="trust-band"><div class="wrap"><div class="tb-item"><svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6l7-3z"/><path d="M9 12l2 2 4-4"/></svg><div><b>Chính hãng TokyoLife</b><span>Nhà phân phối có giấy uỷ quyền</span></div></div><div class="tb-item"><svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/></svg><div><b>Có hoá đơn VAT</b><span>Xuất theo thông tin bạn cung cấp</span></div></div><div class="tb-item"><svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8h13l-3-3M20 16H7l3 3"/></svg><div><b>Đổi trả 7–15 ngày</b><span>Theo chính sách của sàn</span></div></div><div class="tb-item"><svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6h11v10H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="1.6"/><circle cx="17" cy="18" r="1.6"/></svg><div><b>Giao toàn quốc</b><span>Qua TikTok Shop và Shopee</span></div></div></div></div>

  <section class="alt">
    <div class="wrap">
      <div class="features">
        <div class="feature"><b>10.000</b>sợi lông mảnh trên mỗi đầu chải</div>
        <div class="feature"><b>0,1–0,12 mm</b>đầu sợi mảnh, chải êm với nướu nhạy cảm</div>
        <div class="feature"><b>1 + 5</b>một cán, năm đầu thay, bớt rác nhựa</div>
        <div class="feature"><b>100%</b>hàng chính hãng, có hoá đơn VAT</div>
      </div>
    </div>
  </section>

  <section id="san-pham">
    <div class="wrap">
      <div class="sec-head"><h2>Sản phẩm</h2><img class="sticker" src="/img/st_origa_xem_gia.webp" width="360" height="359" alt="Linh vật hạc giấy Origa chỉ tay, nói: Xem giá nè!" loading="lazy" decoding="async"></div>
      <p class="sub">Giá khuyến mãi và giá gốc trên TikTok Shop ngày 01/12/2026, đã gồm VAT, chưa gồm phí vận chuyển (nếu có). Khuyến mãi do shop áp dụng trên sàn theo từng đợt; flash sale, live và voucher có thể rẻ hơn. Giá cuối cùng là giá trên sàn lúc bạn đặt hàng.</p>
      <div class="products">
{product_cards()}
      </div>
    </div>
  </section>

  <section id="chon-mau">
    <div class="wrap color-pick">
      <div class="cp-wrap"><img class="sticker st-corner" src="/img/st_orimi_xinh.webp" width="360" height="353" alt="Linh vật hạc giấy Orimi hỏi: Có gì xinh đây?" loading="lazy" decoding="async"><figure class="cp-stage">{img('mau_trang.webp', 'Vỉ bàn chải TokyoLife 1 cán 5 đầu thay màu trắng, ảnh minh hoạ')}<figcaption>Ảnh minh hoạ tạo bằng AI từ sản phẩm thật. Xem ảnh chụp thật ở mục bên dưới.</figcaption></figure></div>
      <div class="cp-text">
        <span class="eyebrow">Bộ 1 cán + 5 đầu thay</span>
        <h2>Mỗi người một màu, khỏi lẫn bàn chải</h2>
        <p class="sub">Cả nhà dùng chung cốc vẫn biết ngay cây nào của ai. Chọn màu để xem:</p>
        <div class="swatches" role="radiogroup" aria-label="Chọn màu"><button type="button" class="sw" role="radio" aria-checked="true" data-img="mau_trang" data-name="Trắng tinh khôi"><span class="dot" style="background:#f4f4f2"></span>Trắng tinh khôi</button><button type="button" class="sw" role="radio" aria-checked="false" data-img="mau_xanh" data-name="Xanh pastel"><span class="dot" style="background:#a9cdea"></span>Xanh pastel</button><button type="button" class="sw" role="radio" aria-checked="false" data-img="mau_hong" data-name="Hồng pastel"><span class="dot" style="background:#f2b9c8"></span>Hồng pastel</button></div>
        <a class="btn primary cp-cta" href="https://shop.tiktok.com/vn/pdp/1733055366332385153" target="_blank" rel="noopener" data-cta="color"><span>Xem màu <span class="cp-name">Trắng tinh khôi</span> trên TikTok Shop</span></a>
        <p class="muted">Trên trang sản phẩm, chọn phân loại theo màu bạn thích.</p>
      </div>
    </div>
  </section>

  <section id="video">
    <div class="wrap video-row">
      <div class="vid"><video controls playsinline preload="none" poster="/img/video_review_poster.webp" width="576" height="1024" aria-label="Video review bàn chải TokyoLife 10.000 sợi"><source src="/video/review-ban-chai-10000-soi.mp4" type="video/mp4">Trình duyệt của bạn không phát được video.</video></div>
      <div class="vtext">
        <span class="eyebrow">Quảng cáo · Video review · 1 phút</span>
        <h2>Xem người dùng mở vỉ và chải thử</h2>
        <p class="sub">Không cần đọc nhiều, xem 1 phút là thấy lông 10.000 sợi trông thế nào ngoài đời:</p>
        <ul class="vlist">
          <li>Mở vỉ 3 bàn chải 10.000 sợi</li>
          <li>Cận cảnh độ mịn của lông</li>
          <li>Chải thử trên mô hình hàm răng</li>
        </ul>
        <a class="btn primary" href="https://shop.tiktok.com/vn/pdp/1737702762229434241" target="_blank" rel="noopener" data-cta="video">Xem pack 3 cây trên TikTok Shop</a>
        <p class="muted vnote">Nội dung quảng cáo: video review của KOC hợp tác với TokyoElite. Giá xuất hiện trong video là giá flash sale lúc quay; giá hiện tại xem trên sàn. Cảm nhận trong video là của người review.</p>
      </div>
    </div>
  </section>

  <section class="alt" id="anh-that">
    <div class="wrap">
      <h2>Ảnh thật sản phẩm</h2>
      <p class="sub">Ảnh chụp thật, để nguyên, không chỉnh sửa. Hàng bạn nhận giống ảnh: vỉ nguyên, có logo TokyoLife và nhãn phụ tiếng Việt.</p>
      <div class="real-grid"><figure>{img('tay_vi_hong.webp', 'Tay cầm vỉ bàn chải TokyoLife 1 cán 5 đầu màu hồng, ảnh chụp thật')}<figcaption>Vỉ màu hồng, nhìn kích thước thật</figcaption></figure><figure>{img('tay_vi_trang.webp', 'Tay cầm vỉ bàn chải TokyoLife 1 cán 5 đầu màu trắng, ảnh chụp thật')}<figcaption>Vỉ màu trắng cầm trên tay</figcaption></figure><figure>{img('tay_vi_xanh.webp', 'Tay cầm vỉ bàn chải TokyoLife 1 cán 5 đầu màu xanh, ảnh chụp thật')}<figcaption>Vỉ màu xanh dương</figcaption></figure><figure>{img('set5_pink.webp', 'Vỉ bàn chải TokyoLife 1 cán 5 đầu thay màu hồng, ảnh chụp thật')}<figcaption>1 cán + 4 đầu thay trong vỉ</figcaption></figure><figure>{img('pack3_shop.webp', 'Vỉ 3 bàn chải TokyoLife 10.000 sợi lông siêu mềm mịn')}<figcaption>Vỉ 3 cây 10.000 sợi</figcaption></figure><figure>{img('kids.webp', 'Vỉ bàn chải TokyoLife cho bé 2 đến 6 tuổi, ảnh chụp thật')}<figcaption>Bàn chải cho bé 2–6 tuổi</figcaption></figure></div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <a class="tool-promo" href="/cong-cu/lich-thay-ban-chai/" data-cta="tool-promo">
        <span class="eyebrow">Công cụ miễn phí</span>
        <b>Lịch thay bàn chải &amp; chi phí cả nhà</b>
        <span>Nhập từng người trong nhà để biết ngày thay tiếp theo, cả năm cần mua bao nhiêu và tốn bao nhiêu tiền. Có nhắc lịch Google Calendar.</span>
        <span class="go">Dùng thử ngay →</span>
      </a>
    </div>
  </section>

  <section class="alt">
    <div class="wrap">
      <h2>Chọn bàn chải theo nhu cầu</h2>
      <p class="sub">Các bài hướng dẫn ngắn, dễ làm theo, giúp bạn chọn và dùng bàn chải đúng cách.</p>
      <div class="topics">
        {''.join(f'<a class="topic" href="/bai-viet/#{k}"><h3>{t}</h3><p>{d}</p><span>Xem bài viết →</span></a>' for k, t, d in TOPICS)}
      </div>
    </div>
  </section>

  <section>
    <div class="wrap two">
      <div>
        <h2>Cách dùng</h2>
        <ol class="steps">
          <li>Lấy một lượng kem đánh răng vừa đủ lên đầu chải.</li>
          <li>Chải nhẹ mọi mặt răng theo vòng tròn nhỏ, khoảng 2 phút.</li>
          <li>Rửa sạch bàn chải, dựng đứng cho khô tự nhiên.</li>
          <li>Thay bàn chải hoặc đầu thay sau 2–3 tháng, sớm hơn nếu lông đã loe.</li>
        </ol>
      </div>
      <div class="gallery two-up">
        {img('detail_single.webp', 'Cận cảnh đầu bàn chải TokyoLife màu xanh lá')}
        {img('detail_heads.webp', 'Lông bàn chải TokyoLife mảnh và mềm, màu trắng')}
      </div>
    </div>
  </section>

  <section class="alt">
    <div class="wrap">
      <h2>Bài viết mới</h2>
      <p class="sub">Hướng dẫn ngắn, có bảng tính và ảnh thật. <a href="/bai-viet/">Xem tất cả bài viết →</a></p>
      <div class="post-list latest">{latest_cards()}</div>
    </div>
  </section>

  <section>
    <div class="wrap narrow">
      <h2>Câu hỏi thường gặp</h2>
      {faq_html()}
      <div class="cta-box">
        <img class="sticker st-cta" src="/img/st_origa_chot.webp" width="358" height="360" alt="Linh vật hạc giấy Origa giơ ngón cái: Chốt món này!" loading="lazy" decoding="async">
        <p><b>Muốn thử bàn chải 10.000 sợi?</b> Pack 3 cây giá khuyến mãi 115.000₫ (giá gốc 169.000₫).</p>
        <a class="btn primary" href="https://shop.tiktok.com/vn/pdp/1737702762229434241" target="_blank" rel="noopener" data-cta="faq">Xem pack 3 cây trên TikTok Shop</a>
      </div>
    </div>
  </section>
'''
page('/vi/', 'Bàn chải TokyoLife 10.000 sợi lông siêu mềm | TokyoElite',
     'Bàn chải TokyoLife 10.000 sợi, lông mảnh khoảng 0,1–0,12 mm, chải êm cho răng nhạy cảm. Hàng chính hãng, có hoá đơn VAT, mua trên Shopee và TikTok Shop.',
     home, [ORG, FAQ_LD, VIDEO_LD], active='/vi/')

# ---------- 2. Bài viết ----------
cats = ''.join(f'''<section class="cat" id="{k}">
      <h2>{t}</h2>
      <p class="sub">{d}</p>
      <div class="post-list" data-cat="{k}">{post_cards(k)}</div>
    </section>''' for k, t, d in TOPICS)
blog = f'''
  <div class="wrap page-head">
    <div class="eyebrow">Bài viết</div>
    <h1>Kiến thức chăm sóc răng miệng</h1>
    <p class="lead">Mỗi bài trả lời trọn một câu hỏi, có số liệu rõ ràng và ảnh chụp thật sản phẩm. Bài mới mỗi tuần.</p>
    <div class="chips">{''.join(f'<a class="chip" href="#{k}">{t}</a>' for k, t, d in TOPICS)}</div>
  </div>
  <div class="wrap">
    {cats}
  </div>
'''
page('/bai-viet/', 'Bài viết: chọn và dùng bàn chải đúng cách | TokyoElite',
     'Hướng dẫn chọn bàn chải cho răng nhạy cảm, khi nào nên thay bàn chải, chọn bàn chải cho bé 2–6 tuổi và hiểu đúng về bàn chải 10.000 sợi lông mềm.',
     blog, [ORG], active='/bai-viet/')

# ---------- 3. Giới thiệu ----------
about = f'''
  <div class="wrap page-head">
    <div class="eyebrow">Giới thiệu</div>
    <h1>Về TokyoElite và FLUXECOM</h1>
    <p class="lead">TokyoElite là cửa hàng trực tuyến phân phối bàn chải TokyoLife chính hãng, do CÔNG TY CỔ PHẦN FLUXECOM vận hành.</p>
  </div>
  <section>
    <div class="wrap two">
      <div class="prose">
        <h2>Chúng tôi là ai</h2>
        <p>CÔNG TY CỔ PHẦN FLUXECOM (FLUXECOM CORPORATION) là doanh nghiệp thương mại điện tử thành lập năm 2025, trụ sở tại TP. Hồ Chí Minh. Chúng tôi xây dựng và vận hành thương hiệu tiêu dùng trên các sàn thương mại điện tử và mạng xã hội.</p>
        <p>Cửa hàng chính của chúng tôi là <b>TokyoElite</b>. Cửa hàng phân phối bàn chải TokyoLife trên TikTok Shop và Shopee, bán qua livestream và quảng cáo.</p>
        <h2>Cam kết với khách hàng</h2>
        <ul>
          <li><b>Hàng chính hãng:</b> đúng mật độ lông và bao bì như mô tả.</li>
          <li><b>Hoá đơn VAT:</b> xuất cho mọi đơn khi bạn yêu cầu.</li>
          <li><b>Đổi trả 7–15 ngày:</b> với sản phẩm lỗi do nhà sản xuất hoặc hư hỏng khi vận chuyển. <a href="/chinh-sach-doi-tra/">Xem chính sách</a>.</li>
          <li><b>Giá minh bạch:</b> giá trên web khớp với giá niêm yết trên sàn. Khuyến mãi theo từng thời điểm của sàn.</li>
        </ul>
        <h2>Vì sao chúng tôi viết blog</h2>
        <p>Khách hay hỏi những câu như "bàn chải 10.000 sợi có tốt không", "bao lâu thì thay đầu", "bé mấy tuổi dùng được". Chúng tôi viết bài để trả lời đầy đủ các câu đó, bằng số liệu và ảnh chụp thật, thay vì chỉ trả lời vài dòng trong ô chat.</p>
      </div>
      <div class="card">
        <h3>Thông tin doanh nghiệp</h3>
        <dl>
          <dt>Tên công ty</dt><dd>CÔNG TY CỔ PHẦN FLUXECOM<br>(FLUXECOM CORPORATION)</dd>
          <dt>Mã số doanh nghiệp</dt><dd>0319289072</dd>
          <dt>Trụ sở</dt><dd>Số 38, Đường 53, Phường Tân Hưng, TP. Hồ Chí Minh</dd>
          <dt>Hotline</dt><dd><a href="tel:0935954094">0935 954 094</a></dd>
          <dt>Email</dt><dd><a href="mailto:fluxecomvn@fluxecomshop.com">fluxecomvn@fluxecomshop.com</a></dd>
          <dt>Cửa hàng</dt><dd><a href="{SHOPEE}" target="_blank" rel="noopener">Shopee</a> · <a href="{TIKTOK}" target="_blank" rel="noopener">TikTok @tokyo.elite.hn</a></dd>
        </dl>
        {img('logo.webp', 'Logo TokyoElite, cửa hàng bàn chải TokyoLife chính hãng của FLUXECOM', cls='about-logo')}
      </div>
    </div>
  </section>
'''
page('/gioi-thieu/', 'Giới thiệu TokyoElite – nhà phân phối bàn chải TokyoLife',
     'TokyoElite do CÔNG TY CỔ PHẦN FLUXECOM (MST 0319289072) vận hành, phân phối bàn chải TokyoLife chính hãng trên TikTok Shop và Shopee, có hoá đơn VAT.',
     about, [ORG], active='/gioi-thieu/')

# ---------- 4. Liên hệ ----------
contact = f'''
  <div class="wrap page-head">
    <div class="eyebrow">Liên hệ</div>
    <h1>Liên hệ với chúng tôi</h1>
    <p class="lead">Hỏi về sản phẩm, đơn hàng, đổi trả hay hợp tác, bạn chọn kênh tiện nhất bên dưới.</p>
  </div>
  <section>
    <div class="wrap">
      <div class="contact-grid">
        <a class="contact" href="tel:0935954094"><span>Gọi hotline</span><b>0935 954 094</b></a>
        <a class="contact" href="mailto:fluxecomvn@fluxecomshop.com"><span>Gửi email</span><b>fluxecomvn@fluxecomshop.com</b></a>
        <a class="contact" href="{TIKTOK}" target="_blank" rel="noopener"><span>Nhắn qua TikTok Shop</span><b>@tokyo.elite.hn</b></a>
        <a class="contact" href="{SHOPEE}" target="_blank" rel="noopener"><span>Nhắn qua Shopee</span><b>TokyoElite trên Shopee</b></a>
      </div>
      <div class="two" style="margin-top:40px">
        <div class="prose">
          <h2>Về đơn hàng đã mua</h2>
          <p>Để xử lý nhanh nhất, bạn nhắn cho shop <b>ngay trên sàn đã đặt hàng</b> (TikTok Shop hoặc Shopee), kèm mã đơn. Sàn lưu toàn bộ lịch sử đơn nên chúng tôi kiểm tra được ngay.</p>
          <p>Sản phẩm lỗi hoặc hư hỏng khi vận chuyển được đổi mới hoặc hoàn tiền trong 7–15 ngày. <a href="/chinh-sach-doi-tra/">Xem chính sách đổi trả</a>.</p>
          <h2>Hợp tác &amp; xuất hoá đơn</h2>
          <p>Cần hoá đơn VAT, mua số lượng lớn hoặc hợp tác phân phối, bạn gửi email kèm tên công ty, mã số thuế và số lượng cần mua.</p>
        </div>
        <div class="card">
          <h3>Địa chỉ</h3>
          <p>CÔNG TY CỔ PHẦN FLUXECOM<br>Số 38, Đường 53, Phường Tân Hưng, TP. Hồ Chí Minh</p>
          <p class="muted">Đây là văn phòng công ty, không phải cửa hàng bán lẻ. Mọi đơn hàng được đặt trên TikTok Shop và Shopee.</p>
        </div>
      </div>
    </div>
  </section>
'''
page('/lien-he/', 'Liên hệ TokyoElite – hotline 0935 954 094 | FLUXECOM',
     'Liên hệ TokyoElite qua hotline 0935 954 094, email fluxecomvn@fluxecomshop.com hoặc nhắn shop trên TikTok Shop và Shopee để được tư vấn, đổi trả.',
     contact, [ORG], active='/lien-he/')


# ---------- 5. Bài viết chi tiết ----------
for _p in POSTS:
    render_post(_p)


# ---------- 6. Trang chính sách tiếng Việt (chặng 8) ----------
CONTACT_BLOCK = '''<div class="sec-head"><h2>Liên hệ</h2><img class="sticker" src="/img/st_orimi_cam_on.webp" width="360" height="340" alt="Linh vật hạc giấy Orimi chắp tay: Cảm ơn bạn!" loading="lazy" decoding="async"></div>
<p>CÔNG TY CỔ PHẦN FLUXECOM (FLUXECOM CORPORATION) · Mã số doanh nghiệp 0319289072<br>
Số 38, Đường 53, Phường Tân Hưng, TP. Hồ Chí Minh<br>
Email: <a href="mailto:fluxecomvn@fluxecomshop.com">fluxecomvn@fluxecomshop.com</a> · Hotline: <a href="tel:0935954094">0935 954 094</a></p>'''

def policy(path, title, desc, h1, inner, en):
    body = f'''
  <article class="wrap article policy">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/vi/">Trang chủ</a> › {h1}</nav>
    <h1>{h1}</h1>
    <p class="byline">Cập nhật ngày 01/12/2026 · <a href="{en}" hreflang="en">English version</a></p>
    {inner}
    {CONTACT_BLOCK}
  </article>'''
    page(path, title, desc, body, [ORG])

policy('/chinh-sach-doi-tra/', 'Chính sách bảo hành & đổi trả | TokyoElite – FLUXECOM',
 'Đổi mới hoặc hoàn tiền trong 7–15 ngày với sản phẩm lỗi hoặc hư hỏng khi vận chuyển, hỗ trợ sử dụng trọn đời. Cách gửi yêu cầu trên TikTok Shop, Shopee.',
 'Chính sách bảo hành &amp; đổi trả', '''
<p>Sản phẩm TokyoElite bán ra là bàn chải TokyoLife do CÔNG TY CỔ PHẦN FLUXECOM phân phối, đúng mật độ lông, quy cách và bao bì như mô tả.</p>
<h2>Trường hợp được đổi mới hoặc hoàn tiền</h2>
<ul>
  <li>Sản phẩm có lỗi do nhà sản xuất.</li>
  <li>Sản phẩm bị nứt, vỡ hoặc biến dạng trong quá trình vận chuyển.</li>
  <li>Giao sai mẫu, sai màu hoặc thiếu số lượng so với đơn đặt.</li>
</ul>
<h2>Thời hạn</h2>
<p>Yêu cầu đổi trả được nhận trong vòng <b>7–15 ngày</b> kể từ ngày nhận hàng, tuỳ theo chính sách của sàn nơi bạn mua (TikTok Shop hoặc Shopee).</p>
<h2>Trường hợp không áp dụng</h2>
<ul>
  <li>Sản phẩm đã qua sử dụng mà không có lỗi do nhà sản xuất hay do vận chuyển.</li>
  <li>Lông bàn chải loe hoặc mòn do sử dụng thông thường hoặc dùng quá thời hạn khuyến nghị (2–3 tháng).</li>
  <li>Yêu cầu gửi sau thời hạn đổi trả của sàn.</li>
</ul>
<h2>Cách gửi yêu cầu</h2>
<ol>
  <li>Mở đơn hàng trên TikTok Shop hoặc Shopee và chọn <b>Trả hàng/Hoàn tiền</b>, hoặc gửi email kèm mã đơn hàng.</li>
  <li>Giữ lại bao bì và gửi ảnh hoặc video mở hộp để chúng tôi xử lý nhanh hơn.</li>
  <li>Chúng tôi xem xét yêu cầu, thường trong vòng 24 giờ.</li>
  <li>Khi yêu cầu được chấp nhận, chúng tôi gửi sản phẩm thay thế hoặc hoàn tiền theo phương thức thanh toán ban đầu trên sàn.</li>
</ol>
<h2>Hỗ trợ trọn đời</h2>
<p>Chúng tôi hỗ trợ trọn đời về cách sử dụng, cách lắp đầu thay và bảo quản bàn chải, qua hotline, email hoặc tin nhắn trên sàn.</p>
<h2>Vận chuyển và thanh toán</h2>
<p>Website www.fluxecomshop.com không nhận đặt hàng và không thu tiền trực tiếp. Mọi đơn hàng được đặt, thanh toán và giao nhận qua TikTok Shop và Shopee, theo chính sách vận chuyển và thanh toán của từng sàn.</p>
''', '/returns.html')

policy('/chinh-sach-bao-mat/', 'Chính sách bảo mật thông tin | TokyoElite – FLUXECOM',
 'Cách TokyoElite và CÔNG TY CỔ PHẦN FLUXECOM thu thập, sử dụng, lưu trữ và bảo vệ dữ liệu cá nhân của khách hàng, cùng các quyền của bạn với dữ liệu của mình.',
 'Chính sách bảo mật thông tin', '''
<p>CÔNG TY CỔ PHẦN FLUXECOM ("chúng tôi") tôn trọng quyền riêng tư của bạn. Chính sách này giải thích chúng tôi thu thập dữ liệu nào khi bạn mua sản phẩm TokyoElite hoặc liên hệ với chúng tôi, dùng để làm gì và bạn có những quyền gì.</p>
<h2>Dữ liệu chúng tôi thu thập</h2>
<ul>
  <li><b>Khi bạn đặt hàng trên TikTok Shop hoặc Shopee:</b> sàn chia sẻ cho chúng tôi thông tin cần để giao hàng, gồm họ tên, địa chỉ nhận hàng, số điện thoại và nội dung đơn hàng.</li>
  <li><b>Khi bạn liên hệ trực tiếp:</b> thông tin bạn gửi, như email, số điện thoại và nội dung tin nhắn.</li>
  <li><b>Khi bạn xem website:</b> từ ngày 30/11/2026, website dùng <b>Google Analytics 4</b> để đếm lượt xem trang, thời gian đọc, nguồn truy cập và số lần bấm sang TikTok Shop hoặc Shopee. Google Analytics <b>chỉ chạy khi bạn bấm Đồng ý</b> trên thông báo cookie; nếu bạn từ chối, website không gửi dữ liệu nào cho Google. Google Analytics dùng cookie để phân biệt lượt truy cập, không lưu địa chỉ IP đầy đủ, dữ liệu được lưu 14 tháng trên máy chủ của Google (có thể đặt ở ngoài Việt Nam). Chúng tôi đã <b>tắt Google Signals, tắt cá nhân hoá quảng cáo và tắt chia sẻ dữ liệu</b> với Google cho mục đích khác. Số liệu chỉ được xem ở dạng tổng hợp, không dùng để nhận diện từng người. Bạn đổi lựa chọn bất cứ lúc nào qua liên kết <b>Cài đặt cookie</b> ở chân trang, hoặc chặn cookie trong trình duyệt. Website không yêu cầu đăng nhập.</li>
</ul>
<h2>Dữ liệu lưu ngay trên thiết bị của bạn</h2>
<p>Công cụ <a href="/cong-cu/lich-thay-ban-chai/">Lịch thay bàn chải</a> và trò chơi <a href="/cong-cu/thu-thach-danh-rang/">Thử thách 21 ngày</a> lưu tên, lựa chọn và tiến độ bạn nhập (kể cả tên của bé) ngay trong trình duyệt của bạn (localStorage). Dữ liệu này không được gửi về máy chủ của chúng tôi hay bên thứ ba. Bạn xoá được bất cứ lúc nào bằng cách xoá dữ liệu trang web trong trình duyệt.</p>
<h2>Mục đích sử dụng</h2>
<ul>
  <li>Xử lý, giao hàng và hỗ trợ đơn hàng, bao gồm đổi trả và hoàn tiền.</li>
  <li>Trả lời câu hỏi và chăm sóc khách hàng.</li>
  <li>Xuất hoá đơn khi bạn yêu cầu.</li>
  <li>Đo hiệu quả quảng cáo của chính chúng tôi bằng số liệu tổng hợp, không định danh từng người.</li>
</ul>
<h2>Chia sẻ dữ liệu</h2>
<p>Chúng tôi chỉ chia sẻ dữ liệu với đơn vị vận chuyển và sàn thương mại điện tử khi cần để hoàn tất đơn hàng, hoặc khi cơ quan nhà nước có thẩm quyền yêu cầu theo quy định pháp luật. <b>Chúng tôi không bán dữ liệu cá nhân.</b></p>
<h2>Thời gian lưu trữ và bảo vệ</h2>
<p>Dữ liệu đơn hàng chỉ được lưu trong thời gian cần thiết để giao hàng, hỗ trợ sau bán và thực hiện nghĩa vụ kế toán, thuế theo luật. Quyền truy cập dữ liệu được giới hạn cho nhân sự phụ trách.</p>
<h2>Quyền của bạn</h2>
<p>Theo Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP, bạn có quyền:</p>
<ul>
  <li>Được biết dữ liệu nào của mình đang được xử lý và để làm gì.</li>
  <li>Đồng ý hoặc rút lại sự đồng ý.</li>
  <li>Truy cập, yêu cầu chỉnh sửa hoặc xoá dữ liệu của mình.</li>
  <li>Phản đối hoặc yêu cầu hạn chế xử lý dữ liệu.</li>
  <li>Khiếu nại về việc xử lý dữ liệu.</li>
</ul>
<p>Để thực hiện các quyền trên, bạn gửi email cho chúng tôi kèm thông tin cần xác minh (ví dụ mã đơn hàng). Chúng tôi phản hồi trong thời hạn luật định.</p>
''', '/privacy.html')

policy('/dieu-khoan/', 'Điều khoản sử dụng website fluxecomshop.com | TokyoElite',
 'Điều khoản sử dụng website www.fluxecomshop.com: thông tin sản phẩm và giá, nơi đặt hàng, quyền sở hữu nội dung, giới hạn trách nhiệm và luật áp dụng.',
 'Điều khoản sử dụng', '''
<p>Điều khoản này áp dụng khi bạn sử dụng website www.fluxecomshop.com và mua sản phẩm TokyoElite.</p>
<h2>Thông tin sản phẩm và giá</h2>
<p>Mô tả sản phẩm và giá niêm yết trên website tính bằng đồng Việt Nam (VNĐ), đã gồm thuế GTGT. Website không có chức năng đặt hàng. Đơn hàng được đặt và thanh toán tại cửa hàng của chúng tôi trên TikTok Shop và Shopee, theo điều khoản của từng sàn. Giá khuyến mãi có thể khác nhau giữa các sàn và theo từng thời điểm. Giá cuối cùng là giá hiển thị trên sàn lúc bạn đặt hàng.</p>
<h2>Nội dung bài viết</h2>
<p>Các bài viết trên website mang tính tham khảo về chăm sóc răng miệng và cách chọn, dùng bàn chải. Nội dung này không phải lời khuyên y khoa và không thay thế việc khám, tư vấn của nha sĩ. Bàn chải là sản phẩm vệ sinh cá nhân, không phải thuốc, và không có tác dụng thay thế thuốc chữa bệnh.</p>
<h2>Sở hữu trí tuệ</h2>
<p>Nội dung website, tên và logo TokyoElite thuộc về CÔNG TY CỔ PHẦN FLUXECOM. TokyoLife là nhãn hiệu của chủ sở hữu tương ứng, được dùng để nhận diện sản phẩm chính hãng mà chúng tôi phân phối. Không sao chép nội dung khi chưa có sự đồng ý bằng văn bản.</p>
<h2>Giới hạn trách nhiệm</h2>
<p>Sản phẩm dùng cho mục đích vệ sinh răng miệng cá nhân trong gia đình. Vui lòng làm theo hướng dẫn sử dụng, và hỏi ý kiến nha sĩ nếu bạn có vấn đề răng miệng cụ thể.</p>
<h2>Luật áp dụng</h2>
<p>Điều khoản này được điều chỉnh theo pháp luật Việt Nam.</p>
''', '/terms.html')
