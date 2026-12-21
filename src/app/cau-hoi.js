// Vẽ một câu trắc nghiệm 5 phương án hoặc một ô điền số, và chấm (luyện tập).
import { h, them } from './ui.js';
import { md, mdDong } from './md.js';
import { thuTuPhuongAn, CHU } from '../core/luot-thi.js';
import { khopSo, NHAC_LAM_TRON } from '../core/so-sanh.js';

export { CHU };

export const deCau = (bt) => h('div.cau-de', { html: md(bt.de) });

/** Phương án đã xáo ("Các câu kia sai" luôn cuối). onTraLoi(dung, phuongAn) gọi một lần khi chọn. */
export function phuongAnTracNghiem(bt, onTraLoi) {
  const ds = thuTuPhuongAn(bt.pa).map((i) => bt.pa[i]);
  let xong = false;
  const nut = ds.map((p, i) =>
    h(
      'button.pa',
      { type: 'button', 'aria-keyshortcuts': `${CHU[i]} ${i + 1}`, onclick: () => chon(i) },
      h('span.phim', { 'aria-hidden': 'true' }, CHU[i]),
      h('span.nd', { html: mdDong(p.chon) }),
      h('span.dau-kq', { 'aria-hidden': 'true' }),
    ),
  );
  function chon(i) {
    if (xong || !nut[i]) return;
    xong = true;
    danhDau(nut, ds, i);
    onTraLoi(!!ds[i].dung, ds[i]);
  }
  return { el: h('div.phuong-an', { role: 'group', 'aria-label': 'Các phương án' }, nut), chon, soPhuongAn: ds.length };
}

/** Tô đúng/sai và hiện lỗi của mọi phương án sai. */
export function danhDau(nut, ds, chon) {
  ds.forEach((p, j) => {
    const b = nut[j];
    b.disabled = true;
    b.style.borderColor = '';
    const dau = b.querySelector('.dau-kq');
    if (p.dung) {
      b.classList.add('dung');
      dau.textContent = '✓';
    } else {
      if (j === chon) {
        b.classList.add('sai');
        dau.textContent = '✗';
      }
      them(b, h('span.vi-sao', p.loi ? h('b', p.loi + '. ') : null, h('span', { html: mdDong(p.vi_sao) })));
    }
  });
}

/** Ô điền số. onTraLoi(dung, giaTriGo) gọi một lần. */
export function oDien(bt, saiSo, onTraLoi) {
  const input = h('input', { type: 'text', inputmode: 'decimal', autocomplete: 'off', spellcheck: 'false', 'aria-label': 'Đáp số', placeholder: 'Gõ đáp số, vd 0.1234' });
  let xong = false;
  const nut = h('button.nut.nut-chinh', { type: 'button', onclick: () => nop() }, 'Kiểm tra');
  function nop() {
    if (xong) return;
    if (!input.value.trim()) return input.focus();
    xong = true;
    input.readOnly = true;
    nut.disabled = true;
    onTraLoi(khopSo(input.value, bt.dap_an, saiSo), input.value);
  }
  input.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') {
      e.preventDefault();
      e.stopPropagation();
      nop();
    }
  });
  return { el: h('div', h('p.phu', NHAC_LAM_TRON), h('div.o-dien', input, nut)), nop, input };
}

export function hopKetQua(dung, bt, { traLoi, loai, chuaTraLoi } = {}) {
  return h(
    'div.ket-qua',
    { class: dung ? 'dung' : 'sai', role: 'status' },
    h('div.ket-qua-dau', h('span', { 'aria-hidden': 'true' }, dung ? '✓' : '✗'), dung ? 'Đúng' : chuaTraLoi ? 'Bỏ trống' : 'Chưa đúng'),
    loai === 'dien' ? h('p', 'Bạn trả lời: ', h('code', traLoi), '. Đáp số: ', h('code', bt.dap_an), ' (chấp nhận lệch tối đa 0.0005).') : null,
    h('div', { html: md(bt.giai_thich) }),
  );
}
