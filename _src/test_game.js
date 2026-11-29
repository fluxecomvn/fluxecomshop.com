// node gen/test_game.js – kiểm logic chuỗi ngày & huy hiệu
const assert = require('assert');
const G = require('../www/cong-cu/thu-thach-danh-rang/game.js').BrushGame;
const T = new Date(2026, 11, 10); // 10/12/2026
const fill = (from, n, skipTodayPm) => { const o = {}; for (let i = 0; i < n; i++) { const d = G.addDays(from, i); o[G.key(d)] = { am: true, pm: true }; } return o; };

// 1) 7 ngày liên tiếp đến hôm nay → chuỗi 7, mở huy hiệu 3 và 7
let days = fill(G.addDays(T, -6), 7);
assert.strictEqual(G.streak(days, T), 7);
assert.deepStrictEqual(G.earned(days, T).map(b => b.n), [3, 7]);
// 2) Hôm nay mới chải sáng → chuỗi vẫn tính đến hôm qua (6), chưa đứt
days[G.key(T)] = { am: true };
assert.strictEqual(G.streak(days, T), 6);
// 3) Bỏ một ngày ở giữa → chuỗi đứt, nhưng huy hiệu 7 đã nhận vẫn giữ nhờ "seen"
days = fill(G.addDays(T, -9), 10); delete days[G.key(G.addDays(T, -2))];
assert.strictEqual(G.streak(days, T), 2);
assert.deepStrictEqual(G.earned(days, T, [3, 7]).map(b => b.n), [3, 7]);
assert.deepStrictEqual(G.earned(days, T).map(b => b.n), [3]);
console.log('3 ca thử trò chơi: OK');
