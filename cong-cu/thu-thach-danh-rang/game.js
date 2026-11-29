// Thử thách 21 ngày đánh răng cho bé – không đăng nhập, lưu trong trình duyệt, đo bằng GA4.
(function (root) {
  function key(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function addDays(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); }
  function full(days, d) { var x = days[key(d)]; return !!(x && x.am && x.pm); }
  // Chuỗi ngày liên tiếp đủ sáng + tối. Hôm nay chưa đủ thì vẫn giữ chuỗi tính đến hôm qua.
  function streak(days, today) {
    var d = full(days, today) ? today : addDays(today, -1), n = 0;
    while (full(days, d)) { n++; d = addDays(d, -1); }
    return n;
  }
  function totalFull(days) { return Object.keys(days).filter(function (k) { return days[k].am && days[k].pm; }).length; }
  var BADGES = [{ n: 3, name: 'Khởi động', icon: '🌱' }, { n: 7, name: 'Siêu sao răng xinh', icon: '⭐' }, { n: 21, name: 'Nhà vô địch đánh răng', icon: '🏆' }];
  // Huy hiệu: 3 ngày đủ sáng+tối · 7 ngày liên tiếp (mở khoá giấy khen) · 21 ngày đủ sáng+tối
  function earned(days, today, seen) {
    seen = seen || []; var s = streak(days, today), t = totalFull(days);
    var ok = { 3: t >= 3, 7: s >= 7, 21: t >= 21 };
    return BADGES.filter(function (b) { return ok[b.n] || seen.indexOf(b.n) >= 0; });
  }
  root.BrushGame = { key: key, addDays: addDays, streak: streak, totalFull: totalFull, earned: earned, BADGES: BADGES };
})(typeof window !== 'undefined' ? window : module.exports);

if (typeof document !== 'undefined') (function () {
  var G = window.BrushGame, $ = function (s) { return document.querySelector(s); }, KEY = 'thu-thach-danh-rang-v1';
  var ev = function (name, p) { if (window.gtag) gtag('event', name, p || {}); };
  var today = new Date(); today.setHours(0, 0, 0, 0);
  var st; try { st = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) {}
  st = st || { name: '', start: null, days: {}, off: false, seen: [] };
  var save = function () { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} };
  var game = $('#game'), offBox = $('#game-off');

  function slotNow() { return new Date().getHours() < 14 ? 'am' : 'pm'; }
  function toggle(k, slot) {
    st.days[k] = st.days[k] || {}; st.days[k][slot] = !st.days[k][slot];
    if (!st.start) { st.start = G.key(today); ev('game_start'); }
    save(); render(); ev('game_check', { slot: slot });
  }
  function render() {
    if (st.off) { game.hidden = true; offBox.hidden = false; return; }
    game.hidden = false; offBox.hidden = true;
    $('#kid-name').value = st.name || '';
    var start = st.start ? new Date(st.start + 'T00:00:00') : today, html = '';
    for (var i = 0; i < 21; i++) {
      var d = G.addDays(start, i), k = G.key(d), x = st.days[k] || {}, fut = d > today, isT = +d === +today;
      html += '<div class="day' + (isT ? ' today' : '') + (x.am && x.pm ? ' done' : '') + '"><span class="dn">Ngày ' + (i + 1) + '<small>' +
        d.getDate() + '/' + (d.getMonth() + 1) + '</small></span>' +
        ['am', 'pm'].map(function (s) { return '<button type="button" data-k="' + k + '" data-s="' + s + '"' + (fut ? ' disabled' : '') +
          ' aria-pressed="' + !!x[s] + '" aria-label="' + (s === 'am' ? 'Sáng' : 'Tối') + ' ngày ' + (i + 1) + '">' + (x[s] ? '⭐' : (s === 'am' ? '☀️' : '🌙')) + '</button>'; }).join('') + '</div>';
    }
    $('#grid').innerHTML = html;
    var s = G.streak(st.days, today), t = G.totalFull(st.days), got = G.earned(st.days, today, st.seen);
    $('#streak').textContent = s; $('#total').textContent = t;
    $('#badges').innerHTML = G.BADGES.map(function (b) { var ok = got.indexOf(b) >= 0;
      return '<li class="' + (ok ? 'ok' : '') + '"><span>' + (ok ? b.icon : '🔒') + '</span><b>' + b.name + '</b><small>' + (b.n <= 7 && b.n > 3 ? b.n + ' ngày liên tiếp' : b.n + ' ngày đủ sáng + tối') + '</small></li>'; }).join('');
    got.forEach(function (b) { if (st.seen.indexOf(b.n) < 0) { st.seen.push(b.n); save(); ev('game_badge', { badge: b.n }); } });
    var unlocked = got.some(function (b) { return b.n === 7; });
    $('#cert-btn').disabled = !unlocked;
    $('#cert-hint').textContent = unlocked ? 'Đã mở khoá! In giấy khen tặng bé nhé.' : 'Hoàn thành 7 ngày liên tiếp (sáng + tối) để mở khoá giấy khen in được.';
    $('#cert-name').textContent = st.name || 'Bé yêu'; $('#cert-date').textContent = today.toLocaleDateString('vi-VN');
  }
  $('#grid').addEventListener('click', function (e) { var b = e.target.closest('button[data-k]'); if (b && !b.disabled) toggle(b.dataset.k, b.dataset.s); });
  $('#kid-name').addEventListener('input', function (e) { st.name = e.target.value.slice(0, 20); save(); $('#cert-name').textContent = st.name || 'Bé yêu'; });
  $('#cert-btn').onclick = function () { ev('game_certificate'); window.print(); };
  $('#off-btn').onclick = function () { st.off = true; save(); ev('game_off', { streak: G.streak(st.days, today) }); render(); };
  $('#on-btn').onclick = function () { st.off = false; save(); ev('game_on'); render(); };
  $('#reset-btn').onclick = function () { if (confirm('Xoá toàn bộ tiến độ thử thách?')) { st = { name: '', start: null, days: {}, off: false, seen: [] }; save(); render(); } };
  // Đồng hồ 2 phút: 4 vùng × 30 giây, xong thì tự đánh dấu buổi hiện tại.
  var timer = null, ZONES = ['hàm trên bên phải', 'hàm trên bên trái', 'hàm dưới bên trái', 'hàm dưới bên phải'];
  $('#timer-btn').onclick = function () {
    if (timer) { clearInterval(timer); timer = null; $('#timer-btn').textContent = 'Bắt đầu chải 2 phút'; $('#timer-zone').textContent = 'Đã dừng'; return; }
    var left = 120; ev('game_timer_start'); $('#timer-btn').textContent = 'Dừng';
    var tick = function () {
      $('#timer-time').textContent = Math.floor(left / 60) + ':' + String(left % 60).padStart(2, '0');
      $('#timer-bar').style.width = (100 - left / 1.2) + '%';
      $('#timer-zone').textContent = left > 0 ? 'Chải ' + ZONES[Math.min(3, Math.floor((120 - left) / 30))] : 'Giỏi quá! Đã chải đủ 2 phút 🎉';
      if (left <= 0) { clearInterval(timer); timer = null; $('#timer-btn').textContent = 'Chải lại 2 phút'; var k = G.key(today), s = slotNow();
        if (!(st.days[k] && st.days[k][s])) toggle(k, s); ev('game_timer_done'); }
      left--;
    };
    tick(); timer = setInterval(tick, 1000);
  };
  render();
})();
