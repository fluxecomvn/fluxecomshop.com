# Chặng 14: trang "Thử thách 21 ngày đánh răng cho bé". Chạy qua build_all.py.
import build_vi as B
PATH = '/cong-cu/thu-thach-danh-rang/'
FAQ = [
  ('Có cần đăng ký hay đăng nhập không?', 'Không. Tiến độ được lưu ngay trong trình duyệt trên điện thoại của bạn. Mở lại trang trên cùng điện thoại là thấy tiếp tục. Đổi máy hoặc xoá dữ liệu trình duyệt thì tiến độ sẽ mất.'),
  ('Lỡ quên một ngày thì sao?', 'Chuỗi ngày liên tiếp sẽ bắt đầu lại, nhưng các huy hiệu bé đã nhận vẫn giữ nguyên. Hãy động viên bé làm lại từ hôm nay, đừng trách bé.'),
  ('Đồng hồ 2 phút dùng thế nào?', 'Bấm "Bắt đầu chải 2 phút" khi bé cầm bàn chải. Mỗi 30 giây đồng hồ nhắc chuyển sang một vùng răng mới. Hết 2 phút, ô sáng hoặc tối của hôm nay tự được đánh dấu sao.'),
  ('Tôi không muốn dùng nữa thì tắt ở đâu?', 'Bấm "Tắt thử thách" ở cuối khung trò chơi. Bạn có thể bật lại bất cứ lúc nào, tiến độ cũ vẫn còn.'),
]
FAQ_LD = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
APP_LD = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Thử thách 21 ngày đánh răng cho bé", "url": B.SITE + PATH,
          "applicationCategory": "LifestyleApplication", "operatingSystem": "Mọi trình duyệt", "inLanguage": "vi", "isAccessibleForFree": True,
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "VND"},
          "description": "Bảng dán sao online giúp bé 2–6 tuổi tập đánh răng sáng và tối trong 21 ngày, có đồng hồ 2 phút, huy hiệu và giấy khen in được. Không cần đăng nhập."}
