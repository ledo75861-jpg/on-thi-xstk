#!/usr/bin/env node
// Giải độc lập (hướng dẫn project, mục 4): xuất đề không kèm đáp án cho agent phụ, rồi so đáp án agent trả về.
//
//   npm run giai-doc-lap -- xuat --chuong c5 [--noi-dung content] > /tmp/de-c5.md
//       In đề (biến thể đầu), phương án A–E theo thứ tự cố định, không có đáp án, lời giải, lỗi của phương án.
//       --chuong bai-gop: xuất các bài gộp. Đáp án ghi vào .cache/giai-doc-lap/<chuong>.json (đừng đưa cho agent).
//   npm run giai-doc-lap -- so --chuong c5 <file trả lời>
//       File trả lời (JSON) của agent: [{ "id": "c5-...", "dap_an": "C", "dang": "kiểm định tỷ lệ một mẫu, z" }].
//       In các câu agent chọn khác đáp án, câu agent bỏ qua. Câu khác nhau: sửa đề cho hết mơ hồ rồi giải lại;
//       vẫn mơ hồ thì loại.
// Giao cho agent: file đề này và bảng tra (bang-tra/bang-tra.json hoặc trang Bảng tra), không gì khác.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
import * as yaml from 'js-yaml';
import { docNoiDung } from './lib/noi-dung.mjs';
import { xuatCau, xuatBaiGop } from './lib/xuat.mjs';
import { CHU } from '../src/core/luot-thi.js';

const args = process.argv.slice(2);
const lenh = args[0];
const lay = (ten) => {
  const i = args.indexOf(ten);
  return i >= 0 ? args[i + 1] : undefined;
};
const chuong = lay('--chuong');
if (!['xuat', 'so'].includes(lenh) || !chuong) {
  console.error('Dùng: giai-doc-lap xuat --chuong c5 | giai-doc-lap so --chuong c5 <file trả lời.json>');
  process.exit(2);
}
const cfg = yaml.load(readFileSync('config/kiem-tra.yaml', 'utf8'));
const ctx = { cfg };
const nd = docNoiDung(lay('--noi-dung') ?? 'content', ctx);

// Thứ tự phương án cố định theo mã câu ("Các câu kia sai" cuối).
const bam = (s) => createHash('sha1').update(s).digest('hex');
function thuTu(id, pa) {
  const i = pa.map((_, k) => k);
  return [...i.filter((k) => !pa[k].cuoi).sort((a, b) => bam(id + a).localeCompare(bam(id + b))), ...i.filter((k) => pa[k].cuoi)];
}

const dapAn = {};
const dong = ['# Đề giải độc lập: ' + chuong, '', 'Giải từng câu. Trả về JSON: [{ "id": mã câu, "dap_an": chữ cái A–E (câu điền số: con số), "dang": dạng bài và công thức đã chọn }].', 'Quy ước: phân vị tra bảng làm tròn 2 chữ số theo chữ số thứ ba (t = 2.131 → 2.13; z_0.05 = 1.64). Câu toàn số chọn số gần kết quả nhất; có "Các câu kia sai" thì số lệch quá 0.0005 là sai.', ''];
function inCau(c, bt) {
  dong.push(`## ${c.id}`, '', bt.de, '');
  if (c.loai === 'dien') {
    dong.push('(Điền số)', '');
    dapAn[c.id] = bt.dap_an;
    return;
  }
  const t = thuTu(c.id, bt.pa);
  t.forEach((k, i) => dong.push(`${CHU[i]}. ${bt.pa[k].chon}`));
  dong.push('');
  dapAn[c.id] = CHU[t.findIndex((k) => bt.pa[k].dung)];
}
if (chuong === 'bai-gop') {
  for (const g of nd.baiGop) {
    const x = xuatBaiGop(g, cfg);
    dong.push(`# Bài ${x.id}`, '', 'Số liệu chung:', '', x.so_lieu[0], '');
    for (const c of x.cau) inCau(c, c.bt[0]);
  }
} else {
  const ch = nd.chuong.find((c) => c.ma === chuong);
  if (!ch) throw new Error(`không có chương ${chuong}`);
  for (const q of ch.cauHoi) {
    const c = xuatCau(q, ch.ma, cfg);
    inCau(c, c.bt[0]);
  }
}

const fileDapAn = `.cache/giai-doc-lap/${chuong}.json`;
if (lenh === 'xuat') {
  mkdirSync('.cache/giai-doc-lap', { recursive: true });
  writeFileSync(fileDapAn, JSON.stringify(dapAn, null, 1));
  console.log(dong.join('\n'));
} else {
  const tl = JSON.parse(readFileSync(args.at(-1), 'utf8'));
  const theoId = new Map(tl.map((x) => [x.id, x]));
  let khac = 0;
  for (const [id, d] of Object.entries(dapAn)) {
    const x = theoId.get(id);
    const ok = x && (String(x.dap_an).trim().toUpperCase() === String(d).toUpperCase() || (Number.isFinite(+x.dap_an) && Math.abs(+x.dap_an - +d) <= 0.01 * Math.abs(+d)));
    if (!ok) {
      khac++;
      console.log(`✗ ${id}: đáp án ${d}, agent ${x ? `chọn ${x.dap_an} (${x.dang ?? 'không ghi dạng'})` : 'bỏ qua'}`);
    }
  }
  const tong = Object.keys(dapAn).length;
  console.log(`\n${tong - khac}/${tong} câu khớp, ${khac} câu khác (${tong ? Math.round((khac / tong) * 100) : 0}%).`);
  process.exit(khac ? 1 : 0);
}
