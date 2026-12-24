#!/usr/bin/env node
// Script kiểm tra dùng chung cho mọi thread nội dung. Chạy trên máy và trong CI (mỗi pull request).
//
//   npm run kiem-tra                         kiểm toàn bộ content/
//   npm run kiem-tra -- --chuong c5          chỉ in lỗi của chương c5 (bai-gop: chỉ in lỗi bài gộp)
//   npm run kiem-tra -- --canh-bao           in cả cảnh báo (không chặn PR)
//   npm run kiem-tra -- --noi-dung <thư mục> kiểm thư mục khác (dùng cho test)
//
// Kiểm (LỖI chặn PR):
//  1. Định dạng dữ liệu (docs/data-format.md): thẻ, câu 5 phương án A–E, câu điền số, bài gộp 2–4 câu theo thứ tự
//     nhận diện → điều kiện → tính → kết luận, nhãn chương của bài gộp đủ.
//  2. Chạy lại script tính số (Python) cho mọi câu, bài gộp và biến thể; số trong phương án phải do script tính ra,
//     tối đa 4 chữ số thập phân, phương án sai cách kết quả đúng đủ xa.
//  3. Bảng tra: bang-tra/bang-tra.json khớp config/bang-tra.yaml và các giá trị chép từ bảng gốc (doi_chieu).
//  4. Công thức KaTeX hiển thị không lỗi.
//  5. Hình SVG: cú pháp, viewBox, màu có bản tối, chữ không nằm ngoài viewBox.
//  6. Câu luyện nào cũng thuộc một dạng bài (chuong.yaml > dang_bai), mỗi dạng đủ câu để đạt mức vững.
//  7. Mỗi chương và kho bài gộp: "luôn chọn phương án dài nhất" trúng không quá 30%.
// Cảnh báo (xem bằng --canh-bao): độ dài phương án lệch, số câu chưa đủ, lỗi bắt buộc chưa có câu nào dùng,
// phương pháp chưa có thẻ điều kiện, phần để riêng chưa đủ số đề thi thử.
// Chỉ in câu, thẻ bị lỗi và vài dòng tổng kết.
import { readFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import * as yaml from 'js-yaml';
import { docNoiDung } from './lib/noi-dung.mjs';
import { doKho } from './lib/can-phuong-an.mjs';
import { xuatCau, xuatBaiGop } from './lib/xuat.mjs';
import { ghepDe } from './lib/ghep-de.mjs';
import { loiSoTrungGian } from './lib/so-trung-gian.mjs';

const args = process.argv.slice(2);
const lay = (ten) => {
  const i = args.indexOf(ten);
  return i >= 0 ? args[i + 1] : undefined;
};
const thuMuc = lay('--noi-dung') ?? 'content';
const chiChuong = lay('--chuong')?.split(',');
const inCanhBao = args.includes('--canh-bao');

const cfg = yaml.load(readFileSync(lay('--cau-hinh') ?? 'config/kiem-tra.yaml', 'utf8'));
const site = yaml.load(readFileSync('config/site.yaml', 'utf8'));
const ctx = { cfg };
const { chuong, baiGop, loi } = docNoiDung(thuMuc, ctx);

// Bảng tra (cần scipy). Trên máy thiếu scipy thì chỉ nhắc; trong CI là lỗi.
{
  const r = spawnSync('python3', ['tools/bang-tra/tao.py', '--kiem'], { encoding: 'utf8' });
  if (r.status !== 0) {
    const thieuScipy = /No module named/.test(r.stderr ?? '');
    if (thieuScipy && !process.env.CI) loi.canh('bang-tra', 'không kiểm được bảng tra: máy chưa có scipy (pip install scipy pyyaml)');
    else for (const d of (r.stdout + r.stderr).trim().split('\n').filter(Boolean)) loi.them('bang-tra', d.replace(/^✗ /, ''));
  }
}

// Script tính số: chạy một lần cho cả lô bằng Python.
if (ctx.viecTinh.length) {
  const r = spawnSync('python3', ['-I', 'tools/tinh/chay.py'], { input: JSON.stringify(ctx.viecTinh), encoding: 'utf8' });
  if (r.status !== 0) loi.them('tools/tinh/chay.py', 'không chạy được python3: ' + (r.stderr || r.error?.message));
  else {
    const kq = JSON.parse(r.stdout);
    for (const e of kq.loi) loi.them(e.noi, e.loi);
    // Số trong phương án phải do script tính ra, không gõ tay vào biến thể.
    for (const { noi, bien } of ctx.bienPhaiTinh) {
      const goc = Object.keys(kq.tinh).find((k) => noi === k || noi.startsWith(k + ' > '));
      if (!goc) continue;
      const thieu = bien.filter((b) => !kq.tinh[goc].includes(b));
      if (thieu.length) loi.them(noi, `{{${thieu.join('}}, {{')}}} có trong phương án nhưng script không tính ra; phương án số phải do script tính từ đúng lỗi đó`);
    }
  }
}

// Số câu so với kế hoạch (chỉ nhắc), độ cân phương án.
const dem = [];
const xuatChuong = {};
for (const c of chuong) {
  const yc = cfg.so_cau?.[c.ma];
  const luyen = c.cauHoi.filter((q) => (q.nhom ?? 'luyen-tap') === 'luyen-tap');
  const rieng = c.cauHoi.filter((q) => q.nhom === 'thi-thu');
  const dien = luyen.filter((q) => q.loai === 'dien').length;
  dem.push(`${c.ma}: ${c.the.length} thẻ, ${luyen.length} câu luyện (${dien} điền số), ${rieng.length} câu để riêng`);
  if (yc) {
    if (c.the.length < (yc.the ?? 0)) loi.canh(c.ma, `mới có ${c.the.length}/${yc.the} thẻ`);
    if (luyen.length < yc.luyen_tap) loi.canh(c.ma, `mới có ${luyen.length}/${yc.luyen_tap} câu luyện tập`);
    if (rieng.length < yc.thi_thu) loi.canh(c.ma, `mới có ${rieng.length}/${yc.thi_thu} câu để riêng cho thi thử`);
  }
  if (luyen.length && cfg.ti_le_dien_toi_thieu && dien / luyen.length < cfg.ti_le_dien_toi_thieu)
    loi.canh(c.ma, `câu điền số ${dien}/${luyen.length}, nên có ít nhất ${Math.round(cfg.ti_le_dien_toi_thieu * 100)}%`);
  // Dạng bài phải đủ câu lẻ để đạt mức vững chỉ bằng phần Luyện tập.
  const canCau = site.luyen_tap.muc_vung.vung;
  for (const [k, ten] of Object.entries(c.dang_bai ?? {})) {
    const so = luyen.filter((q) => q.dang_bai === k).length;
    if (so < canCau) loi.them(`${c.ma}/chuong.yaml > dang_bai`, `dạng "${k}" (${ten}) có ${so} câu luyện, cần ít nhất ${canCau} để đạt mức vững; gộp với dạng gần nhất hoặc thêm câu`);
  }
  const tn = [];
  xuatChuong[c.ma] = [];
  for (const q of c.cauHoi) {
    try {
      const x = xuatCau(q, c.ma, cfg);
      xuatChuong[c.ma].push({ ...x, nhom: q.nhom ?? 'luyen-tap' });
      if (x.loai === 'trac-nghiem') tn.push({ noi: `${c.ma}/cau-hoi.yaml > ${q.id}`, bts: x.bt.map((b) => ({ dap_an: b.pa[0].chon, sai: b.pa.slice(1) })) });
    } catch {
      /* lỗi định dạng đã báo */
    }
  }
  const r = doKho(c.ma, tn, cfg.can_phuong_an);
  for (const e of r.canhCau) loi.canh(e.noi, e.thongBao);
  if (r.loiKho) loi.them(c.ma, r.loiKho);
  if (r.coSo) dem.push(`  chọn phương án dài nhất trúng ${Math.round(r.tiLeDaiNhat * 100)}%`);
}

const xuatGop = [];
{
  const tn = [];
  for (const g of baiGop) {
    try {
      const x = xuatBaiGop(g, cfg);
      xuatGop.push({ ...x, nhom: g.nhom ?? 'luyen-tap' });
      x.cau.forEach((c) => tn.push({ noi: `bai-gop/${g.id}.yaml > cau[${c.id.split('-').pop() - 1}]`, bts: c.bt.map((b) => ({ dap_an: b.pa[0].chon, sai: b.pa.slice(1) })) }));
    } catch {
      /* lỗi định dạng đã báo */
    }
  }
  const r = doKho('bai-gop', tn, cfg.can_phuong_an);
  for (const e of r.canhCau) loi.canh(e.noi, e.thongBao);
  if (r.loiKho) loi.them('bai-gop', r.loiKho);
  for (const k of cfg.khoi ?? []) {
    const ds = baiGop.filter((g) => g.khoi === k);
    if (!ds.length) continue;
    const l = ds.filter((g) => (g.nhom ?? 'luyen-tap') === 'luyen-tap').length;
    const t = ds.length - l;
    dem.push(`bài gộp ${k}: ${l} luyện, ${t} để riêng`);
    const yc = cfg.so_bai_gop?.[k];
    if (yc && (l < yc.luyen_tap || t < yc.thi_thu)) loi.canh('bai-gop', `${k}: mới có ${l}/${yc.luyen_tap} bài luyện, ${t}/${yc.thi_thu} bài để riêng`);
  }
}

// Số trung gian trong thẻ và lời giải phải bấm máy ra đúng kết quả đã ghi (mọi biến thể). Chỉ nhắc.
{
  const xem = (noi, vans) => {
    const sai = [...new Set(vans.flatMap((v) => loiSoTrungGian(v ?? '')))];
    if (sai.length) loi.canh(noi, `số trung gian không khớp: ${sai.join('; ')}`);
  };
  const vanCau = (c) => c.bt.flatMap((b) => [b.de, b.giai_thich, ...(b.pa ?? []).map((p) => p.vi_sao)]);
  for (const c of chuong) for (const t of c.the) xem(`${c.ma}/the.yaml > ${t.id}`, (t.khoi ?? []).flatMap((k) => [k.bay, k.md, k.vi_sao, k.nho].filter((x) => typeof x === 'string')));
  for (const [ma, ds] of Object.entries(xuatChuong)) for (const q of ds) xem(`${ma}/cau-hoi.yaml > ${q.id}`, vanCau(q));
  for (const g of xuatGop) for (const c of g.cau) xem(`bai-gop/${c.id}`, vanCau(c));
}

// Lỗi bắt buộc phải có câu dùng; phương pháp phải có thẻ điều kiện (chỉ nhắc khi đã có chương liên quan).
const loiDaDung = new Set();
for (const s of [...chuong.flatMap((c) => c.cauHoi), ...baiGop.flatMap((g) => g.cau ?? [])]) for (const x of s?.sai ?? []) loiDaDung.add(x?.loi);
if (chuong.length)
  for (const [ma, l] of Object.entries(cfg.loi ?? {})) if (l.bat_buoc && !loiDaDung.has(ma)) loi.canh('loi', `chưa có phương án sai nào dùng lỗi "${ma}" (${l.ten})`);
const ppCo = new Set(chuong.flatMap((c) => c.the).filter((t) => t?.loai === 'dieu-kien').map((t) => t.phuong_phap));
if (chuong.length) for (const p of cfg.the_dieu_kien ?? []) if (!ppCo.has(p)) loi.canh('the', `chưa có thẻ điều kiện áp dụng cho phương pháp "${p}"`);

// Thi thử: phần để riêng đủ bao nhiêu đề.
const tt = site.thi_thu;
const tongPhan = (tt.phan ?? []).reduce((s, p) => s + p.so_cau, 0);
if (tongPhan !== tt.so_cau) loi.them('config/site.yaml', `thi_thu.phan có tổng ${tongPhan} câu, khác thi_thu.so_cau = ${tt.so_cau}`);
const kho = { cau: {}, nhom: {} };
for (const [ma, ds] of Object.entries(xuatChuong)) kho.cau[ma] = ds.filter((q) => q.nhom === 'thi-thu' && q.loai === 'trac-nghiem');
for (const g of xuatGop.filter((g) => g.nhom === 'thi-thu')) (kho.nhom[g.khoi] ??= []).push({ id: g.id, so_cau: g.cau.length, chuong: g.chuong });
const ghep = ghepDe(kho, tt);
for (const g of xuatGop.filter((g) => g.nhom === 'thi-thu'))
  if ((tt.phan ?? []).length && !tt.phan.some((p) => p.khoi === g.khoi && g.chuong.every((m) => (p.chuong ?? []).includes(m))))
    loi.canh(`bai-gop/${g.id}.yaml`, `không phần thi thử nào chứa đủ các chương ${g.chuong.join(', ')} nên bài này không vào đề`);
if (chuong.length || baiGop.length) {
  dem.push(`Thi thử: ghép được ${ghep.de.length} đề${ghep.gioiHan.length ? ` (${ghep.gioiHan.join('; ')})` : ''}`);
  if (ghep.de.length < (tt.so_de_toi_thieu ?? 0)) loi.canh('thi-thu', `phần để riêng mới đủ ${ghep.de.length}/${tt.so_de_toi_thieu} đề thi thử`);
}

const hop = (x) => !chiChuong || chiChuong.some((m) => x.noi.startsWith(m + '/') || x.noi === m || x.noi.includes(`/${m}/`));
const loiIn = loi.loi.filter(hop);
const canhIn = loi.canhBao.filter(hop);
// Gom theo nơi (câu, thẻ, bài gộp) để mỗi chỗ lỗi in một khối.
const theoNoi = new Map();
for (const e of loiIn) {
  const k = e.noi.split(' > ').slice(0, 2).join(' > ');
  if (!theoNoi.has(k)) theoNoi.set(k, []);
  theoNoi.get(k).push(e.noi === k ? e.thongBao : `${e.noi.slice(k.length + 3)}: ${e.thongBao}`);
}
for (const [k, ds] of theoNoi) {
  console.log(`✗ ${k}`);
  for (const d of [...new Set(ds)]) console.log(`    ${d}`);
}
if (inCanhBao) for (const e of canhIn) console.log(`⚠ ${e.noi}: ${e.thongBao}`);
const tongThe = chuong.reduce((s, c) => s + c.the.length, 0);
const tongCau = chuong.reduce((s, c) => s + c.cauHoi.length, 0);
const tongCon = baiGop.reduce((s, g) => s + (g.cau?.length ?? 0), 0);
console.log(
  `\n${dem.join('\n')}${dem.length ? '\n' : ''}` +
    `Đã kiểm ${chuong.length} chương (${tongThe} thẻ, ${tongCau} câu), ${baiGop.length} bài gộp (${tongCon} câu), ${ctx.viecTinh.length} script tính số.\n` +
    `${theoNoi.size} chỗ lỗi (${loiIn.length} lỗi), ${canhIn.length} cảnh báo${inCanhBao ? '' : ' (xem bằng --canh-bao)'}.`,
);
process.exit(loiIn.length ? 1 : 0);
