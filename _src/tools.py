# Chặng 13: trang công cụ "Lịch thay bàn chải & chi phí cả nhà". Chạy qua build_all.py.
import build_vi as B

PATH = '/cong-cu/lich-thay-ban-chai/'
URL = B.SITE + PATH
FAQ = [
  ('Công cụ có lưu thông tin của tôi không?', 'Không gửi đi đâu cả. Mọi phép tính chạy ngay trên điện thoại hoặc máy tính của bạn. Danh sách thành viên chỉ được ghi nhớ trong trình duyệt của chính bạn để lần sau mở lại không phải nhập lại. Bấm "Xoá và nhập lại" để xoá.'),
  ('Vì sao công cụ gợi ý thay bàn chải 3 tháng một lần?', 'Đây là mốc nha sĩ và các nhà thuốc lớn ở Việt Nam hay khuyên, vì sau khoảng 3 tháng lông bàn chải bắt đầu loe và tích tụ vi khuẩn. Bạn có thể chọn 2 tháng nếu chải mạnh tay, hoặc vừa khỏi ốm.'),
  ('Giá trong công cụ lấy ở đâu?', 'Giá bán trên TikTok Shop của TokyoElite ngày 30/11/2026, đang trong chương trình khuyến mãi. Giá thực tế có thể thay đổi, bạn nên xem giá trên sàn trước khi mua.'),
  ('Nhắc lịch Google Calendar hoạt động thế nào?', 'Bấm "+ Google Calendar" sẽ mở trang tạo sự kiện của Google với ngày thay tiếp theo và lặp lại mỗi 2 hoặc 3 tháng. Bạn bấm Lưu trong Google Calendar là xong. Nút "Tải file lịch (.ics)" dùng được cho lịch iPhone, Outlook và các ứng dụng lịch khác.'),
]
FAQ_LD = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
APP_LD = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Lịch thay bàn chải & chi phí cả nhà",
          "url": URL, "applicationCategory": "UtilitiesApplication", "operatingSystem": "Mọi trình duyệt",
          "inLanguage": "vi", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "VND"},
          "description": "Nhập các thành viên trong nhà, loại bàn chải và ngày bắt đầu dùng để biết ngày thay tiếp theo, số bàn chải cần mua mỗi năm và chi phí, kèm nhắc lịch Google Calendar.",
          "publisher": {"@type": "Organization", "name": "FLUXECOM Corporation", "url": B.SITE + "/gioi-thieu/"}}
CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": B.SITE + "/vi/"},
    {"@type": "ListItem", "position": 2, "name": "Lịch thay bàn chải", "item": URL}]}

