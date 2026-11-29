// Đếm click sang sàn: gửi sự kiện "click_san" (vị trí nút, trang, sàn) sang GA4 khi đã gắn gtag.
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('a[href*="shop.tiktok.com"], a[href*="shopee.vn"], a[href*="tiktok.com/@"]');
  if (!a) return;
  var d = { cta_position: a.getAttribute('data-cta') || 'other', page_path: location.pathname,
            marketplace: /shopee/.test(a.href) ? 'shopee' : 'tiktok', link_url: a.href };
  window.dataLayer = window.dataLayer || []; window.dataLayer.push(Object.assign({ event: 'click_san' }, d));
  if (typeof window.gtag === 'function') window.gtag('event', 'click_san', d);
}, { capture: true });
