// DOM giả tối thiểu để chạy các trang (src/app/views) trong Node, không cần trình duyệt.
// append/replaceChildren làm đúng như DOM thật: thứ gì không phải Node thì đổi thành chữ bằng String(x),
// nên một mảng lọt vào sẽ hiện ",[object HTMLDivElement]," giống trên trình duyệt.

export class Node {
  constructor() {
    this.parentNode = null;
    this.childNodes = [];
  }
  get textContent() {
    return this.childNodes.map((c) => c.textContent).join('');
  }
  set textContent(v) {
    this.replaceChildren(String(v));
  }
  append(...con) {
    for (const c of con) {
      const n = c instanceof Node ? c : new Text(String(c));
      n.remove();
      n.parentNode = this;
      this.childNodes.push(n);
    }
  }
  replaceChildren(...con) {
    for (const c of this.childNodes) c.parentNode = null;
    this.childNodes = [];
    this.append(...con);
  }
  remove() {
    if (!this.parentNode) return;
    const ds = this.parentNode.childNodes;
    ds.splice(ds.indexOf(this), 1);
    this.parentNode = null;
  }
}

export class Text extends Node {
  constructor(s) {
    super();
    this.data = s;
  }
  get textContent() {
    return this.data;
  }
}

const TEN_LOP = { h1: 'HTMLHeadingElement', h2: 'HTMLHeadingElement', h3: 'HTMLHeadingElement', div: 'HTMLDivElement', p: 'HTMLParagraphElement', a: 'HTMLAnchorElement', button: 'HTMLButtonElement', span: 'HTMLSpanElement' };

export class Element extends Node {
  constructor(tag) {
    super();
    this.tagName = tag.toUpperCase();
    this.attributes = {};
    this.style = {};
    this.nghe = {};
    this.id = '';
    this._html = null;
    const lop = new Set();
    this.classList = { add: (...x) => x.forEach((c) => lop.add(c)), remove: (...x) => x.forEach((c) => lop.delete(c)), contains: (c) => lop.has(c), toggle: (c, b = !lop.has(c)) => (b ? lop.add(c) : lop.delete(c), b) };
    Object.defineProperty(this, 'className', { get: () => [...lop].join(' '), set: (v) => (lop.clear(), String(v).split(/\s+/).filter(Boolean).forEach((c) => lop.add(c))) });
  }
  set innerHTML(v) {
    this.replaceChildren();
    this._html = String(v);
  }
  get innerHTML() {
    return this._html ?? '';
  }
  get textContent() {
    // innerHTML chỉ là chuỗi đã soạn sẵn (Markdown, KaTeX), bỏ thẻ cho dễ so.
    return this._html != null ? this._html.replace(/<[^>]*>/g, '') : super.textContent;
  }
  set textContent(v) {
    this._html = null;
    super.textContent = v;
  }
  setAttribute(k, v) {
    this.attributes[k] = String(v);
  }
  getAttribute(k) {
    return this.attributes[k] ?? null;
  }
  addEventListener(loai, f) {
    (this.nghe[loai] ??= []).push(f);
  }
  removeEventListener(loai, f) {
    this.nghe[loai] = (this.nghe[loai] ?? []).filter((g) => g !== f);
  }
  click() {
    if (this.disabled) return;
    for (const f of this.nghe.click ?? []) f({ target: this, currentTarget: this, preventDefault() {}, stopPropagation() {} });
  }
  focus() {}
  scrollIntoView() {}
  querySelectorAll(sel) {
    // Chỉ hỗ trợ ".lop" và "tên-thẻ".
    const khop = sel.startsWith('.') ? (e) => e.classList.contains(sel.slice(1)) : (e) => e.tagName === sel.toUpperCase();
    const kq = [];
    const di = (n) => n.childNodes.forEach((c) => c instanceof Element && (khop(c) && kq.push(c), di(c)));
    di(this);
    return kq;
  }
  querySelector(sel) {
    return this.querySelectorAll(sel)[0] ?? null;
  }
  toString() {
    return `[object ${TEN_LOP[this.tagName.toLowerCase()] ?? 'HTMLElement'}]`;
  }
}

/** Cài DOM giả vào globalThis. docFile(duongDan) trả nội dung file cho fetch. */
export function caiDomGia(docFile) {
  const body = new Element('body');
  const kho = new Map();
  Object.assign(globalThis, {
    Node,
    document: {
      body,
      activeElement: null,
      createElement: (t) => new Element(t),
      createTextNode: (s) => new Text(s),
      addEventListener() {},
      removeEventListener() {},
      querySelector: (s) => body.querySelector(s),
    },
    localStorage: { getItem: (k) => kho.get(k) ?? null, setItem: (k, v) => kho.set(k, String(v)), removeItem: (k) => kho.delete(k) },
    fetch: async (duongDan) => {
      try {
        const s = docFile(duongDan);
        return { ok: true, status: 200, json: async () => JSON.parse(s) };
      } catch {
        return { ok: false, status: 404, json: async () => null };
      }
    },
    scrollTo() {},
  });
  globalThis.window = globalThis;
  if (!globalThis.location) globalThis.location = { hash: '' };
  return { body, main: new Element('main') };
}
