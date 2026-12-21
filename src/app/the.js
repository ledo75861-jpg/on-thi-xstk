// Vẽ một thẻ học (dùng ở phần Học và hộp "Xem lại thẻ").
import { h } from './ui.js';
import { md, mdDong } from './md.js';

export const TEN_LOAI = { 'khai-niem': 'Khái niệm', bay: 'Bẫy hay gặp', 'dieu-kien': 'Điều kiện áp dụng', 'noi-phan': 'Nối các phần', 'vi-du': 'Ví dụ', 'tom-tat': 'Tóm tắt' };

export function veThe(t, { tenMuc } = {}) {
  return h(
    'article.the',
    h(
      'div.the-dau',
      h('h2', { html: mdDong(t.tieu_de) }),
      h('div.the-nhan', h('b', TEN_LOAI[t.loai] ?? t.loai), h('span', `Mục ${t.muc}${tenMuc ? '. ' + tenMuc : ''}`), t.chuong_lien_quan ? h('span.chip', t.chuong_lien_quan.map((m) => m.toUpperCase()).join(' + ')) : null),
    ),
    t.khoi.map((k) => {
      if (k.bay !== undefined)
        return h('div.bay', h('div.bay-tieu-de', h('span', { 'aria-hidden': 'true' }, '⚠'), h('span', { html: mdDong(k.bay) })), h('div', { html: md(k.md) }));
      if (k.hinh !== undefined)
        return h(
          'figure',
          // Hai bản hình (sáng/tối); CSS chỉ hiện bản khớp giao diện đang chọn.
          h('img.hinh-sang', { src: k.hinh, alt: k.chu_thich, loading: 'lazy' }),
          h('img.hinh-toi', { src: k.hinh_toi, alt: k.chu_thich, loading: 'lazy' }),
          h('figcaption', { html: mdDong(k.chu_thich) }),
        );
      if (k.vi_sao !== undefined) return h('details.vi-sao-the', h('summary', 'Vì sao?'), h('div', { html: md(k.vi_sao) }));
      if (k.nho !== undefined) return h('p.de-nho', 'Để nhớ: ', h('span', { html: mdDong(k.nho) }));
      return h('div.khoi', { html: md(k.md) });
    }),
    t.ky_hieu_khac ? h('p.so-cu', '📘 ', h('span', { html: mdDong(t.ky_hieu_khac) })) : null,
  );
}
