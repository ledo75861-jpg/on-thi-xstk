import { test } from 'node:test';
import assert from 'node:assert/strict';
import { doBienThe, doKho, doDai } from '../tools/lib/can-phuong-an.mjs';

const v = (d, ...s) => ({ dap_an: d, sai: s.map((chon) => ({ chon })) });

test('đo độ dài bỏ công thức', () => {
  assert.equal(doDai('$\\frac{1}{2}$'), doDai('$x12$'));
});

test('đáp án dài nhất trúng chia đều khi bằng nhau, "Các câu kia sai" không tính', () => {
  assert.equal(doBienThe(v('1.2345', '2.3456', '3.4567', '4.5678', '5.6789')).trung, 0.2);
  assert.equal(doBienThe(v('Các câu kia sai', '1', '2', '3', '4')).trung, null);
});

test('kho vượt 30% thì báo lỗi', () => {
  const ds = [{ noi: 'a', bts: [v('đáp án đúng rất là dài', 'ngắn', 'ngắn 2', 'ngắn 3', 'ngắn 4')] }];
  assert.ok(doKho('c1', ds, { dai_nhat_toi_da: 0.3 }).loiKho);
  const ds2 = [{ noi: 'a', bts: [v('ngắn', 'phương án sai rất là dài', 'b', 'c', 'd')] }];
  assert.equal(doKho('c1', ds2, { dai_nhat_toi_da: 0.3 }).loiKho, null);
});
