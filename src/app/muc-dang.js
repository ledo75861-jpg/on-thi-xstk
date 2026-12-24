// Hiện mức vững của dạng bài (Luyện tập, Bài gộp, Trang chủ, Tiến độ).
import { h } from './ui.js';
import { trangThaiCau } from './tien-do.js';
import { mucVung, TEN_MUC } from '../core/muc-vung.js';

export const dsDang = (index) => index.chuong.flatMap((c) => c.dang);
export const mucDang = (index, d) => mucVung(d.cau, trangThaiCau, index.luyen_tap.muc_vung);
export const demVung = (index, ch) => ch.dang.filter((d) => mucDang(index, d).muc === 'vung').length;

export const nhanMuc = (m) => h('span.chip.chip-muc', { class: `muc-${m.muc}` }, TEN_MUC[m.muc], m.xet ? ` · đúng ${m.dung}/${m.xet}` : null);

/** Một câu nói cách tính mức vững, đặt cạnh bảng mức vững. */
export function cachTinhMuc({ luyen_tap: { muc_vung: m } }) {
  return `Mỗi dạng xét ${m.so_cau_xet} câu bạn làm gần đây nhất, câu làm nhiều lần thì tính lần cuối. Đúng từ ${m.vung} câu là vững, đúng ${m.tam_on} câu là tạm ổn, còn lại là chưa vững (kể cả khi mới làm vài câu).`;
}

/** Bảng các dạng: hang = [{ dang, muc, them }], cotThem là tên cột cuối. */
export function bangDang(hang, cotThem) {
  return h(
    'table.bang.bang-dang',
    h('thead', h('tr', h('th', 'Dạng bài'), h('th', 'Mức vững'), h('th', cotThem))),
    h('tbody', hang.map(({ dang, muc, them }) => h('tr', h('td', dang.ten), h('td', nhanMuc(muc)), h('td', them)))),
  );
}
