# Chặng 15: link ngắn có gắn UTM cho từng nguồn ngoài Google. Trang chuyển hướng: noindex, không vào sitemap.
import os
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'www')
LINKS = {
  # đường dẫn ngắn : (đích, utm_source, utm_medium, utm_campaign, ghi chú dùng ở đâu)
  'qr':    ('/cong-cu/thu-thach-danh-rang/', 'qr', 'packaging', 'hop-ban-chai', 'In mã QR trên hộp/thẻ bảo hành'),
  'tt':    ('/vi/', 'tiktok', 'bio', 'tokyo-elite-hn', 'Link trong hồ sơ TikTok @tokyo.elite.hn'),
  'live':  ('/cong-cu/lich-thay-ban-chai/', 'tiktok', 'livestream', 'live', 'Đọc trên livestream / ghim bình luận'),
  'zalo':  ('/vi/', 'zalo', 'oa', 'zalo-oa', 'Tin nhắn Zalo OA, nhóm khách'),
  'fb':    ('/bai-viet/', 'facebook', 'group', 'fb-group', 'Bình luận đầu bài trong nhóm Facebook'),
  'mail':  ('/bai-viet/ban-chai-thay-dau-co-tiet-kiem-khong/', 'email', 'after-sale', 'sau-giao-hang', 'Email/SMS sau giao hàng'),
  'be':    ('/cong-cu/thu-thach-danh-rang/', 'qr', 'kids-pack', 'hop-ban-chai-be', 'QR trên bao bì bàn chải trẻ em'),
}
def build():
    out = []
    for slug, (dest, src, med, camp, note) in LINKS.items():
        url = f'{dest}?utm_source={src}&utm_medium={med}&utm_campaign={camp}'
        html = f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow"><title>Đang chuyển tới TokyoElite…</title>
<link rel="canonical" href="https://www.fluxecomshop.com{dest}">
<meta http-equiv="refresh" content="0;url={url}">
<script>location.replace({url!r}+location.hash)</script></head>
<body><p>Đang chuyển tới <a href="{url}">TokyoElite</a>…</p></body></html>
'''
        d = os.path.join(W, slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
        out.append((f'fluxecomshop.com/{slug}', url, note))
    return out
if __name__ == '__main__':
    for r in build(): print(*r, sep=' | ')
