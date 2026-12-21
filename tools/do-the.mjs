#!/usr/bin/env node
// Đo chiều cao thẻ học trên Chrome ở màn hình 1366 × 768: phải thấy nút "Đã hiểu, tiếp" mà không cần cuộn
// (góp ý duyệt 22/12/2026). Chạy sau `npm run build`. Thẻ viết theo cách mới (có khối "nho") vượt là LỖI,
// thẻ cũ chỉ nhắc. Cần Chrome: đặt CHROME_PATH nếu không ở /usr/bin/google-chrome.
//
//   npm run do-the                     đo mọi thẻ
//   npm run do-the -- --chuong c5      chỉ một chương
//   npm run do-the -- --anh <thư mục>  lưu thêm ảnh chụp màn hình từng thẻ mới (nền sáng và tối)
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { readFileSync, existsSync, mkdirSync } from 'node:fs';
import { join, extname, normalize } from 'node:path';
import puppeteer from 'puppeteer-core';
import { laTheMoi } from './lib/noi-dung.mjs';

const args = process.argv.slice(2);
const lay = (ten) => {
  const i = args.indexOf(ten);
  return i >= 0 ? args[i + 1] : undefined;
};
const DIST = lay('--ra') ?? 'dist';
const CAO = 768, RONG = 1366, CAO_HINH = 220;
const chrome = process.env.CHROME_PATH ?? '/usr/bin/google-chrome';

if (!existsSync(join(DIST, 'data/index.json'))) {
  console.error('Chưa có dist/: chạy npm run build trước.');
  process.exit(2);
}
if (!existsSync(chrome)) {
  console.error(`Không thấy Chrome ở ${chrome} (đặt CHROME_PATH).`);
  process.exit(process.env.CI ? 1 : 0);
}

const LOAI = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };
const may = createServer(async (req, res) => {
  let f = join(DIST, normalize(decodeURIComponent(new URL(req.url, 'http://x').pathname)));
  if (f.endsWith('/') || f === DIST) f = join(f, 'index.html');
  try {
    const data = await readFile(f);
    res.writeHead(200, { 'content-type': LOAI[extname(f)] ?? 'application/octet-stream' });
    res.end(data);
  } catch {
    res.writeHead(404);
    res.end();
  }
});
await new Promise((ok) => may.listen(0, '127.0.0.1', ok));
const goc = `http://127.0.0.1:${may.address().port}/`;

const trinhDuyet = await puppeteer.launch({ executablePath: chrome, args: ['--no-sandbox'] });
const trang = await trinhDuyet.newPage();
await trang.setViewport({ width: RONG, height: CAO });
await trang.setBypassServiceWorker(true);

const index = JSON.parse(readFileSync(join(DIST, 'data/index.json'), 'utf8'));
const chi = lay('--chuong')?.split(',');
const anh = lay('--anh');
if (anh) mkdirSync(anh, { recursive: true });
const loi = [], nhac = [];
let dem = 0, demMoi = 0;
for (const c of index.chuong) {
  if (chi && !chi.includes(c.ma)) continue;
  const du = JSON.parse(readFileSync(join(DIST, `data/${c.ma}.json`), 'utf8'));
  for (let i = 0; i < du.the.length; i++) {
    const t = du.the[i];
    const moi = laTheMoi(t);
    for (const nen of anh && moi ? ['dark', 'light'] : ['light']) {
      await trang.goto(`${goc}#/${c.ma}/hoc/${i}`);
      await trang.evaluate((n) => localStorage.setItem('xstk-giao-dien', n), nen);
      await trang.reload({ waitUntil: 'networkidle0' });
      await trang.waitForSelector('.the');
      // Hình tải trễ chưa có kích thước thì đo thiếu: tải hết rồi mới đo.
      await trang.evaluate(async () => {
        await Promise.all([...document.images].map((h) => ((h.loading = 'eager'), h.decode().catch(() => {}))));
        await document.fonts.ready;
        window.scrollTo(0, 0);
      });
      if (anh && moi) await trang.screenshot({ path: join(anh, `${t.id}-${nen}.png`) });
    }
    const do_ = await trang.evaluate(() => {
      const nut = document.querySelector('.the')?.parentElement?.querySelector('.nut-to') ?? document.querySelector('.nut-to');
      return {
        day: nut ? Math.ceil(nut.getBoundingClientRect().bottom) : null,
        hinh: Math.max(0, ...[...document.querySelectorAll('.the figure img')].map((h) => Math.ceil(h.getBoundingClientRect().height))),
      };
    });
    dem++;
    if (moi) demMoi++;
    const moTa = `${t.id}: đáy nút ở ${do_.day} px (màn hình ${CAO} px)`;
    if (do_.day == null) loi.push(`${t.id}: không thấy nút "Đã hiểu"`);
    else if (do_.day > CAO) (moi ? loi : nhac).push(moTa);
    if (moi && do_.hinh > CAO_HINH + 24) nhac.push(`${t.id}: hình cao ${do_.hinh} px, nên tối đa ${CAO_HINH} px`);
    if (moi) console.log(`  ${moTa}`);
  }
}
await trinhDuyet.close();
may.close();
for (const x of loi) console.log('✗ ' + x);
if (args.includes('--canh-bao')) for (const x of nhac) console.log('⚠ ' + x);
console.log(`Đo ${dem} thẻ (${demMoi} thẻ mới): ${loi.length} lỗi, ${nhac.length} nhắc (xem bằng --canh-bao).`);
process.exit(loi.length ? 1 : 0);
