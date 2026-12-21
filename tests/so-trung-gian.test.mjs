import test from 'node:test';
import assert from 'node:assert/strict';
import { loiSoTrungGian } from '../tools/lib/so-trung-gian.mjs';

test('bắt số trung gian làm tròn mà kết quả tính từ số chưa làm tròn', () => {
  assert.equal(loiSoTrungGian('$z = \\dfrac{0.028}{0.0150} = 1.8642$').length, 1);
});

test('viết mẫu số dạng căn thì khớp', () => {
  assert.deepEqual(loiSoTrungGian('$z = \\dfrac{0.088-0.06}{\\sqrt{0.06(1-0.06)/250}} = 1.8642$'), []);
});
