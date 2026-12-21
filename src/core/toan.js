// Tách công thức KaTeX khỏi chữ: $...$ (trong dòng), $$...$$ (dòng riêng). Viết \$ để có dấu $ thường.
// Dùng chung cho trang (md.js) và script kiểm tra (tools/lib/toan.mjs).

/** Trả về các đoạn [{ chu } | { tex, dong }] theo thứ tự. Ném lỗi khi thiếu dấu $ đóng. */
export function tachToan(s) {
  const src = String(s ?? '');
  const out = [];
  let chu = '';
  let i = 0;
  while (i < src.length) {
    const c = src[i];
    if (c === '\\' && src[i + 1] === '$') {
      chu += '$';
      i += 2;
      continue;
    }
    if (c === '$') {
      const dong = src[i + 1] === '$';
      const mo = dong ? 2 : 1;
      let j = i + mo;
      let tex = '';
      let dong_lai = -1;
      while (j < src.length) {
        if (src[j] === '\\' && j + 1 < src.length) {
          tex += src[j] + src[j + 1];
          j += 2;
          continue;
        }
        if (src[j] === '$' && (!dong || src[j + 1] === '$')) {
          dong_lai = j;
          break;
        }
        tex += src[j];
        j++;
      }
      if (dong_lai < 0) throw new Error(`thiếu dấu ${dong ? '$$' : '$'} đóng công thức: "${src.slice(i, i + 40)}"`);
      if (chu) out.push({ chu });
      chu = '';
      out.push({ tex: tex.trim(), dong });
      i = dong_lai + mo;
      continue;
    }
    chu += c;
    i++;
  }
  if (chu) out.push({ chu });
  return out;
}

/** Bỏ công thức, chỉ giữ phần chữ "nhìn thấy" (đo độ dài phương án). */
export function chuNhinThay(s) {
  try {
    return tachToan(s)
      .map((p) => (p.chu != null ? p.chu : p.tex.replace(/\\(left|right|,|;|!|quad)/g, '').replace(/\\[a-zA-Z]+/g, 'x').replace(/[{}^_\s]/g, '')))
      .join('')
      .trim();
  } catch {
    return String(s ?? '');
  }
}
