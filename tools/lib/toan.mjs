// Kiểm công thức KaTeX hiển thị không lỗi.
import katex from 'katex';
import { tachToan } from '../../src/core/toan.js';

/** Trả về danh sách lỗi (chuỗi) của mọi công thức trong s. */
export function loiToan(s) {
  let parts;
  try {
    parts = tachToan(s);
  } catch (e) {
    return [e.message];
  }
  const loi = [];
  for (const p of parts) {
    if (p.tex == null) continue;
    if (!p.tex) {
      loi.push('công thức rỗng ($$ hoặc $ $)');
      continue;
    }
    try {
      katex.renderToString(p.tex, { displayMode: p.dong, throwOnError: true, strict: 'ignore' });
    } catch (e) {
      loi.push(`công thức lỗi "${p.tex.slice(0, 60)}": ${String(e.message).replace(/^KaTeX parse error: /, '')}`);
    }
  }
  return loi;
}
