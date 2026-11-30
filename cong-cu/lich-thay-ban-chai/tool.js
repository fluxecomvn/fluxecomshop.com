// Công cụ "Lịch thay bàn chải & chi phí cả nhà" – toàn bộ tính trên máy người dùng, không gửi dữ liệu đi đâu.
(function (root) {
  // Giá khuyến mãi hằng ngày theo bảng giá TokyoElite 01/12/2026. Trẻ em: chờ số cây trong gói 99.000₫. units = số bàn chải/đầu trong 1 lần mua.
  var PRODUCTS = {
    kids:  { name: 'Bàn chải cho bé 2–6 tuổi', price: 15000, units: 1, unitName: 'cây', buyName: 'cây',
             url: 'https://shop.tiktok.com/vn/pdp/1737541442471757697' },
    pack3: { name: 'Pack 3 bàn chải 10.000 sợi', price: 105000, units: 3, unitName: 'cây', buyName: 'pack',
             url: 'https://shop.tiktok.com/vn/pdp/1737702762229434241' },
    set5:  { name: 'Bộ 1 cán + 5 đầu thay', price: 105000, units: 5, unitName: 'đầu', buyName: 'bộ', handleMonths: 12, perPerson: true,  // nhãn: cán dùng tối đa 1 năm
             url: 'https://shop.tiktok.com/vn/pdp/1733055366332385153' }
  };

  function addMonths(d, n) {               // cộng tháng, ngày 31 → ngày cuối tháng đích
    var y = d.getFullYear(), m = d.getMonth() + n, day = d.getDate();
    var last = new Date(y, m + 1, 0).getDate();
    return new Date(y, m, Math.min(day, last));
  }
  function plan(member) {                   // member: {type, start: Date, cycle: 2|3}
    var p = PRODUCTS[member.type], cycle = member.cycle;
    var end = addMonths(member.start, 12), dates = [], d = addMonths(member.start, cycle);
    while (d <= end) { dates.push(d); d = addMonths(d, cycle); }
    var unitsPerYear = Math.round(12 / cycle);
    var buys = Math.ceil(unitsPerYear / p.units);
    if (p.handleMonths) buys = Math.max(buys, Math.ceil(12 / p.handleMonths));   // mỗi năm ít nhất 1 cán mới
    var perMonth = p.handleMonths ? Math.round(buys * p.price / 12) : Math.round(unitsPerYear * p.price / p.units / 12);
    return { product: p, next: dates[0], dates: dates, unitsPerYear: unitsPerYear, buys: buys,
             spend: buys * p.price, perMonth: perMonth };
  }
  function family(members) {
    var rows = members.map(plan), byType = {}, buysPP = {};
    members.forEach(function (m, i) {
      byType[m.type] = (byType[m.type] || 0) + rows[i].unitsPerYear;
      buysPP[m.type] = (buysPP[m.type] || 0) + rows[i].buys;
    });
    var total = 0, shopping = [];
    Object.keys(byType).forEach(function (t) {     // gộp cả nhà rồi mới làm tròn; bộ thay đầu thì mỗi người một bộ
      var p = PRODUCTS[t], buys = p.perPerson ? buysPP[t] : Math.ceil(byType[t] / p.units);
      total += buys * p.price; shopping.push({ type: t, product: p, units: byType[t], buys: buys, spend: buys * p.price });
    });
    return { rows: rows, shopping: shopping, total: total };
  }
  root.ToothbrushPlan = { PRODUCTS: PRODUCTS, addMonths: addMonths, plan: plan, family: family };
})(typeof window !== 'undefined' ? window : module.exports);

