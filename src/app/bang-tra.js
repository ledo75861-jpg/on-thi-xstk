// Bảng tra chuẩn, Student, Fisher α = 5% (dữ liệu: data/bang-tra.json, sinh bằng tools/bang-tra/tao.py).
// Dùng ở trang Bảng tra và hộp "Bảng tra" ngay tại câu hỏi (cả trong thi thử).
import { h } from './ui.js';
import { layBangTra } from './du-lieu.js';

const nhanN = (n) => (n === 'inf' ? '∞' : n);

function bangChuan(z) {
  // Hàng: x đến 1 chữ số thập phân; cột: chữ số thứ hai.
  const hang = [];
  for (let i = 0; i < z.x.length; i += 10) hang.push(i);
  return h(
    'div.cuon-ngang',
    h(
      'table.bang.bang-tra',
      h('caption', z.ham === 'cdf' ? 'Φ(x) = P(Z ≤ x). Với x âm: Φ(−x) = 1 − Φ(x).' : 'Φ₀(x) = P(0 ≤ Z ≤ x).'),
      h('thead', h('tr', h('th', 'x'), Array.from({ length: 10 }, (_, k) => h('th', '0.0' + k)))),
      h('tbody', hang.map((i) => h('tr', h('th', z.x[i].slice(0, -1)), Array.from({ length: 10 }, (_, k) => h('td', z.gia_tri[i + k] ?? ''))))),
    ),
  );
}

function bangT(t) {
  return h(
    'div.cuon-ngang',
    h(
      'table.bang.bang-tra',
      h('caption', 't_α(ν) với P(T > t_α(ν)) = α; hàng: bậc tự do ν, cột: α.'),
      h('thead', h('tr', h('th', 'ν \\ α'), t.alpha.map((a) => h('th', a)))),
      h('tbody', t.n.map((n, i) => h('tr', h('th', nhanN(n)), t.gia_tri[i].map((v) => h('td', v))))),
    ),
  );
}

function bangF(F, a) {
  return h(
    'div.cuon-ngang',
    h(
      'table.bang.bang-tra',
      h('caption', `f_${a}(ν₁, ν₂): cột ν₁ (bậc tự do tử số), hàng ν₂ (bậc tự do mẫu số).`),
      h('thead', h('tr', h('th', 'ν₂ \\ ν₁'), F.n1.map((n) => h('th', nhanN(n))))),
      h('tbody', F.n2.map((n, i) => h('tr', h('th', nhanN(n)), F.gia_tri[a][i].map((v) => h('td', v))))),
    ),
  );
}

export async function veBangTra() {
  const b = await layBangTra();
  const tab = [
    ['Chuẩn', () => bangChuan(b.z)],
    ['Student', () => bangT(b.t)],
    ...b.F.alpha.map((a) => [`Fisher α = ${a}`, () => bangF(b.F, a)]),
  ];
  const vung = h('div');
  const nut = tab.map(([ten, ve], i) =>
    h('button.nut', { type: 'button', role: 'tab', 'aria-selected': String(i === 0), onclick: () => chon(i) }, ten),
  );
  function chon(i) {
    nut.forEach((x, j) => x.setAttribute('aria-selected', String(i === j)));
    vung.replaceChildren(tab[i][1]());
  }
  chon(0);
  return h(
    'div.bang-tra-goc',
    h('div.hang-nut', { role: 'tablist' }, nut),
    h(
      'p.phu.nho',
      'Quy ước của đề: phân vị lấy giá trị chính xác rồi làm tròn 2 chữ số thập phân theo chữ số thứ ba (t = 2.131 → 2.13). ',
      'Phân vị chuẩn hay dùng: ',
      Object.entries(b.z.phan_vi).map(([a, v]) => `z_${a} = ${v}`).join(', '),
      '.',
    ),
    b.da_doi_chieu ? null : h('p.thong-bao.canh', 'Bảng chuẩn chưa đối chiếu với bảng (1a), (1b) của môn.'),
    vung,
  );
}
