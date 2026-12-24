import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { ghepDe } from '../tools/lib/ghep-de.mjs';
import { chonLuot, chonBaiGop } from '../src/app/chon-luot.js';
import { mucVung } from '../src/core/muc-vung.js';
import { thuTuPhuongAn, chiaChuCai, xepLuot, tinhDiem, thuTuDatDapAn } from '../src/core/luot-thi.js';
import { khopSo, docSo } from '../src/core/so-sanh.js';
import { tachToan } from '../src/core/toan.js';

const tt = {
  so_de_toi_da: 3,
  phan: [
    { khoi: 'xac-suat', ten: 'XS', chuong: ['c1', 'c2'], so_cau: 5, so_nhom: 1 },
    { khoi: 'anova', ten: 'AN', chuong: ['c7'], so_cau: 3, so_nhom: 1 },
  ],
};
const kho = {
  cau: { c1: Array.from({ length: 6 }, (_, i) => ({ id: `c1-${i}` })), c2: Array.from({ length: 6 }, (_, i) => ({ id: `c2-${i}` })), c7: [] },
  nhom: { 'xac-suat': Array.from({ length: 3 }, (_, i) => ({ id: `bg-xs-${i}`, so_cau: 3 })), anova: Array.from({ length: 3 }, (_, i) => ({ id: `bg-an-${i}`, so_cau: 3 })) },
};

test('ghepDe: đủ câu mỗi phần, không trùng, rải đều chương, cố định', () => {
  const { de } = ghepDe(kho, tt);
  assert.equal(de.length, 3);
  const tat = de.flatMap((d) => d.phan.flatMap((p) => p.muc.map((m) => m.cau ?? m.nhom)));
  assert.equal(new Set(tat).size, tat.length);
  for (const d of de) {
    const xs = d.phan[0].muc;
    assert.equal(xs.filter((m) => m.nhom).length, 1);
    assert.equal(xs.filter((m) => m.cau).length, 2);
    assert.equal(xs.filter((m) => m.cau?.startsWith('c1')).length, 1);
    assert.equal(d.phan[1].muc.length, 1);
  }
  assert.deepEqual(ghepDe(kho, tt), ghepDe(kho, tt));
});

test('ghepDe: thiếu thì bớt đề và nói rõ thiếu ở đâu', () => {
  const r = ghepDe({ ...kho, nhom: { ...kho.nhom, anova: kho.nhom.anova.slice(0, 1) } }, tt);
  assert.equal(r.de.length, 1);
  assert.ok(r.gioiHan[0].includes('AN'));
});

test('ghepDe: hai phần cùng khối chia bài gộp theo nhãn chương, không dùng lại', () => {
  const hai = {
    so_de_toi_da: 2,
    phan: [
      { khoi: 'kiem-dinh', ten: 'Một mẫu', chuong: ['c4', 'c5'], so_cau: 4, so_nhom: 1 },
      { khoi: 'kiem-dinh', ten: 'Hai mẫu', chuong: ['c6'], so_cau: 4, so_nhom: 1 },
    ],
  };
  const nhom = [
    ...[0, 1].map((i) => ({ id: `bg-1m-${i}`, so_cau: 4, chuong: ['c4', 'c5'] })),
    ...[0, 1].map((i) => ({ id: `bg-2m-${i}`, so_cau: 4, chuong: ['c6'] })),
    { id: 'bg-tron', so_cau: 4, chuong: ['c5', 'c6'] },
  ];
  const { de } = ghepDe({ cau: {}, nhom: { 'kiem-dinh': nhom } }, hai);
  assert.equal(de.length, 2);
  for (const d of de) {
    assert.ok(d.phan[0].muc[0].nhom.startsWith('bg-1m'));
    assert.ok(d.phan[1].muc[0].nhom.startsWith('bg-2m'));
  }
});

test('thuTuPhuongAn: "Các câu kia sai" luôn ở cuối', () => {
  const pa = [{ chon: 'a' }, { chon: 'b' }, { chon: 'c' }, { chon: 'd' }, { chon: 'Các câu kia sai', cuoi: true }];
  for (let i = 0; i < 30; i++) assert.equal(thuTuPhuongAn(pa).at(-1), 4);
  for (let v = 0; v < 4; v++) {
    const pa2 = pa.map((p, i) => ({ ...p, dung: i === 2 }));
    assert.equal(pa2[thuTuDatDapAn(pa2, v)[v]].dung, true);
  }
});

test('chiaChuCai: 22 câu thì mỗi chữ cái A–E làm đáp án 4 hoặc 5 lần', () => {
  const pa = (cuoi) => [{ dung: true }, {}, {}, {}, cuoi ? { cuoi: true } : {}];
  const cau = Array.from({ length: 22 }, (_, i) => ({ id: 'q' + i, pa: pa(i % 4 === 0) }));
  const kq = chiaChuCai(cau);
  const dem = [0, 0, 0, 0, 0];
  for (const v of Object.values(kq)) dem[v]++;
  assert.ok(Math.max(...dem) - Math.min(...dem) <= 1, dem.join(','));
  for (const c of cau) if (c.pa[4].cuoi) assert.notEqual(kq[c.id], 4);
});

