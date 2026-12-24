// Test script kiểm tra: bộ "dung" không có lỗi, bộ "loi" báo đúng từng lỗi đã cài.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';

const chay = (thuMuc) => spawnSync('node', ['tools/kiem-tra.mjs', '--noi-dung', thuMuc], { encoding: 'utf8' });

test('bộ dữ liệu đúng: không lỗi', () => {
  const r = chay('tests/fixtures/dung');
  assert.equal(r.status, 0, r.stdout + r.stderr);
  assert.match(r.stdout, /0 chỗ lỗi/);
});

test('bộ dữ liệu lỗi: báo từng lỗi', () => {
  const r = chay('tests/fixtures/loi');
  assert.equal(r.status, 1);
  const o = r.stdout;
  const can = [
    [/c5-tinh-sai[\s\S]*?biến thể ghi zqs = 9\.9999, script tính ra 2\.2942/, 'chạy lại script tính số'],
    [/c5-go-tay[\s\S]*?\{\{bia\}\}[\s\S]*?script không tính ra/, 'phương án số gõ tay'],
    [/c5-go-tay[\s\S]*?quá 4 chữ số thập phân/, 'làm tròn 4 chữ số'],
    [/c5-go-tay[\s\S]*?quá gần kết quả đúng/, 'phương án sai quá gần'],
    [/c5-go-tay[\s\S]*?loi "loi-khong-co"/, 'mã lỗi lạ'],
    [/c5-thieu-phuong-an[\s\S]*?cần đúng 4 phương án sai/, 'thiếu phương án'],
    [/c5-thieu-phuong-an[\s\S]*?Cả A và B/, 'phương án "Cả A và B"'],
    [/c5-thieu-phuong-an[\s\S]*?số trang/, 'câu lý thuyết thiếu số trang'],
    [/c5-dien-thi-thu[\s\S]*?điền số chỉ dùng ở phần luyện/, 'điền số trong thi thử'],
    [/c5-the-loi-hinh[\s\S]*?màu viết cứng/, 'màu hình'],
    [/c5-the-chu-ngoai-hinh[\s\S]*?chữ "μ₀ = 500" nằm ngoài viewBox: dưới đáy/, 'chữ ngoài viewBox'],
    [/c5-the-katex-loi[\s\S]*?công thức lỗi/, 'KaTeX'],
    [/c5-tinh-sai[\s\S]*?câu luyện thiếu "dang_bai"/, 'câu luyện thiếu dạng bài'],
    [/c5-go-tay[\s\S]*?dang_bai "khong-co" không có trong/, 'dạng bài lạ'],
    [/✗ c5\/chuong\.yaml > dang_bai\n\s+dạng "it-cau"[\s\S]*?cần ít nhất 4/, 'dạng quá ít câu'],
    [/bg-thieu-nhan[\s\S]*?thiếu nhãn chương liên quan: c6/, 'nhãn chương bài gộp'],
    [/bg-thieu-nhan[\s\S]*?các câu đi theo thứ tự/, 'thứ tự bước bài gộp'],
    [/✗ c6\n\s+\(b\) luôn chọn phương án dài nhất trúng 100%/, 'phương án dài nhất'],
  ];
  for (const [re, ten] of can) assert.match(o, re, 'thiếu lỗi: ' + ten + '\n' + o);
  // Chỉ in câu bị lỗi.
  assert.doesNotMatch(o, /c5-z-ty-le/);
});
