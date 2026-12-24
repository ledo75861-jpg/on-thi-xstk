// Phần Luyện tập một chương: mỗi lượt N câu (trắc nghiệm và điền số), chọn theo mức vững của từng dạng bài:
// dạng chưa vững ra nhiều, dạng đã vững ra ít. Câu sai lần trước quay lại trước (src/app/chon-luot.js).
import { h, thanhTienDo, dangGo, xoaVa, them } from '../ui.js';
import { chonLuot } from '../chon-luot.js';
import { layChuong } from '../du-lieu.js';
import { trangThaiCau, ghiCau, batDauLuot } from '../tien-do.js';
import { CHU, deCau, phuongAnTracNghiem, oDien, hopKetQua } from '../cau-hoi.js';
import { moTheTrongHop, nutBaoLoi, dongNguon, nutCongCu } from '../hop-the.js';
import { ghiChuSlide } from './trang-chu.js';
import { mdDong } from '../md.js';
import { mucDang, nhanMuc, bangDang, cachTinhMuc } from '../muc-dang.js';

export function chonBienThe(id, soBt) {
  const cu = trangThaiCau(id)?.bt;
  const ung = [...Array(soBt).keys()].filter((i) => soBt === 1 || i !== cu);
  return ung[Math.floor(Math.random() * ung.length)];
}

