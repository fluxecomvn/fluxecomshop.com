# Gắn GA4 (G-PC4XK7FWTZ) vào mọi trang + cập nhật chính sách bảo mật. Chạy sau build_vi.py; seo_files.py cũng gọi lại phần gắn tag.
import os, glob, re
D = os.path.dirname(__file__); W = os.path.join(D, '..', 'www')
GA = 'G-PC4XK7FWTZ'
TAG = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>\n'
       f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());"
       f"gtag('config','{GA}',{{allow_google_signals:false,allow_ad_personalization_signals:false}});</script>\n")

def inject_all():
    from speed import process_pages
    return process_pages()

def _old_inject_all():
    n = 0
    for f in glob.glob(os.path.join(W, '**', '*.html'), recursive=True):
        if os.sep + '_src' + os.sep in f: continue
        s = open(f, encoding='utf-8').read()
        if GA in s: continue
        s = s.replace('</head>', TAG + '</head>', 1); open(f, 'w', encoding='utf-8').write(s); n += 1
    return n

if __name__ == '__main__':
    # chính sách bảo mật tiếng Việt (trong build_vi.py) – sửa nguồn
    p = os.path.join(D, 'build_vi.py'); s = open(p, encoding='utf-8').read()
    old = '<li><b>Khi bạn xem website:</b> hiện website không dùng cookie quảng cáo và không yêu cầu đăng nhập. Nếu sau này chúng tôi gắn công cụ đo lường lượt truy cập (ví dụ Google Analytics), chính sách này sẽ được cập nhật trước khi áp dụng.</li>'
    new = ('<li><b>Khi bạn xem website:</b> từ ngày 30/11/2026, website dùng <b>Google Analytics 4</b> để đếm lượt xem trang, thời gian đọc, nguồn truy cập và số lần bấm sang TikTok Shop hoặc Shopee. '
           'Google Analytics dùng cookie để phân biệt lượt truy cập, không lưu địa chỉ IP đầy đủ. Chúng tôi đã <b>tắt Google Signals, tắt cá nhân hoá quảng cáo và tắt chia sẻ dữ liệu</b> với Google cho mục đích khác. '
           'Số liệu chỉ được xem ở dạng tổng hợp, không dùng để nhận diện từng người. Bạn có thể chặn cookie trong cài đặt trình duyệt hoặc dùng tiện ích chặn Google Analytics của Google. Website không yêu cầu đăng nhập.</li>')
    if old in s: s = s.replace(old, new); open(p, 'w', encoding='utf-8').write(s)
    # chính sách tiếng Anh
    e = os.path.join(W, 'privacy.html'); t = open(e, encoding='utf-8').read()
    if 'Google Analytics 4' not in t:
        t = t.replace('<h2>Sharing</h2>', '<h2>Website analytics</h2><p>Since 30 November 2026 this website uses Google Analytics 4 to count page views, reading time, traffic sources and clicks through to TikTok Shop or Shopee. Google Analytics uses cookies to distinguish visits and does not store full IP addresses. We have disabled Google Signals, ad personalisation and data sharing with Google for other purposes, and we only view aggregated reports. You can block these cookies in your browser settings or with the Google Analytics opt-out browser add-on.</p>\n<h2>Sharing</h2>', 1)
        open(e, 'w', encoding='utf-8').write(t)
    print('ok')
