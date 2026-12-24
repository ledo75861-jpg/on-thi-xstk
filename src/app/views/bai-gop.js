// Bài gộp: nhóm 2–4 câu dùng chung một bộ số liệu, đi theo thứ tự nhận diện → điều kiện → tính → kết luận.
// Danh sách theo khối; "Làm bài tiếp theo" chọn bài sai lần trước, rồi bài chưa làm có nhiều dạng chưa vững nhất.
import { h, xoaVa, them } from '../ui.js';
import { md, mdDong } from '../md.js';
import { layBaiGop } from '../du-lieu.js';
import { trangThaiCau, ghiCau } from '../tien-do.js';
import { chonBaiGop } from '../chon-luot.js';
import { deCau, phuongAnTracNghiem, hopKetQua } from '../cau-hoi.js';
import { moTheTrongHop, nutBaoLoi, dongNguon, nutCongCu } from '../hop-the.js';
import { chonBienThe } from './luyen.js';
import { dsDang, mucDang, bangDang } from '../muc-dang.js';

export const TEN_BUOC = { 'nhan-dien': 'Nhận diện', 'dieu-kien': 'Kiểm tra điều kiện', tinh: 'Tính', 'ket-luan': 'Kết luận' };

export function khoiSoLieu(g, iBt, tuCau, denCau) {
  return h(
    'div.so-lieu',
    h('div.so-lieu-nhan', tuCau != null ? `Câu ${tuCau} đến câu ${denCau} dùng chung số liệu sau` : 'Số liệu chung', g.tieu_de ? h('span', { html: ' · ' + mdDong(g.tieu_de) }) : null),
    h('div', { html: md(g.so_lieu[iBt]) }),
    h('div.chip-hang', g.chuong.map((m) => h('span.chip', m.toUpperCase()))),
  );
}

export async function dsBaiGop(main, { index }) {
  const { bai } = await layBaiGop();
  const tiepTheo = chonBaiGop(bai, dsDang(index), trangThaiCau, index.luyen_tap);
  them(main,
    h(
      'div.doc',
      h('h1', 'Bài gộp'),
      h('p', 'Mỗi bài là một nhóm 2–4 câu dùng chung số liệu, nối nhiều chương như đề thật. Làm lần lượt: nhận diện dạng bài, kiểm tra điều kiện, tính, rồi kết luận. Bài có câu sai sẽ quay lại trước, rồi tới bài thuộc những dạng bạn chưa vững.'),
      bai.length ? h('div.hang-nut', h('a.nut.nut-chinh.nut-to', { href: `#/bai-gop/${tiepTheo.id}` }, 'Làm bài tiếp theo')) : h('p.thong-bao', 'Chưa có bài gộp. Bài gộp của mỗi khối được soạn sau khi các chương của khối đó xong.'),
    ),
    Object.entries(index.ten_khoi).map(([k, ten]) => {
      const ds = bai.filter((g) => g.khoi === k);
      if (!ds.length) return null;
      return [
        h('h2', ten),
        h(
          'div.luoi',
          ds.map((g) => {
            const t = trangThaiCau(g.id);
            return h('a.o', { href: `#/bai-gop/${g.id}` }, h('div.o-so', `${g.cau.length} câu · ${g.chuong.map((m) => m.toUpperCase()).join(', ')}`), h('div.o-ten', { html: mdDong(g.tieu_de ?? g.id) }), h('div.o-dem', !t ? 'Chưa làm' : t.sai_gan ? 'Lần trước có câu sai' : 'Lần trước đúng hết'));
          }),
        ),
      ];
    }),
  );
}