faq_html = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
body = f'''
  <article class="wrap article tool-page">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/vi/">Trang chủ</a> › <a href="/cong-cu/lich-thay-ban-chai/">Công cụ</a> › <span>Thử thách 21 ngày</span></nav>
    <div class="mascot-head">
      <picture class="mascot"><source srcset="/img/linhvat_chai_rang-tinh.webp" media="(prefers-reduced-motion: reduce)"><img src="/img/linhvat_chai_rang.webp" width="360" height="360" alt="Linh vật hạc giấy TokyoLife đang đánh răng" fetchpriority="high"></picture>
      <h1>Thử thách 21 ngày đánh răng cho bé</h1>
    </div>
    <p class="lead">Bảng dán sao online cho bé 2–6 tuổi: mỗi lần đánh răng sáng hoặc tối là được một ngôi sao. Đủ <b>7 ngày liên tiếp</b> là mở khoá <b>giấy khen in được</b> tặng bé. Có đồng hồ 2 phút để bé chải đủ thời gian. Miễn phí, không cần đăng nhập.</p>

    <section id="game" class="tool game" aria-label="Thử thách đánh răng">
      <label class="kid">Tên bé<input id="kid-name" type="text" maxlength="20" placeholder="Ví dụ: Bin" autocomplete="off"></label>
      <div class="timer">
        <div class="timer-top"><b id="timer-time">2:00</b><span id="timer-zone">Sẵn sàng chải răng chưa?</span></div>
        <div class="timer-track"><div id="timer-bar"></div></div>
        <button type="button" id="timer-btn" class="btn primary">Bắt đầu chải 2 phút</button>
      </div>
      <div class="stats"><div><b id="streak">0</b><span>ngày liên tiếp</span></div><div><b id="total">0</b><span>ngày đủ sáng + tối</span></div></div>
      <div id="grid" class="grid21"></div>
      <h3>Huy hiệu</h3>
      <ul id="badges" class="badges"></ul>
      <div class="cert-box"><button type="button" id="cert-btn" class="btn" disabled>🖨️ In giấy khen</button><span id="cert-hint" class="muted"></span></div>
      <div class="game-foot"><button type="button" id="off-btn" class="link-btn">Tắt thử thách</button><button type="button" id="reset-btn" class="link-btn">Xoá tiến độ</button></div>
    </section>
    <section id="game-off" class="tool" hidden><p>Thử thách đang tắt. Tiến độ của bé vẫn được giữ lại.</p><button type="button" id="on-btn" class="btn">Bật lại thử thách</button></section>

    <div id="cert" class="cert" aria-hidden="true"><div class="cert-in">
      <span class="eyebrow">Giấy khen</span><h2>Bé <span id="cert-name">Bé yêu</span></h2>
      <p>đã hoàn thành <b>7 ngày liên tiếp</b> đánh răng sáng và tối</p><p class="muted">Ngày <span id="cert-date"></span> · TokyoElite</p></div></div>

    <h2>Vì sao cần một "trò chơi" để bé đánh răng?</h2>
    <p>Với trẻ 2–6 tuổi, đánh răng không tự nhiên trở thành thói quen. Bé dễ chán, chải vài giây là đòi thôi, hoặc chỉ chải răng cửa phía trước. Nhiều bố mẹ ở Việt Nam đã dùng bảng dán sao giấy cho việc ăn ngủ. Thử thách này đưa đúng cách đó lên điện thoại: mỗi buổi chải xong là một ngôi sao, sau vài ngày thành một chuỗi mà bé không muốn làm đứt.</p>
    <p>Phần thưởng chỉ là ngôi sao, huy hiệu và một tờ giấy khen in ra, không phải bánh kẹo. Như vậy việc đánh răng không bị gắn với đồ ngọt.</p>

    <h2>Chơi thế nào cho hiệu quả?</h2>
    <ol class="steps">
      <li><b>Cho bé tự bấm ngôi sao.</b> Bố mẹ cầm điện thoại, bé là người bấm. Bé thấy đó là "thành tích của con".</li>
      <li><b>Dùng đồng hồ 2 phút.</b> Mỗi 30 giây đồng hồ nhắc chuyển vùng răng, giúp bé không bỏ sót hàm trong. Bố mẹ vẫn nên chải lại cho bé, nhất là buổi tối.</li>
      <li><b>Khen ngay khi xong</b>, nhất là các mốc 3 ngày và 7 ngày. Ở mốc 7 ngày, in giấy khen và dán lên tường phòng tắm.</li>
      <li><b>Lỡ quên một ngày, đừng trách bé.</b> Bắt đầu chuỗi mới từ hôm nay, các huy hiệu đã có vẫn còn nguyên.</li>
    </ol>
    <p>Hướng dẫn chải theo từng tuổi (lượng kem, ai chải, khó khăn hay gặp) có ở các trang <a href="/bai-viet/ban-chai-cho-be-2-tuoi/">bé 2 tuổi</a>, <a href="/bai-viet/ban-chai-cho-be-3-tuoi/">bé 3 tuổi</a>, <a href="/bai-viet/ban-chai-cho-be-4-tuoi/">bé 4 tuổi</a>, <a href="/bai-viet/ban-chai-cho-be-5-tuoi/">bé 5 tuổi</a> và <a href="/bai-viet/ban-chai-cho-be-6-tuoi/">bé 6 tuổi</a>. Muốn biết khi nào thay bàn chải cho bé, dùng công cụ <a href="/cong-cu/lich-thay-ban-chai/">lịch thay bàn chải cả nhà</a>.</p>

    <h2>Hỏi đáp</h2>
    <div class="faq">{faq_html}</div>

    <div class="cta-box">
      <p><b>Bàn chải TokyoLife cho bé 2–6 tuổi</b> · lông mềm 0,12 mm · đầu thon vừa miệng bé</p>
      <a class="btn primary" href="https://shop.tiktok.com/vn/pdp/1737541442471757697" target="_blank" rel="noopener" data-cta="end">Xem bàn chải cho bé trên TikTok Shop</a>
    </div>
  </article>
  <script src="/cong-cu/thu-thach-danh-rang/game.js" defer></script>
'''
B.page(PATH, 'Thử thách 21 ngày đánh răng cho bé – bảng dán sao online',
       'Bảng dán sao online giúp bé 2–6 tuổi tập đánh răng sáng tối 21 ngày: đồng hồ 2 phút, huy hiệu, giấy khen in được. Miễn phí, không cần đăng nhập.',
       body, [APP_LD, FAQ_LD], active='/cong-cu/lich-thay-ban-chai/', og='/img/og/thu-thach-danh-rang.jpg')
B.make_og({'slug': 'thu-thach-danh-rang', 'image': 'kids.webp', 'h1': 'Thử thách 21 ngày đánh răng cho bé', 'cat': 'cho-be', 'read': 2})
