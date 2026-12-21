// Markdown + công thức KaTeX → HTML. Không cho HTML thô trong nội dung.
// Công thức tách ra trước (src/core/toan.js) để Markdown không làm hỏng dấu _ * trong công thức.
import { Marked } from 'marked';
import katex from 'katex';
import { tachToan } from '../core/toan.js';

const marked = new Marked({
  gfm: true,
  breaks: false,
  renderer: {
    html(token) {
      return esc(token.text ?? token.raw ?? '');
    },
    link(token) {
      const href = /^(https?:|#|mailto:)/.test(token.href) ? token.href : '#';
      const ngoai = /^https?:/.test(href) ? ' target="_blank" rel="noopener"' : '';
      return `<a href="${esc(href)}"${ngoai}>${this.parser.parseInline(token.tokens)}</a>`;
    },
    image(token) {
      return `<img src="${esc(token.href)}" alt="${esc(token.text)}">`;
    },
  },
});

export function esc(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
}

function veToan(tex, dong) {
  try {
    return katex.renderToString(tex, { displayMode: dong, throwOnError: false, strict: 'ignore', output: 'html' });
  } catch {
    return `<code>${esc(tex)}</code>`;
  }
}

function lam(s, f) {
  let parts;
  try {
    parts = tachToan(s);
  } catch {
    return f(String(s ?? ''));
  }
  const tex = [];
  const chu = parts.map((p) => (p.chu != null ? p.chu : `KTX${tex.push(p) - 1}XTK`)).join('');
  return f(chu).replace(/KTX(\d+)XTK/g, (_, i) => veToan(tex[i].tex, tex[i].dong));
}

export const md = (s) => lam(s, (x) => marked.parse(x));
export const mdDong = (s) => lam(s, (x) => marked.parseInline(x));