test('xepLuot: giữ thứ tự phần, câu bài gộp liền nhau, đáp án chia đều', () => {
  const pa = [{ chon: 'đ', dung: true }, { chon: 'a' }, { chon: 'b' }, { chon: 'c' }, { chon: 'd' }];
  const cau = (id) => ({ id, bt: [{ pa }, { pa }] });
  const nhom = (id) => ({ id, so_lieu: ['x', 'y'], cau: [cau(id + '-1'), cau(id + '-2'), cau(id + '-3')] });
  const de = ghepDe(kho, tt).de[0];
  const x = xepLuot(de, cau, nhom);
  assert.deepEqual([...new Set(x.muc.map((m) => m.phan))], [0, 1]);
  const vt = Object.values(x.dauVet.dung);
  assert.equal(vt.length, 8);
  const dem = [0, 0, 0, 0, 0];
  vt.forEach((v) => dem[v]++);
  assert.ok(Math.max(...dem) - Math.min(...dem) <= 1);
  const y = xepLuot(de, cau, nhom, x.dauVet);
  for (const id of Object.keys(x.bt)) assert.notEqual(y.bt[id], x.bt[id]);
});

test('tinhDiem: sai trừ 25%, âm tính 0, làm tròn mức 0.5', () => {
  assert.equal(tinhDiem({ dung: 22, sai: 0, tong: 22 }, { dung: 1, sai: -0.25 }).diem_tron, 10);
  assert.equal(tinhDiem({ dung: 0, sai: 10, tong: 22 }, { dung: 1, sai: -0.25 }).diem_tron, 0);
  // 17 đúng, 2 sai trên 22 câu: (17 − 0.5)/22 × 10 = 7.5
  assert.equal(tinhDiem({ dung: 17, sai: 2, tong: 22 }, { dung: 1, sai: -0.25 }).diem_tron, 7.5);
  // ví dụ quy định: 7.72 -> 7.5, 7.8 -> 8
  const lam = (x) => Math.round(x / 0.5 + 1e-9) * 0.5;
  assert.equal(lam(7.72), 7.5);
  assert.equal(lam(7.8), 8);
});

test('khopSo: lệch tối đa 0.0005 tuyệt đối, nhận dấu phẩy', () => {
  assert.ok(khopSo('0,1234', '0.1234'));
  assert.ok(khopSo('0.1239', '0.1234'));
  assert.ok(!khopSo('0.1240', '0.1234'));
  assert.ok(!khopSo('245.8', '246')); // không còn chấm theo tỷ lệ
  assert.equal(docSo('abc'), null);
});

test('tachToan: tách công thức, \\$ là dấu $ thường', () => {
  assert.deepEqual(tachToan('a $x$ b $$y$$ \\$5'), [{ chu: 'a ' }, { tex: 'x', dong: false }, { chu: ' b ' }, { tex: 'y', dong: true }, { chu: ' $5' }]);
  assert.throws(() => tachToan('a $x'));
});

const cfgLuyen = { muc_vung: { so_cau_xet: 5, vung: 4, tam_on: 3 }, trong_so: { chua_vung: 6, tam_on: 3, vung: 1 } };
// Kết quả lần làm cuối: '1' đúng, '0' sai, '.' chưa làm; câu đứng sau làm sau.
const ghi = (ma, chuoi, tu = 0) => Object.fromEntries([...chuoi].flatMap((k, i) => (k === '.' ? [] : [[`${ma}-${i}`, { sai_gan: k === '0', lan_cuoi: tu + i + 1 }]])));

test('mucVung: 5 câu làm gần nhất, đúng từ 4 là vững, 3 là tạm ổn', () => {
  const muc = (chuoi) => {
    const tt = ghi('x', chuoi);
    return mucVung([...chuoi].map((_, i) => `x-${i}`), (id) => tt[id] ?? null, cfgLuyen.muc_vung);
  };
  assert.deepEqual(muc('....'), { muc: 'chua_lam', dung: 0, xet: 0, lam: 0 });
  assert.equal(muc('11..').muc, 'chua_vung'); // mới làm 2 câu: chưa đủ để nói là ổn
  assert.equal(muc('111.').muc, 'tam_on');
  assert.equal(muc('1111').muc, 'vung');
  assert.equal(muc('11011').muc, 'vung'); // nhầm một câu vẫn vững
  assert.equal(muc('11001').muc, 'tam_on');
  assert.deepEqual(muc('00011111'), { muc: 'vung', dung: 5, xet: 5, lam: 8 }); // câu sai cũ không tính nữa
  assert.equal(muc('11111000').muc, 'chua_vung');
});