if (typeof document !== 'undefined') (function () {
  var P = window.ToothbrushPlan, $ = function (s, r) { return (r || document).querySelector(s); };
  var KEY = 'lich-thay-ban-chai-v1';
  var vnd = function (n) { return n.toLocaleString('vi-VN') + '₫'; };
  var fmt = function (d) { return d.toLocaleDateString('vi-VN', { day: '2-digit', month: '2-digit', year: 'numeric' }); };
  var ymd = function (d) { return d.getFullYear() + String(d.getMonth() + 1).padStart(2, '0') + String(d.getDate()).padStart(2, '0'); };
  var today = new Date(); today.setHours(0, 0, 0, 0);
  var iso = function (d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
  var list = $('#members'), tpl = $('#member-tpl');

  function addRow(v) {
    v = v || {}; var n = tpl.content.firstElementChild.cloneNode(true);
    $('.m-name', n).value = v.name || ('Người ' + (list.children.length + 1));
    $('.m-type', n).value = v.type || 'set5';
    $('.m-cycle', n).value = String(v.cycle || 3);
    $('.m-start', n).value = v.start || iso(today);
    $('.m-del', n).onclick = function () { n.remove(); if (!list.children.length) addRow(); calc(); };
    n.addEventListener('input', calc); list.appendChild(n);
  }
  function read() {
    return [].map.call(list.children, function (n) {
      var s = $('.m-start', n).value.split('-');
      return { name: $('.m-name', n).value.trim() || 'Thành viên', type: $('.m-type', n).value, cycle: +$('.m-cycle', n).value,
               startStr: $('.m-start', n).value, start: s.length === 3 ? new Date(+s[0], +s[1] - 1, +s[2]) : today };
    });
  }
  function gcal(m, r) {
    var t = encodeURIComponent('Thay bàn chải – ' + m.name);
    var det = encodeURIComponent('Đến hạn thay ' + r.product.unitName + ' ' + r.product.name + ' (mỗi ' + m.cycle + ' tháng). Mua: ' + r.product.url);
    return 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + t + '&dates=' + ymd(r.next) + '/' + ymd(new Date(r.next.getFullYear(), r.next.getMonth(), r.next.getDate() + 1)) +
      '&details=' + det + '&recur=' + encodeURIComponent('RRULE:FREQ=MONTHLY;INTERVAL=' + m.cycle);
  }
  function ics(ms, rs) {
    var L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//TokyoElite//Lich thay ban chai//VI'];
    ms.forEach(function (m, i) {
      var r = rs[i]; L.push('BEGIN:VEVENT', 'UID:' + ymd(r.next) + '-' + i + '@fluxecomshop.com', 'DTSTAMP:' + ymd(today) + 'T000000Z',
        'DTSTART;VALUE=DATE:' + ymd(r.next), 'RRULE:FREQ=MONTHLY;INTERVAL=' + m.cycle,
        'SUMMARY:Thay bàn chải – ' + m.name, 'DESCRIPTION:' + r.product.name + ' – mua tại ' + r.product.url,
        'BEGIN:VALARM', 'TRIGGER:-PT0M', 'ACTION:DISPLAY', 'DESCRIPTION:Đến hạn thay bàn chải', 'END:VALARM', 'END:VEVENT');
    });
    L.push('END:VCALENDAR'); return L.join('\r\n');
  }
  function calc() {
    var ms = read(), fam = P.family(ms);
    try { localStorage.setItem(KEY, JSON.stringify(ms.map(function (m) { return { name: m.name, type: m.type, cycle: m.cycle, start: m.startStr }; }))); } catch (e) {}
    $('#res-rows').innerHTML = ms.map(function (m, i) {
      var r = fam.rows[i], due = r.next <= today;
      return '<tr><td data-label="Thành viên"><b>' + m.name.replace(/[<>&]/g, '') + '</b><br><span class="muted">' + r.product.name + '</span></td>' +
        '<td data-label="Lần thay tới"><b' + (due ? ' class="due"' : '') + '>' + fmt(r.next) + '</b><br><span class="muted">sau đó: ' + r.dates.slice(1, 4).map(fmt).join(', ') + '</span></td>' +
        '<td data-label="Mỗi năm">' + r.unitsPerYear + ' ' + r.product.unitName + '<br><span class="muted">≈ ' + vnd(r.perMonth) + '/tháng</span></td>' +
        '<td data-label="Nhắc lịch"><a class="chip" target="_blank" rel="noopener" href="' + gcal(m, r) + '">+ Google Calendar</a></td></tr>';
    }).join('');
    $('#res-shop').innerHTML = fam.shopping.map(function (s) {
      return '<li><b>' + s.buys + ' ' + s.product.buyName + '</b> ' + s.product.name + ' (' + s.units + ' ' + s.product.unitName + '/năm) · ' + vnd(s.spend) +
        ' <a class="btn" data-cta="tool" target="_blank" rel="noopener" href="' + s.product.url + '">Mua trên TikTok Shop</a></li>';
    }).join('');
    $('#res-total').textContent = vnd(fam.total);
    $('#res-month').textContent = vnd(Math.round(fam.total / 12));
    var blob = new Blob([ics(ms, fam.rows)], { type: 'text/calendar' });
    $('#ics').href = URL.createObjectURL(blob);
    if (window.gtag) gtag('event', 'tool_calc', { members: ms.length });
  }
  $('#add').onclick = function () { addRow(); calc(); };
  var saved = null; try { saved = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) {}
  (saved && saved.length ? saved : [{ name: 'Bố', type: 'set5', cycle: 3 }, { name: 'Mẹ', type: 'pack3', cycle: 3 }, { name: 'Bé', type: 'kids', cycle: 3 }]).forEach(addRow);
  $('#reset').onclick = function () { try { localStorage.removeItem(KEY); } catch (e) {} list.innerHTML = ''; [{ name: 'Người 1' }].forEach(addRow); calc(); };
  calc();
})();
