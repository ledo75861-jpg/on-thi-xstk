// Số trung gian trong lời giải và thẻ phải bấm máy ra đúng kết quả đã ghi (góp ý duyệt 22/12/2026, mục C3):
// trong mỗi công thức, hai vế số nằm cạnh dấu "=" phải khớp nhau đến đúng số chữ số của vế kết quả.
// Vế có chữ, ≈, → thì bỏ qua.
import { tachToan } from '../../src/core/toan.js';

const to_hop = (n, k) => { let r = 1; for (let i = 1; i <= k; i++) r = (r * (n - k + i)) / i; return r; };

// Lấy nhóm {..} hoặc một ký tự bắt đầu ở vị trí i.
function nhom(s, i) {
  while (s[i] === ' ') i++;
  if (s[i] !== '{') {
    const m = /^(\d|\\[a-zA-Z]+|.)/.exec(s.slice(i));
    return [m ? m[0] : '', i + (m ? m[0].length : 0)];
  }
  let sau = 0;
  for (let j = i; j < s.length; j++) {
    if (s[j] === '{') sau++;
    else if (s[j] === '}' && --sau === 0) return [s.slice(i + 1, j), j + 1];
  }
  return ['', s.length];
}

function doiLenh(s) {
  let out = '';
  for (let i = 0; i < s.length; ) {
    let m;
    if ((m = /^\\[dt]?frac(?![a-zA-Z])/.exec(s.slice(i)))) {
      const [a, j] = nhom(s, i + m[0].length);
      const [b, k] = nhom(s, j);
      out += `((${doiLenh(a)})/(${doiLenh(b)}))`;
      i = k;
    } else if ((m = /^\\sqrt(?![a-zA-Z])/.exec(s.slice(i)))) {
      const [a, j] = nhom(s, i + m[0].length);
      out += `R(${doiLenh(a)})`;
      i = j;
    } else if ((m = /^C_(?=\{|\d)/.exec(s.slice(i)))) {
      const [n, j] = nhom(s, i + 2);
      if (s[j] !== '^') { out += 'C_'; i += 2; continue; }
      const [k, l] = nhom(s, j + 1);
      out += `T(${doiLenh(n)},${doiLenh(k)})`;
      i = l;
    } else if (s[i] === '^') {
      const [a, j] = nhom(s, i + 1);
      out += `**(${doiLenh(a)})`;
      i = j;
    } else if (s[i] === '{') {
      const [a, j] = nhom(s, i);
      out += `(${doiLenh(a)})`;
      i = j;
    } else out += s[i++];
  }
  return out;
}

/** Giá trị số của một vế LaTeX; null nếu không phải biểu thức toàn số. */
export function giaTriVe(tex) {
  let s = tex
    .replace(/\\[,;:! ]|\\left|\\right|\\[bB]ig[lr]?(?![a-zA-Z])|\\q?quad(?![a-zA-Z])|~/g, ' ')
    .replace(/\\\{/g, '(').replace(/\\\}/g, ')')
    .replace(/\\(times|cdot)(?![a-zA-Z])/g, '*')
    .replace(/(\d)\\%/g, '($1/100)')
    .replace(/−/g, '-')
    .trim()
    .replace(/[.,;:]+$/, '');
  s = doiLenh(s).replace(/\s+/g, ' ').trim();
  s = s.replace(/\[/g, '(').replace(/\]/g, ')').replace(/\|([^|]+)\|/g, 'A($1)');
  s = s.replace(/([\d)])\s*(?=[(RTA])/g, '$1*').replace(/\)\s*(?=\d)/g, ')*');
  if (!/\d/.test(s) || !/^(?:\d+(?:\.\d+)?|\*\*|[-+*/(), RTA])+$/.test(s)) return null;
  try {
    const v = Function('R', 'T', 'A', `"use strict"; return (${s.replace(/(^|[(*/,])\s*-\s*(\d+(?:\.\d+)?)\s*\*\*/g, '$1-1*$2**')});`)(Math.sqrt, to_hop, Math.abs);
    return Number.isFinite(v) ? v : null;
  } catch {
    return null;
  }
}

const soTran = (tex) => /^\s*-?\s*(\d+(?:\.\d+)?)\s*[.,;:]?\s*$/.exec(tex.replace(/\\[,;! ]/g, '').replace(/−/g, '-'));
const chuSo = (m) => (m[1].split('.')[1] ?? '').length;

/** Các cặp vế không khớp trong một đoạn Markdown có công thức. */
export function loiSoTrungGian(van) {
  const kq = [];
  let doan;
  try {
    doan = tachToan(String(van));
  } catch {
    return kq; // công thức hỏng đã có kiểm KaTeX báo
  }
  for (const d of doan) {
    if (d.tex === undefined) continue;
    // Tách các chuỗi đẳng thức độc lập: ≈, →, ;, \quad, so sánh đều ngắt chuỗi.
    for (const chuoi of d.tex.split(/\\approx|\\to(?![a-zA-Z])|\\Rightarrow|\\q?quad|\\\\|;(?!\})|\\le(?![a-zA-Z])|\\ge(?![a-zA-Z])|\\ne(?![a-zA-Z])|<|>/)) {
      const ve = chuoi.split('=');
      for (let i = 0; i + 1 < ve.length; i++) {
        const a = giaTriVe(ve[i]), b = giaTriVe(ve[i + 1]);
        if (a == null || b == null) continue;
        const ma = soTran(ve[i]), mb = soTran(ve[i + 1]);
        const k = mb ? chuSo(mb) : ma ? chuSo(ma) : null;
        const sai = k == null ? Math.abs(a - b) > 1e-6 * Math.max(1, Math.abs(a)) : Math.abs(a - b) > 0.5 * 10 ** -k * (1 + 1e-7);
        if (sai) kq.push(`"${ve[i].trim()} = ${ve[i + 1].trim()}" nhưng bấm máy ra ${+(mb || !ma ? a : b).toFixed((k ?? 4) + 2)}`);
      }
    }
  }
  return kq;
}