test('mucVung: dùng được tiến độ lưu theo cách cũ (có chuoi, thuoc)', () => {
  const cu = { lam: 3, dung: 2, chuoi: 2, thuoc: true, sai_gan: false, lan_cuoi: 1766400000000, bt: 1 };
  const tt = { a: cu, b: cu, c: cu, d: { ...cu, chuoi: 0, thuoc: false, sai_gan: true } };
  assert.deepEqual(mucVung(['a', 'b', 'c', 'd', 'e'], (id) => tt[id] ?? null, cfgLuyen.muc_vung), { muc: 'tam_on', dung: 3, xet: 4, lam: 4 });
});

const boDang = (soCau) => {
  const dang = Object.entries(soCau).map(([ma, n]) => ({ ma, cau: Array.from({ length: n }, (_, i) => `${ma}-${i}`) }));
  return { dang, ds: dang.flatMap((d) => d.cau.map((id) => ({ id, dang_bai: d.ma }))) };
};
const demDang = (r) => r.reduce((o, c) => ({ ...o, [c.dang_bai]: (o[c.dang_bai] ?? 0) + 1 }), {});

test('chonLuot: dạng chưa vững ra nhiều nhất, tạm ổn ít hơn, vững ít nhất nhưng vẫn ra lại', () => {
  const { ds, dang } = boDang({ yeu: 9, tam: 9, vung: 9 });
  const tt = { ...ghi('yeu', '1.........'), ...ghi('tam', '111......'), ...ghi('vung', '11111....') };
  for (let i = 0; i < 50; i++) {
    const r = chonLuot(ds, dang, (id) => tt[id] ?? null, 10, cfgLuyen);
    assert.equal(new Set(r.map((c) => c.id)).size, 10);
    const d = demDang(r);
    assert.ok(d.yeu > d.tam && d.tam > d.vung && d.vung >= 1, JSON.stringify(d));
  }
});

test('chonLuot: có nhiều dạng chưa vững thì dạng đã vững vẫn ra lại một câu, dạng lâu chưa làm nhất', () => {
  const { ds, dang } = boDang({ a: 9, b: 9, c: 9, v1: 5, v2: 5 });
  const tt = { ...ghi('v1', '11111', 100), ...ghi('v2', '11111', 0) };
  for (let i = 0; i < 50; i++) {
    const d = demDang(chonLuot(ds, dang, (id) => tt[id] ?? null, 10, cfgLuyen));
    assert.equal(d.v2, 1);
    assert.equal(d.v1, undefined);
  }
});

test('chonLuot: câu sai quay lại trước, tối đa nửa lượt, câu sai lâu nhất trước', () => {
  const { ds, dang } = boDang({ a: 10, b: 10 });
  const mot = chonLuot(ds, dang, (id) => (id === 'b-7' ? { sai_gan: true, lan_cuoi: 1 } : null), 3, cfgLuyen);
  assert.ok(mot.some((c) => c.id === 'b-7'));
  const tt = ghi('a', '00000000');
  const r = chonLuot(ds, dang, (id) => tt[id] ?? null, 10, cfgLuyen).map((c) => c.id);
  assert.equal(r.filter((id) => tt[id]).length, 5);
  for (let i = 0; i < 5; i++) assert.ok(r.includes(`a-${i}`));
});

test('chonLuot: chương ít câu thì lấy hết, không lặp', () => {
  const { ds, dang } = boDang({ a: 4, b: 3 });
  assert.equal(new Set(chonLuot(ds, dang, () => null, 10, cfgLuyen).map((c) => c.id)).size, 7);
});

test('chonBaiGop: bài sai trước, rồi bài chưa làm thuộc dạng chưa vững nhất', () => {
  const dang = [{ ma: 'yeu', cau: ['yeu-0'] }, { ma: 'vung', cau: ['vung-0', 'vung-1', 'vung-2', 'vung-3'] }];
  const bai = ['b1', 'b2', 'b3'].map((id, i) => ({ id, cau: [{ dang_bai: i === 1 ? 'yeu' : 'vung' }, { dang_bai: 'vung' }] }));
  const tt = ghi('vung', '1111');
  const chon = (them) => chonBaiGop(bai, dang, (id) => ({ ...tt, ...them })[id] ?? null, cfgLuyen).id;
  const dung = (lan_cuoi) => ({ sai_gan: false, lan_cuoi });
  assert.equal(chon({}), 'b2');
  assert.equal(chon({ b1: { sai_gan: true, lan_cuoi: 5 } }), 'b1');
  assert.equal(chon({ b1: dung(1), b2: dung(2), b3: dung(3) }), 'b2');
  assert.notEqual(chon({ b1: dung(1), b2: dung(3), b3: dung(2) }), 'b2'); // b2 vừa làm xong
});

test('bảng tra: phân vị làm tròn 2 chữ số theo quy ước của đề', () => {
  const r = spawnSync('python3', ['-c', 'from bang import *; print(z(0.05), z(0.025), t(0.025,15), t_bang(0.025,15), F(0.05,3,20), t(0.005,10))'], { cwd: 'tools/tinh', encoding: 'utf8' });
  assert.equal(r.stdout.trim(), '1.64 1.96 2.13 2.131 3.1 3.17');
});