faq_html = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
body = f'''
  <article class="wrap article tool-page">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/vi/">Trang chủ</a> › <span>Công cụ</span></nav>
    <h1>Lịch thay bàn chải &amp; chi phí cả nhà</h1>
    <p class="lead">Nhập từng người trong nhà, loại bàn chải và ngày bắt đầu dùng. Công cụ cho biết <b>ngày thay tiếp theo</b>, <b>cả năm cần mua bao nhiêu</b>, <b>tốn bao nhiêu tiền</b>, và tạo nhắc lịch để không ai quên thay. Miễn phí, không cần đăng nhập.</p>

    <section class="tool" aria-label="Công cụ tính lịch thay bàn chải">
      <div id="members"></div>
      <template id="member-tpl">
        <fieldset class="member">
          <label>Tên gọi<input class="m-name" type="text" maxlength="20" autocomplete="off"></label>
          <label>Loại bàn chải<select class="m-type">
            <option value="set5">Bộ 1 cán + 5 đầu thay (người lớn)</option>
            <option value="pack3">Pack 3 bàn chải 10.000 sợi (người lớn)</option>
            <option value="kids">Bàn chải cho bé 2–6 tuổi</option></select></label>
          <label>Thay mỗi<select class="m-cycle"><option value="3">3 tháng</option><option value="2">2 tháng</option></select></label>
          <label>Bắt đầu dùng từ<input class="m-start" type="date"></label>
          <button type="button" class="m-del" aria-label="Xoá thành viên này">✕</button>
        </fieldset>
      </template>
      <div class="tool-actions">
        <button type="button" id="add" class="btn">+ Thêm người</button>
        <button type="button" id="reset" class="btn ghost">Xoá và nhập lại</button>
      </div>

      <div class="result" aria-live="polite">
        <div class="result-head">
          <div><span class="muted">Cả nhà, 12 tháng tới</span><b id="res-total">0₫</b></div>
          <div><span class="muted">Trung bình mỗi tháng</span><b id="res-month">0₫</b></div>
        </div>
        <div class="table-wrap"><table>
          <thead><tr><th>Thành viên</th><th>Lần thay tới</th><th>Mỗi năm</th><th>Nhắc lịch</th></tr></thead>
          <tbody id="res-rows"></tbody>
        </table></div>
        <h3>Cần mua cho 12 tháng</h3>
        <ul id="res-shop" class="shop-list"></ul>
        <p><a id="ics" class="btn ghost" download="lich-thay-ban-chai.ics" href="#">Tải file lịch (.ics) cho cả nhà</a></p>
        <p class="muted">Giá lấy trên TikTok Shop ngày 30/11/2026 (đang khuyến mãi). Cả nhà dùng chung một loại thì công cụ gộp lại rồi mới tính số pack/bộ cần mua.</p>
      </div>
    </section>

    <h2>Vì sao phải thay bàn chải định kỳ?</h2>
    <p>Sau vài tuần dùng, đầu lông bàn chải bắt đầu loe ra và mòn tròn. Lông loe không còn chạm đúng vào viền nướu và kẽ răng, nên dù bạn chải đủ 2 phút thì phần mảng bám sót lại vẫn nhiều hơn. Lông cũ cũng giữ nước lâu hơn, là chỗ vi khuẩn dễ bám. Vì vậy nha sĩ và các nhà thuốc lớn ở Việt Nam thường khuyên thay bàn chải <b>khoảng 3 tháng một lần</b>, và coi 2–3 tháng là thời hạn tối đa chứ không phải mốc cố định.</p>
    <p>Vấn đề là gần như không ai nhớ mình mua bàn chải từ hôm nào. Trong một nhà 3–4 người, mỗi người bắt đầu một ngày khác nhau, bàn chải của bé lại hay bị cắn nát sớm hơn. Công cụ này giải quyết đúng việc đó: ghi lại ngày bắt đầu, tính sẵn ngày thay và tạo nhắc lịch lặp lại.</p>

    <h2>Khi nào nên thay sớm hơn lịch?</h2>
    <ul>
      <li><b>Lông đã loe ra ngoài mép đầu chải.</b> Đây là dấu hiệu bạn đang chải quá mạnh tay. Xem thêm bài <a href="/bai-viet/ban-chai-long-cung-hay-mem/">bàn chải lông cứng hay mềm</a>.</li>
      <li><b>Vừa khỏi ốm</b> (cảm cúm, viêm họng, nhiệt miệng): thay để tránh dùng lại bàn chải đã tiếp xúc nhiều với vi khuẩn.</li>
      <li><b>Bàn chải rơi xuống sàn nhà vệ sinh</b> hoặc cắm chung cốc, chạm vào bàn chải người khác.</li>
      <li><b>Bé cắn bẹp lông.</b> Trẻ đang mọc răng hay cắn bàn chải, nên chọn chu kỳ 2 tháng cho bé. Hướng dẫn chi tiết theo từng tuổi có ở trang <a href="/bai-viet/ban-chai-cho-be-2-tuoi/">bàn chải cho bé 2 tuổi</a> đến <a href="/bai-viet/ban-chai-cho-be-6-tuoi/">bé 6 tuổi</a>.</li>
    </ul>

    <h2>Công cụ tính như thế nào?</h2>
    <p>Mỗi thành viên có 3 thông tin: loại bàn chải, chu kỳ thay (2 hoặc 3 tháng) và ngày bắt đầu dùng chiếc hiện tại. Từ đó công cụ làm 3 phép tính:</p>
    <ol class="steps">
      <li><b>Ngày thay tiếp theo</b> = ngày bắt đầu + chu kỳ. Nếu tháng đích không có ngày đó (ví dụ 31/12 + 2 tháng), công cụ lấy ngày cuối tháng (28/02) thay vì nhảy sang tháng sau.</li>
      <li><b>Số bàn chải hoặc đầu thay mỗi năm</b> = 12 ÷ chu kỳ: thay 3 tháng là 4 chiếc/năm, thay 2 tháng là 6 chiếc/năm.</li>
      <li><b>Số lần mua và số tiền</b>: gộp mọi người dùng cùng loại, chia cho số chiếc trong một lần mua (pack 3 có 3 cây), làm tròn lên, rồi nhân với giá. Riêng bộ thay đầu tính theo từng người, mỗi người ít nhất 1 bộ/năm vì nhãn TokyoLife khuyên dùng cán không quá 1 năm. Ví dụ 2 người lớn dùng pack 3, thay 3 tháng/lần, cần 8 cây/năm, tức 3 pack.</li>
    </ol>
    <div class="table-wrap"><table>
      <thead><tr><th>Ví dụ đã kiểm</th><th>Kết quả</th></tr></thead>
      <tbody>
        <tr><td>1 người lớn, bộ 1 cán + 5 đầu, bắt đầu 01/12/2026, thay 3 tháng</td><td>Thay tới 01/03/2027 · 4 đầu/năm · mua 1 bộ 115.000₫ · khoảng 9.600₫/tháng</td></tr>
        <tr><td>1 bé, bàn chải trẻ em, bắt đầu 31/12/2026, thay 2 tháng</td><td>Thay tới 28/02/2027 · 6 cây/năm · 594.000₫</td></tr>
        <tr><td>2 người lớn dùng pack 3 + 1 bé, đều thay 3 tháng</td><td>Mua 3 pack (345.000₫) + 4 cây cho bé (396.000₫) = 741.000₫/năm</td></tr>
      </tbody>
    </table></div>

    <h2>Nên chọn loại bàn chải nào cho từng người?</h2>
    <p><b>Bộ 1 cán + 5 đầu thay</b> có chi phí mỗi năm thấp hơn pack 3 cho người lớn (theo giá TikTok Shop 01/12/2026), vì chỉ thay đầu, giữ lại cán. Đổi lại, bạn cần rửa khe nối giữa cán và đầu mỗi tuần. Phân tích chi tiết có trong bài <a href="/bai-viet/ban-chai-thay-dau-co-tiet-kiem-khong/">bàn chải thay đầu có tiết kiệm không</a>. <b>Pack 3 bàn chải 10.000 sợi</b> hợp với người muốn bàn chải liền khối, hoặc muốn thử cảm giác lông siêu mềm trước. Tìm hiểu thêm ở bài <a href="/bai-viet/ban-chai-10000-soi-co-tot-khong/">bàn chải 10.000 sợi có tốt không</a>. <b>Trẻ 2–6 tuổi</b> luôn nên dùng bàn chải riêng cho trẻ em, đầu nhỏ và lông mềm, không dùng bàn chải người lớn.</p>

    <h2>Mẹo để cả nhà không quên thay bàn chải</h2>
    <ul>
      <li>Thêm nhắc lịch cho từng người. Google Calendar sẽ tự lặp lại mỗi 2 hoặc 3 tháng.</li>
      <li>Mỗi người một màu bàn chải để không cầm nhầm, nhất là khi dùng chung cốc.</li>
      <li>Mua đủ cho 6–12 tháng một lần, để sẵn trong tủ. Đến hạn là có ngay chiếc mới, không phải chờ đi mua.</li>
      <li>Dán ngày bắt đầu dùng lên cán bằng băng dính giấy nếu không muốn dùng lịch điện thoại.</li>
    </ul>

    <p>Nhà có bé 2–6 tuổi? Thử thêm <a href="/cong-cu/thu-thach-danh-rang/">thử thách 21 ngày đánh răng</a>: bảng dán sao online kèm đồng hồ 2 phút.</p>

    <h2>Hỏi đáp về công cụ</h2>
    <div class="faq">{faq_html}</div>

    <div class="cta-box">
      <p><b>Mua bàn chải TokyoLife cho cả nhà</b> · lông 10.000 sợi, bộ thay đầu, bàn chải bé 2–6 tuổi</p>
      <a class="btn primary" href="https://shop.tiktok.com/vn/pdp/1737702762229434241" target="_blank" rel="noopener" data-cta="end">Xem combo trên TikTok Shop</a>
    </div>
    <div class="sources"><b>Nguồn tham khảo</b><ul>
      <li><a href="https://hellobacsi.com/suc-khoe-rang-mieng/cham-soc-rang-mieng/ban-nen-thay-ban-chai-danh-rang-it-nhat-3-thang-1-lan/" rel="nofollow noopener" target="_blank">Hello Bác Sĩ – Bạn nên thay bàn chải ít nhất 3 tháng một lần</a></li>
      <li><a href="https://www.bachhoaxanh.com/kinh-nghiem-hay/ban-chai-danh-rang-dung-bao-lau-nen-thay--1045624" rel="nofollow noopener" target="_blank">Bách Hoá Xanh – Bàn chải đánh răng dùng bao lâu nên thay</a></li>
    </ul><p class="muted">Công cụ mang tính tham khảo, không thay thế tư vấn của nha sĩ.</p></div>
  </article>
  <script src="/cong-cu/lich-thay-ban-chai/tool.js" defer></script>
'''
B.page(PATH, 'Lịch thay bàn chải & chi phí cả nhà – công cụ miễn phí',
       'Nhập từng người trong nhà để biết ngày thay bàn chải tiếp theo, cả năm cần mua bao nhiêu và tốn bao nhiêu tiền. Có nhắc lịch Google Calendar, miễn phí.',
       body, [APP_LD, FAQ_LD, CRUMB], active=PATH, og='/img/og/cong-cu-lich-thay-ban-chai.jpg')

# ảnh chia sẻ riêng cho công cụ (dùng lại hàm make_og của bài viết)
B.make_og({'slug': 'cong-cu-lich-thay-ban-chai', 'image': 'set5_white.webp', 'h1': 'Lịch thay bàn chải & chi phí cả nhà',
           'cat': 'thoi-quen', 'read': 2})
