import { test } from 'node:test';
import assert from 'node:assert/strict';
import { banToi } from '../tools/lib/hinh.mjs';

test('bản tối: ô vàng vẫn vàng đậm, chỉ chữ nằm trên ô vàng đổi sang màu tối', () => {
  const svg = '<svg viewBox="0 0 100 100"><rect x="0" y="0" width="50" height="40" fill="#fde68a"/><polygon points="50,100 100,100 100,50" fill="#fde68a"/>'
    + '<text x="25" y="25" fill="currentColor">a</text><text x="85" y="90" fill="#1d4ed8">b</text><text x="75" y="25" fill="currentColor">c</text></svg>';
  const toi = banToi(svg);
  assert.match(toi, /fill="#d9a900"/);
  assert.match(toi, /fill="#1c1c1a">a</);
  assert.match(toi, /fill="#1c1c1a">b</);
  assert.match(toi, /fill="currentColor">c</);
});