export async function lamBaiGop(main, { index }, id) {
  const { bai } = await layBaiGop();
  const g = bai.find((x) => x.id === id);
  if (!g) throw new Error('Không có bài gộp này.');
  const iBt = chonBienThe(g.id, g.so_lieu.length);
  const vung = h('div');
  const soLieu = khoiSoLieu(g, iBt);
  const kq = [];
  const daVe = []; // câu đã mở, giữ nguyên phần tử để quay lại vẫn thấy đáp án và lời giải
  them(main, h('div.doc', h('div.hang-nut', { style: { justifyContent: 'space-between' } }, h('a.phu.nho', { href: '#/bai-gop' }, '← Bài gộp'), h('span', nutCongCu(index))), soLieu, vung));

  // Mỗi lúc chỉ hiện một câu: câu mới thay đúng chỗ câu cũ, số liệu chung vẫn ở trên.
  function hien(k) {
    const el = (daVe[k] ??= veCau(k));
    xoaVa(vung, el);
    // Số liệu và câu vừa một màn hình thì cuộn để thấy cả hai, không thì đưa câu lên đầu màn hình.
    const caoDau = document.querySelector('.dau')?.offsetHeight ?? 0;
    const vua = soLieu.offsetHeight + el.offsetHeight + caoDau + 24 <= window.innerHeight;
    (vua ? soLieu : el).scrollIntoView({ block: 'start' });
    el.focus({ preventScroll: true });
  }

  function veCau(k) {
    const c = g.cau[k];
    const bt = c.bt[iBt];
    const vungKq = h('div');
    const tl = phuongAnTracNghiem(bt, (dung, p) => {
      ghiCau(c.id, dung, { bienThe: iBt });
      kq.push({ c, dung });
      xoaVa(
        vungKq,
        hopKetQua(dung, bt),
        h('div.hang-nut', c.the ? h('button.nut', { type: 'button', onclick: () => moTheTrongHop(c.the) }, 'Xem lại thẻ') : null, nutBaoLoi(index.bao_loi, c, { de: bt.de, chon: p.chon })),
        dongNguon(c, g.nguon),
      );
      if (k + 1 < g.cau.length) them(vungKq, h('div.day-hanh-dong', h('button.nut.nut-chinh', { type: 'button', onclick: () => hien(k + 1) }, 'Câu tiếp')));
      else xong(vungKq);
    });
    return h(
      'div.cau-thi.cau-gop',
      { tabindex: '-1' },
      h(
        'div.cau-thi-so',
        `Câu ${k + 1}/${g.cau.length} · ${TEN_BUOC[c.buoc] ?? c.buoc}`,
        k > 0 ? h('button.nut.nut-nhat', { type: 'button', onclick: () => hien(k - 1) }, '← Xem lại câu trước') : null,
      ),
      deCau(bt),
      tl.el,
      vungKq,
    );
  }
  function xong(vungKq) {
    const dung = kq.every((x) => x.dung);
    const cacDang = dsDang(index).filter((d) => g.cau.some((c) => c.dang_bai === d.ma));
    ghiCau(g.id, dung, { bienThe: iBt });
    them(vungKq,
      h(
        'div.thong-bao',
        h('p', h('strong', `Đúng ${kq.filter((x) => x.dung).length}/${kq.length} câu.`), dung ? '' : ' Bài này sẽ quay lại ở lần sau.'),
        // Chỉ hiện dạng khi làm xong cả bài: tên dạng có thể lộ đáp án của câu sau (vd dùng z hay t).
        bangDang(
          cacDang.map((d) => {
            const lam = kq.filter((x) => x.c.dang_bai === d.ma);
            return { dang: d, muc: mucDang(index, d), them: `${lam.filter((x) => x.dung).length}/${lam.length}` };
          }),
          'Đúng bài này',
        ),
        h('div.hang-nut', h('a.nut', { href: '#/bai-gop' }, 'Danh sách bài'), h('button.nut.nut-chinh', { type: 'button', onclick: () => (location.hash = `#/bai-gop/${chonBaiGop(bai.filter((x) => x.id !== g.id), dsDang(index), trangThaiCau, index.luyen_tap)?.id ?? g.id}`) }, 'Bài tiếp theo')),
      ),
    );
  }
  xoaVa(vung, (daVe[0] = veCau(0)));
}