export async function luyen(main, { index, maChuong }) {
  const ch = await layChuong(maChuong);
  const cauHinh = index.luyen_tap;
  const dsDang = index.chuong.find((c) => c.ma === maChuong).dang;
  if (!ch.cau.length) {
    them(main, h('div.doc', h('h1', 'Luyện tập'), h('p.thong-bao', 'Chương này chưa có câu luyện tập.')));
    return;
  }
  const vung = h('div.doc');
  them(main, vung);
  let phim = null;
  const datPhim = (f) => {
    if (phim) document.removeEventListener('keydown', phim);
    phim = f;
    if (f) document.addEventListener('keydown', f);
  };

  function batDau() {
    batDauLuot();
    const luot = chonLuot(ch.cau, dsDang, trangThaiCau, cauHinh.so_cau_moi_luot, cauHinh).map((c) => ({ c, bt: chonBienThe(c.id, c.bt.length) }));
    const kq = [];
    let i = 0;

    function veCau() {
      const { c, bt: iBt } = luot[i];
      const bt = c.bt[iBt];
      let daTraLoi = false;
      const vungKq = h('div');
      const nutTiep = h('button.nut.nut-chinh.nut-to', { type: 'button', hidden: true, onclick: () => tiep() }, i === luot.length - 1 ? 'Xem kết quả lượt' : 'Câu tiếp', h('kbd.an-tren-dt', { 'aria-hidden': 'true', style: { marginLeft: '4px' } }, 'Enter'));
      const xong = (dung, chon) => {
        daTraLoi = true;
        ghiCau(c.id, dung, { bienThe: iBt });
        const dang = dsDang.find((d) => d.ma === c.dang_bai);
        kq.push({ c, dung });
        xoaVa(
          vungKq,
          hopKetQua(dung, bt, { traLoi: chon, loai: c.loai }),
          c.ky_hieu_khac ? h('p.so-cu', '📘 ', h('span', { html: mdDong(c.ky_hieu_khac) })) : null,
          h(
            'div.hang-nut',
            c.the ? h('button.nut', { type: 'button', onclick: () => moTheTrongHop(c.the) }, 'Xem lại thẻ') : null,
            nutBaoLoi(index.bao_loi, c, { de: bt.de, chon }),
          ),
          // Tên dạng chỉ hiện sau khi trả lời, vì có câu hỏi đúng bước nhận diện dạng.
          h('p.dong-dang', 'Dạng: ', h('strong', dang.ten), ' ', nhanMuc(mucDang(index, dang))),
          dongNguon(c),
        );
        nutTiep.hidden = false;
        nutTiep.focus({ preventScroll: true });
      };
      const tl = c.loai === 'dien' ? oDien(bt, cauHinh.sai_so_dien, xong) : phuongAnTracNghiem(bt, (dung, p) => xong(dung, p.chon));
      xoaVa(
        vung,
        h('div.hang-nut', { style: { justifyContent: 'space-between' } }, h('span.phu.nho', `Chương ${ch.so} · Luyện tập`), h('span', h('span.chip', c.loai === 'dien' ? 'Điền số' : 'Trắc nghiệm'))),
        ghiChuSlide(ch),
        thanhTienDo(i, luot.length, `Câu ${i + 1}/${luot.length}`),
        deCau(bt),
        tl.el,
        h('div.hang-nut', nutCongCu(index)),
        c.loai === 'dien' ? null : h('p.phu.nho.an-tren-dt', 'Phím tắt: ', h('kbd', 'A'), '–', h('kbd', 'E'), ' (hoặc ', h('kbd', '1'), '–', h('kbd', '5'), ') để chọn, ', h('kbd', 'Enter'), ' để sang câu.'),
        vungKq,
        h('div.day-hanh-dong', nutTiep),
      );
      if (c.loai === 'dien') tl.input.focus({ preventScroll: true });
      datPhim((e) => {
        if (e.altKey || e.ctrlKey || e.metaKey || document.querySelector('dialog[open]')) return;
        const viTri = /^[1-5]$/.test(e.key) ? Number(e.key) - 1 : CHU.indexOf(e.key.toUpperCase());
        if (!daTraLoi && c.loai !== 'dien' && e.key.length === 1 && viTri >= 0 && !dangGo(e)) {
          e.preventDefault();
          tl.chon(viTri);
        } else if (daTraLoi && e.key === 'Enter') {
          if (['A', 'BUTTON', 'SUMMARY'].includes(document.activeElement?.tagName) && document.activeElement !== nutTiep) return;
          e.preventDefault();
          tiep();
        }
      });
    }

    function tiep() {
      i++;
      window.scrollTo(0, 0);
      if (i < luot.length) veCau();
      else ketThuc();
    }

    function ketThuc() {
      datPhim(null);
      const soDung = kq.filter((x) => x.dung).length;
      const sai = kq.filter((x) => !x.dung);
      const nutMoi = h('button.nut.nut-chinh.nut-to', { type: 'button', onclick: batDau }, 'Lượt mới');
      xoaVa(
        vung,
        h('h1', `Đúng ${soDung}/${kq.length} câu`),
        sai.length ? h('p', `Câu sai sẽ quay lại ở các lượt sau. Bấm vào câu để xem lại thẻ liên quan.`) : h('p', 'Không sai câu nào.'),
        sai.length ? h('ul', sai.map(({ c }) => h('li', h('button.nut.nut-nhat', { type: 'button', style: { minHeight: '44px', textAlign: 'left' }, disabled: !c.the, onclick: () => moTheTrongHop(c.the) }, `✗ ${c.id}${c.the ? ': xem lại thẻ' : ''}`)))) : null,
        h('h2', 'Các dạng vừa làm'),
        h('p.phu', 'Lượt sau, dạng chưa vững ra nhiều câu hơn, dạng đã vững ra ít.'),
        bangDang(
          dsDang
            .map((d) => ({ d, lam: kq.filter((x) => x.c.dang_bai === d.ma) }))
            .filter((x) => x.lam.length)
            .map(({ d, lam }) => ({ dang: d, muc: mucDang(index, d), them: `${lam.filter((x) => x.dung).length}/${lam.length}` })),
          'Đúng lượt này',
        ),
        h('p.phu.nho', cachTinhMuc(index), ' ', h('a', { href: '#/tien-do' }, 'Xem mọi dạng')),
        h('div.day-hanh-dong', h('a.nut.nut-to', { href: `#/${maChuong}/hoc` }, 'Về thẻ học'), nutMoi),
      );
      nutMoi.focus({ preventScroll: true });
    }
    veCau();
  }

  batDau();
  return () => datPhim(null);
}
