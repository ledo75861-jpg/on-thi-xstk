// Test giao diện: chạy các trang bằng DOM giả (tests/lib/dom-gia.mjs) trên bộ dữ liệu thử,
// bắt lỗi kiểu mảng lọt vào el.append và hiện thành ",[object HTMLDivElement]," trên trang.
import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { readFileSync, readdirSync, mkdtempSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { caiDomGia } from './lib/dom-gia.mjs';

const ra = mkdtempSync(join(tmpdir(), 'xstk-giao-dien-'));
let dom;
let index;

before(() => {
  const r = spawnSync('node', ['tools/build.mjs', '--khong-nen', '--noi-dung', 'tests/fixtures/dung', '--cau-hinh', 'tests/fixtures/site-thu.yaml', '--ra', ra], { encoding: 'utf8' });
  assert.equal(r.status, 0, r.stdout + r.stderr);
  dom = caiDomGia((p) => readFileSync(join(ra, p), 'utf8'));
  index = JSON.parse(readFileSync(join(ra, 'data/index.json'), 'utf8'));
});

after(() => rmSync(ra, { recursive: true, force: true }));

const moi = () => (dom.main.replaceChildren(), dom.main);
function khongCoChuRac(el) {
  const chu = el.textContent;
  assert.doesNotMatch(chu, /\[object \w+\]/, 'Trang có chữ "[object ...]": một mảng hoặc đối tượng bị đưa thẳng vào el.append.');
  assert.doesNotMatch(chu, /^,|,,/, 'Trang có dấu phẩy thừa do mảng bị đổi thành chữ.');
}

test('mã giao diện không gọi el.append / prepend / replaceChildren trực tiếp (dùng them, xoaVa trong ui.js)', () => {
  const sai = [];
  const di = (d) => {
    for (const f of readdirSync(d, { withFileTypes: true })) {
      const p = join(d, f.name);
      if (f.isDirectory()) di(p);
      else if (p.endsWith('.js') && p !== join('src', 'app', 'ui.js'))
        readFileSync(p, 'utf8')
          .split('\n')
          .forEach((dong, i) => /\.(append|prepend|replaceChildren)\(/.test(dong) && sai.push(`${p}:${i + 1}`));
    }
  };
  di(join('src', 'app'));
  assert.deepEqual(sai, [], 'DOM append không trải mảng; dùng them(el, ...) hoặc xoaVa(el, ...) từ src/app/ui.js');
});

test('Bài gộp: danh sách hiện tên khối và từng bài, không có chữ rác', async () => {
  const { dsBaiGop } = await import('../src/app/views/bai-gop.js');
  const bai = JSON.parse(readFileSync(join(ra, 'data/bai-gop.json'), 'utf8')).bai;
  assert.ok(bai.length > 0, 'bộ dữ liệu thử phải có bài gộp');
  const main = moi();
  await dsBaiGop(main, { index });
  khongCoChuRac(main);
  assert.equal(main.querySelectorAll('h2').length, new Set(bai.map((g) => g.khoi)).size);
  assert.equal(main.querySelectorAll('.o').length, bai.length);
});

test('Bài gộp: làm hết từng bài từ câu đầu đến lúc báo kết quả', async () => {
  const { lamBaiGop } = await import('../src/app/views/bai-gop.js');
  const bai = JSON.parse(readFileSync(join(ra, 'data/bai-gop.json'), 'utf8')).bai;
  for (const g of bai) {
    const main = moi();
    await lamBaiGop(main, { index }, g.id);
    for (let k = 0; k < g.cau.length; k++) {
      const cau = main.querySelectorAll('.cau-thi');
      assert.equal(cau.length, 1, `${g.id}: mỗi lúc chỉ hiện một câu`);
      assert.ok(cau[0].textContent.includes(`Câu ${k + 1}/${g.cau.length}`), `${g.id}: câu ${k + 1} chưa hiện`);
      assert.equal(main.querySelectorAll('.so-lieu').length, 1, `${g.id}: số liệu chung phải còn trên trang`);
      cau[0].querySelector('.pa').click();
      if (k > 0) {
        // Xem lại câu trước rồi quay lại: cả hai câu vẫn giữ kết quả đã làm.
        cau[0].querySelector('.cau-thi-so').querySelector('button').click();
        assert.ok(main.querySelector('.cau-thi').textContent.includes(`Câu ${k}/${g.cau.length}`));
        assert.equal(main.querySelectorAll('.ket-qua').length, 1);
        main.querySelector('.day-hanh-dong').querySelector('button').click();
        assert.equal(main.querySelector('.cau-thi'), cau[0]);
        assert.equal(main.querySelectorAll('.ket-qua').length, 1);
      }
      if (k + 1 < g.cau.length) main.querySelector('.day-hanh-dong').querySelector('button').click();
    }
    assert.match(main.textContent, /Đúng \d+\/\d+ câu\./);
    khongCoChuRac(main);
  }
});

test('Luyện tập: làm hết một lượt, hiện mức vững của dạng sau mỗi câu và cuối lượt', async () => {
  const { luyen } = await import('../src/app/views/luyen.js');
  const { trangTienDo } = await import('../src/app/views/tien-do.js');
  const main = moi();
  await luyen(main, { index, maChuong: 'c5' });
  const so = index.chuong[0].so_cau;
  for (let k = 0; k < so; k++) {
    assert.doesNotMatch(main.textContent, /Dạng: /, 'chưa trả lời thì chưa hiện tên dạng');
    const o = main.querySelector('.o-dien');
    if (o) {
      o.querySelector('input').value = '-1';
      o.querySelector('button').click();
    } else main.querySelector('.pa').click();
    assert.match(main.querySelector('.dong-dang').textContent, /Dạng: Kiểm định tỷ lệ một mẫu/);
    main.querySelector('.day-hanh-dong').querySelector('button').click();
  }
  assert.match(main.textContent, /Các dạng vừa làm/);
  assert.equal(main.querySelectorAll('.chip-muc').length, 1);
  khongCoChuRac(main);
  await trangTienDo(moi(), { index, maChuong: 'c5' });
  assert.match(dom.main.querySelector('.dang-chuong').textContent, /Kiểm định tỷ lệ một mẫu/);
  assert.doesNotMatch(dom.main.textContent, /thuộc/i);
  khongCoChuRac(dom.main);
});

test('Trang chủ: không có chữ rác', async () => {
  const { trangChu } = await import('../src/app/views/trang-chu.js');
  const main = moi();
  await trangChu(main, { index, maChuong: index.chuong[0]?.ma });
  khongCoChuRac(main);
});
