// 3 ca thử cho công cụ lịch thay bàn chải: node gen/test_tool.js
const assert = require('assert');
const T = require('../www/cong-cu/lich-thay-ban-chai/tool.js').ToothbrushPlan;
const d = (y, m, day) => new Date(y, m - 1, day);
const iso = x => x.toISOString().slice(0, 10);
const ymdLocal = x => `${x.getFullYear()}-${String(x.getMonth() + 1).padStart(2, '0')}-${String(x.getDate()).padStart(2, '0')}`;

// Ca 1: người lớn, bộ 1 cán + 5 đầu, bắt đầu 01/12/2026, thay 3 tháng/lần
let r = T.plan({ type: 'set5', start: d(2026, 12, 1), cycle: 3 });
assert.strictEqual(ymdLocal(r.next), '2027-03-01');
assert.deepStrictEqual(r.dates.map(ymdLocal), ['2027-03-01', '2027-06-01', '2027-09-01', '2027-12-01']);
assert.strictEqual(r.unitsPerYear, 4); assert.strictEqual(r.buys, 1); assert.strictEqual(r.spend, 115000);
assert.strictEqual(r.perMonth, 9583);  // 1 bộ/năm (cán tối đa 1 năm theo nhãn) = 115.000₫ / 12
console.log('Ca 1 OK: lần thay tới 01/03/2027, 4 đầu/năm, mua 1 bộ 115.000₫, ≈9.583₫/tháng');

// Ca 2: bé, bàn chải trẻ em, bắt đầu 31/12/2026 (ngày 31), thay 2 tháng/lần → 28/02/2027 (tháng không có ngày 31)
r = T.plan({ type: 'kids', start: d(2026, 12, 31), cycle: 2 });
assert.strictEqual(ymdLocal(r.next), '2027-02-28');
assert.strictEqual(r.unitsPerYear, 6); assert.strictEqual(r.buys, 6); assert.strictEqual(r.spend, 594000);
console.log('Ca 2 OK: 31/12 + 2 tháng = 28/02/2027 (không nhảy sang tháng 3), 6 cây/năm, 594.000₫');

// Ca 3: cả nhà – 2 người lớn dùng pack 3 (gộp mua chung) + 1 bé, đều 3 tháng/lần
const f = T.family([
  { type: 'pack3', start: d(2026, 11, 30), cycle: 3 },
  { type: 'pack3', start: d(2026, 11, 30), cycle: 3 },
  { type: 'kids', start: d(2026, 11, 30), cycle: 3 },
]);
const s = Object.fromEntries(f.shopping.map(x => [x.type, x]));
assert.strictEqual(s.pack3.units, 8); assert.strictEqual(s.pack3.buys, 3); assert.strictEqual(s.pack3.spend, 345000);
assert.strictEqual(s.kids.units, 4); assert.strictEqual(s.kids.spend, 396000);
assert.strictEqual(f.total, 741000);
console.log('Ca 3 OK: 2 người lớn cần 8 cây → mua 3 pack (345.000₫) + bé 4 cây (396.000₫) = 741.000₫/năm');

// Ca 4: 2 người lớn dùng bộ thay đầu, thay 3 tháng → mỗi người 1 bộ/năm (cán riêng, tối đa 1 năm) = 2 bộ
const f2 = T.family([{ type: 'set5', start: d(2026, 12, 1), cycle: 3 }, { type: 'set5', start: d(2026, 12, 1), cycle: 3 }]);
assert.strictEqual(f2.shopping[0].buys, 2); assert.strictEqual(f2.total, 230000);
// Ca 5: 1 người thay 2 tháng/lần → 6 đầu/năm → 2 bộ
r = T.plan({ type: 'set5', start: d(2026, 12, 1), cycle: 2 });
assert.strictEqual(r.buys, 2); assert.strictEqual(r.spend, 230000);
console.log('Ca 4–5 OK: bộ thay đầu tính mỗi người ít nhất 1 bộ/năm; thay 2 tháng cần 2 bộ');
