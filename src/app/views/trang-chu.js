import { h, them } from '../ui.js';
import { viTriHoc } from '../tien-do.js';
import { demVung } from '../muc-dang.js';

/** Chương soạn trước khi có slide: ghi rõ trên trang. */
export const ghiChuSlide = (ch) => (ch.doi_chieu_slide === false ? h('p.thong-bao.canh', 'Chương này soạn theo đề cương và giáo trình, chưa đối chiếu slide của môn.') : null);

export async function trangChu(main, { index, maChuong }) {
  const dangHoc = index.chuong.find((c) => c.ma === maChuong);
  const tt = index.thi_thu;
  const soGop = Object.values(index.bai_gop).reduce((a, b) => a + b, 0);
  them(main,
    h(
      'div.doc',
      h('h1', `Ôn thi ${index.mon.ten}`),
      h(
        'p.phu',
        `Môn ${index.mon.ma}, ${index.mon.truong}. Thi cuối kỳ trắc nghiệm ${tt.so_cau} câu, 5 phương án, ${tt.thoi_gian_phut} phút; sai trừ 25% điểm câu, bỏ trống 0 điểm. Học từng thẻ, luyện mỗi lượt ${index.luyen_tap.so_cau_moi_luot} câu, làm bài gộp nhiều câu dùng chung số liệu, mở bảng tra ngay tại câu hỏi, rồi làm đề thi thử.`,
      ),
      dangHoc
        ? h('div.hang-nut', h('a.nut.nut-chinh.nut-to', { href: `#/${dangHoc.ma}/hoc/${viTriHoc(dangHoc.ma)}` }, `Học tiếp chương ${dangHoc.so}`), h('a.nut.nut-to', { href: `#/${dangHoc.ma}/luyen` }, 'Luyện 1 lượt'))
        : h('div.thong-bao', 'Chưa có chương nào. Nội dung đang được soạn.'),
    ),
    ...(index.chuong.length ? [h('h2', 'Các chương')] : []),
    h(
      'div.luoi',
      index.chuong.map((c) => {
        const vung = demVung(index, c);
        return h(
          'a.o',
          { href: `#/${c.ma}/hoc` },
          h('div.o-so', `Chương ${c.so}`),
          h('div.o-ten', c.ten),
          h('div.o-dem', `${c.so_the} thẻ · ${c.so_cau} câu luyện${c.doi_chieu_slide ? '' : ' · chưa đối chiếu slide'}`),
          h('div.tien-do', { style: { margin: '10px 0 0' } }, h('div.thanh', h('span', { style: { width: (c.dang.length ? Math.round((vung / c.dang.length) * 100) : 0) + '%' } })), h('span', `vững ${vung}/${c.dang.length} dạng`)),
        );
      }),
    ),
    h('h2', 'Bài gộp'),
    h('p', soGop ? `${soGop} bài: ${Object.entries(index.bai_gop).filter(([, n]) => n).map(([k, n]) => `${index.ten_khoi[k] ?? k} ${n}`).join(', ')}. ` : 'Bài gộp của mỗi khối có sau khi các chương của khối đó xong. ', h('a', { href: '#/bai-gop' }, 'Làm bài gộp')),
    h('h2', 'Thi thử'),
    h('p', index.so_de_thi ? `${index.so_de_thi} đề, mỗi đề ${tt.so_cau} câu trong ${tt.thoi_gian_phut} phút. ` : 'Đề thi thử có khi các chương soạn đủ phần để riêng. ', tt.ghi_chu, ' ', h('a', { href: '#/thi' }, 'Xem đề thi thử')),
  );
}
