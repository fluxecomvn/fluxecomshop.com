// Đếm click sang sàn: gửi sự kiện "click_san" (vị trí nút, trang, sàn) sang GA4 khi đã gắn gtag.
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('a[href*="shop.tiktok.com"], a[href*="shopee.vn"], a[href*="tiktok.com/@"]');
  if (!a) return;
  var d = { cta_position: a.getAttribute('data-cta') || 'other', page_path: location.pathname,
            marketplace: /shopee/.test(a.href) ? 'shopee' : 'tiktok', link_url: a.href };
  window.dataLayer = window.dataLayer || []; window.dataLayer.push(Object.assign({ event: 'click_san' }, d));
  if (typeof window.gtag === 'function') window.gtag('event', 'click_san', d);
}, { capture: true });

// Mục chọn màu trên /vi/: đổi ảnh minh hoạ theo màu, cập nhật tên màu trên nút mua.
(function () {
  var box = document.querySelector('.color-pick'); if (!box) return;
  var img = box.querySelector('.cp-stage img'), name = box.querySelector('.cp-name');
  box.querySelectorAll('.sw').forEach(function (b) {
    b.addEventListener('click', function () {
      var k = b.getAttribute('data-img');
      img.src = '/img/' + k + '.webp';
      img.srcset = '/img/' + k + '-480.webp 480w, /img/' + k + '.webp 960w, /img/' + k + '-1600.webp 1254w';
      img.alt = 'Vỉ bàn chải TokyoLife 1 cán 5 đầu thay màu ' + b.getAttribute('data-name').toLowerCase() + ', ảnh minh hoạ';
      name.textContent = b.getAttribute('data-name');
      box.querySelectorAll('.sw').forEach(function (x) { x.setAttribute('aria-checked', x === b ? 'true' : 'false'); });
      if (typeof window.gtag === 'function') window.gtag('event', 'chon_mau', { mau: b.getAttribute('data-name') });
    });
  });
})();
