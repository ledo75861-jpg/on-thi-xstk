#!/usr/bin/env node
// Build trang tĩnh vào dist/.
//   node tools/build.mjs                      dùng content/
//   node tools/build.mjs --noi-dung <thư mục> dùng thư mục nội dung khác (vd dữ liệu thử)
//   node tools/build.mjs --ra <thư mục>       build vào thư mục khác dist/ (dùng trong test)
//   node tools/build.mjs --xem-thu            vẫn build khi nội dung còn lỗi (chỉ để xem trên máy)
//
// Danh sách chương được tạo tự động từ các thư mục trong content/.
import { mkdirSync, rmSync, writeFileSync, readFileSync, cpSync, existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { createHash } from 'node:crypto';
import * as esbuild from 'esbuild';
import * as yaml from 'js-yaml';
import { docNoiDung } from './lib/noi-dung.mjs';
import { xuatCau, xuatBaiGop, xuatThe, maDang } from './lib/xuat.mjs';
import { ghepDe } from './lib/ghep-de.mjs';
import { banSang, banToi, tenBanToi } from './lib/hinh.mjs';

const args = process.argv.slice(2);
const lay = (ten) => {
  const i = args.indexOf(ten);
  return i >= 0 ? args[i + 1] : undefined;
};
const DIST = lay('--ra') ?? 'dist';
const nhanh = args.includes('--khong-nen');

const cfgKiem = yaml.load(readFileSync('config/kiem-tra.yaml', 'utf8'));
const cauHinh = yaml.load(readFileSync(lay('--cau-hinh') ?? 'config/site.yaml', 'utf8'));
const ctx = { cfg: cfgKiem };
const { chuong, baiGop, loi } = docNoiDung(lay('--noi-dung') ?? 'content', ctx);
if (loi.loi.length) {
  for (const e of loi.loi) console.error(`✗ ${e.noi}: ${e.thongBao}`);
  console.error(`\nNội dung có ${loi.loi.length} lỗi. Chạy "npm run kiem-tra" để xem chi tiết.`);
  if (!args.includes('--xem-thu')) process.exit(1);
  console.error('(--xem-thu: vẫn build để xem trước, KHÔNG dùng để đăng trang)');
}

function xuatHinh(tu, den) {
  mkdirSync(den, { recursive: true });
  for (const ten of readdirSync(tu, { withFileTypes: true })) {
    const a = join(tu, ten.name);
    const b = join(den, ten.name);
    if (ten.isDirectory()) xuatHinh(a, b);
    else if (/\.svg$/i.test(ten.name)) {
      const svg = readFileSync(a, 'utf8');
      writeFileSync(b, banSang(svg));
      writeFileSync(tenBanToi(b), banToi(svg));
    }
  }
}

rmSync(DIST, { recursive: true, force: true });
mkdirSync(join(DIST, 'data'), { recursive: true });
const bam = (s) => createHash('sha1').update(s).digest('hex');
const luyen = (x) => (x.nhom ?? 'luyen-tap') === 'luyen-tap';

const index = [];
const khoCau = {};
for (const ch of chuong) {
  const du = {
    ma: ch.ma,
    so: ch.so,
    ten: ch.ten,
    khoi: ch.khoi ?? null,
    muc: Object.fromEntries(Object.entries(ch.muc).map(([k, v]) => [String(k), v])),
    gioi_thieu: ch.gioi_thieu ?? null,
    doi_chieu_slide: ch.doi_chieu_slide !== false,
    the: ch.the.map((t) => xuatThe(t, ch.ma)),
    cau: ch.cauHoi.filter(luyen).map((c) => xuatCau(c, ch.ma, cfgKiem)),
  };
  writeFileSync(join(DIST, 'data', ch.ma + '.json'), JSON.stringify(du));
  if (existsSync(join(ch.dir, 'hinh'))) xuatHinh(join(ch.dir, 'hinh'), join(DIST, 'data', ch.ma, 'hinh'));
  index.push({ ma: ch.ma, so: ch.so, ten: ch.ten, so_the: du.the.length, so_cau: du.cau.length, doi_chieu_slide: du.doi_chieu_slide, phien_ban: bam(JSON.stringify(du)).slice(0, 10) });
  // Câu lẻ để riêng chỉ dùng trong đề thi thử (chỉ trắc nghiệm).
  khoCau[ch.ma] = ch.cauHoi.filter((x) => x.nhom === 'thi-thu' && (x.loai ?? 'trac-nghiem') === 'trac-nghiem').map((c) => xuatCau(c, ch.ma, cfgKiem));
}
index.sort((a, b) => a.so - b.so);

// Bài gộp: phần luyện vào bai-gop.json; phần để riêng chỉ vào đề thi thử.
const gopLuyen = baiGop.filter(luyen).map((g) => xuatBaiGop(g, cfgKiem));
// Dạng bài của từng chương, kèm mã mọi câu luyện thuộc dạng (câu lẻ và câu trong bài gộp).
for (const c of index) {
  const ch = chuong.find((x) => x.ma === c.ma);
  const cauGop = gopLuyen.flatMap((g) => g.cau);
  c.dang = Object.entries(ch.dang_bai ?? {}).map(([k, ten]) => {
    const ma = maDang(c.ma, k);
    return { ma, ten, cau: [...ch.cauHoi.filter((q) => luyen(q) && q.dang_bai === k), ...cauGop.filter((q) => q.dang_bai === ma)].map((q) => q.id) };
  });
}
const gopRieng = baiGop.filter((g) => !luyen(g)).map((g) => xuatBaiGop(g, cfgKiem));
writeFileSync(join(DIST, 'data', 'bai-gop.json'), JSON.stringify({ bai: gopLuyen }));

const tt = cauHinh.thi_thu;
const kho = { cau: khoCau, nhom: {} };
for (const g of gopRieng) (kho.nhom[g.khoi] ??= []).push({ id: g.id, so_cau: g.cau.length, chuong: g.chuong });
const ghep = ghepDe(kho, tt);
console.log(`Thi thử: ${ghep.de.length} đề.${ghep.gioiHan.length ? ' Phần giới hạn số đề: ' + ghep.gioiHan.join('; ') + '.' : ''}`);
const dungCau = new Set(ghep.de.flatMap((d) => d.phan.flatMap((p) => p.muc.map((m) => m.cau).filter(Boolean))));
const dungNhom = new Set(ghep.de.flatMap((d) => d.phan.flatMap((p) => p.muc.map((m) => m.nhom).filter(Boolean))));
writeFileSync(
  join(DIST, 'data', 'thi-thu.json'),
  JSON.stringify({
    cau_hinh: tt,
    de: ghep.de,
    cau: Object.values(khoCau).flat().filter((c) => dungCau.has(c.id)),
    nhom: gopRieng.filter((g) => dungNhom.has(g.id)),
  }),
);
cpSync('bang-tra/bang-tra.json', join(DIST, 'data', 'bang-tra.json'));
const demGop = Object.fromEntries((cfgKiem.khoi ?? []).map((k) => [k, gopLuyen.filter((g) => g.khoi === k).length]));
writeFileSync(
  join(DIST, 'data', 'index.json'),
  JSON.stringify({
    mon: cauHinh.mon,
    chuong: index,
    bai_gop: demGop,
    ten_khoi: Object.fromEntries((tt.phan ?? []).map((p) => [p.khoi, p.ten_khoi ?? p.ten])),
    so_de_thi: ghep.de.length,
    luyen_tap: cauHinh.luyen_tap,
    bao_loi: cauHinh.bao_loi,
    file_cong_thuc: cauHinh.file_cong_thuc || null,
    thi_thu: { so_cau: tt.so_cau, thoi_gian_phut: tt.thoi_gian_phut, cham: tt.cham, thang_diem: tt.thang_diem, ghi_chu: tt.ghi_chu, phan: tt.phan },
  }),
);

const phienBan = bam(JSON.stringify(index) + Date.now()).slice(0, 10);
await esbuild.build({
  entryPoints: { app: 'src/app/main.js' },
  bundle: true,
  format: 'esm',
  outdir: DIST,
  minify: !nhanh,
  sourcemap: nhanh,
  target: ['es2020'],
  define: { __PHIEN_BAN__: JSON.stringify(phienBan) },
  logLevel: 'warning',
});
await esbuild.build({
  entryPoints: { sw: 'src/sw.js' },
  bundle: true,
  format: 'iife',
  outdir: DIST,
  minify: !nhanh,
  define: { __PHIEN_BAN__: JSON.stringify(phienBan) },
  logLevel: 'warning',
});
cpSync('site', DIST, { recursive: true });
// KaTeX: CSS và font đi kèm trang (không tải từ CDN).
mkdirSync(join(DIST, 'katex'), { recursive: true });
cpSync('node_modules/katex/dist/katex.min.css', join(DIST, 'katex', 'katex.min.css'));
cpSync('node_modules/katex/dist/fonts', join(DIST, 'katex', 'fonts'), { recursive: true, filter: (f) => !/\.(ttf|woff)$/.test(f) });
writeFileSync(join(DIST, '.nojekyll'), '');
const tong = index.reduce((s, c) => ({ the: s.the + c.so_the, cau: s.cau + c.so_cau }), { the: 0, cau: 0 });
console.log(`Build xong vào ${DIST}/: ${index.length} chương, ${tong.the} thẻ, ${tong.cau} câu luyện, ${gopLuyen.length} bài gộp luyện, ${ghep.de.length} đề thi thử.`);
