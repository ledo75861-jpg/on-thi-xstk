// Hộp thoại "Xem lại thẻ", "Bảng tra", nút "Báo lỗi câu này", phần nguồn hiện sau khi trả lời.
import { h, them } from './ui.js';
import { timThe, layChuong } from './du-lieu.js';
import { veThe } from './the.js';
import { veBangTra } from './bang-tra.js';

function moHop(tieuDe, noiDung, rong = false) {
  const dong = h('button.nut-icon', { type: 'button', 'aria-label': 'Đóng' }, '✕');
  const hop = h('dialog', { 'aria-label': tieuDe, class: rong ? 'rong' : null }, h('div.hop-dau', h('strong', tieuDe), dong), h('div.hop-than', noiDung));
  dong.onclick = () => hop.close();
  hop.addEventListener('close', () => hop.remove());
  hop.addEventListener('click', (e) => {
    if (e.target === hop) hop.close();
  });
  them(document.body, hop);
  hop.showModal();
}

export async function moTheTrongHop(idThe) {
  if (!idThe) return;
  const t = await timThe(idThe);
  if (!t) return;
  const ch = await layChuong(idThe.split('-')[0]);
  moHop('Xem lại thẻ', veThe(t, { tenMuc: ch.muc[t.muc] }));
}

export async function moBangTra() {
  moHop('Bảng tra', await veBangTra(), true);
}

/** Nút "Bảng tra" (và "File công thức" nếu có) đặt ngay tại câu hỏi. */
export function nutCongCu(index) {
  return [
    h('button.nut.nut-nhat', { type: 'button', onclick: moBangTra }, 'Bảng tra'),
    index.file_cong_thuc ? h('a.nut.nut-nhat', { href: index.file_cong_thuc, target: '_blank', rel: 'noopener' }, 'File công thức') : null,
  ];
}

export function nutBaoLoi(baoLoi, c, traLoi) {
  let href = null;
  try {
    if (baoLoi?.form_url) {
      const url = new URL(baoLoi.form_url);
      if (baoLoi.truong_ma_cau) url.searchParams.set(baoLoi.truong_ma_cau, c.id);
      href = url.href;
    } else if (baoLoi?.github_repo) {
      const url = new URL(`https://github.com/${baoLoi.github_repo}/issues/new`);
      url.searchParams.set('title', `Báo lỗi câu ${c.id}`);
      url.searchParams.set('body', `Mã câu: ${c.id}\nĐề: ${traLoi?.de ?? ''}\nMình chọn: ${traLoi?.chon ?? ''}\n\nLỗi là gì:\n`);
      href = url.href;
    }
  } catch {
    return null;
  }
  return href ? h('a.nut.nut-nhat', { href, target: '_blank', rel: 'noopener' }, 'Báo lỗi câu này') : null;
}

/** Nguồn và mã câu: chỉ hiện sau khi trả lời. */
export function dongNguon(c, nguon = c.nguon) {
  return h(
    'div.nguon',
    'Nguồn: ',
    nguon.mo_ta,
    nguon.dap_an_goc ? ` · đáp án đề gốc: ${nguon.dap_an_goc}` : '',
    ` · Mã câu: ${c.id}`,
    nguon.ghi_chu_dap_an_goc ? h('p.thong-bao.canh', h('strong', 'Đáp án gốc sai: '), nguon.ghi_chu_dap_an_goc) : null,
  );
}
