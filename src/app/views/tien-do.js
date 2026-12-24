// Trang Tiến độ: theo chương, mức vững từng dạng bài, kết quả thi thử, xuất/nhập file tiến độ.
import { h, them, xoaVa } from '../ui.js';
import { thongKeChuong, layTienDo, xuatFile, nhapFile, xoaHet } from '../tien-do.js';
import { mucDang, demVung, bangDang, cachTinhMuc } from '../muc-dang.js';

export async function trangTienDo(main, { index, maChuong }) {
  const td = layTienDo();
  const thongBao = h('div', { 'aria-live': 'polite' });
  const chonFile = h('input', {
    type: 'file',
    accept: 'application/json,.json',
    class: 'an-di',
    id: 'nhap-tien-do',
    onchange: async (e) => {
      const f = e.target.files[0];
      if (!f) return;
      try {
        await nhapFile(f);
        location.reload();
      } catch (err) {
        xoaVa(thongBao, h('p.thong-bao.loi', err.message));
      }
    },
  });
  them(main,
    h(
      'div.doc',
      h('h1', 'Tiến độ'),
      h('p.phu', 'Tiến độ chỉ lưu trong trình duyệt này. Xuất file để chuyển sang máy khác (ví dụ từ laptop sang điện thoại).'),
      h(
        'div.cuon-ngang',
        h(
          'table.bang',
          h('thead', h('tr', h('th', 'Chương'), h('th', 'Thẻ đã xem'), h('th', 'Tỷ lệ đúng'), h('th', 'Dạng đã vững'), h('th', 'Câu đang sai'))),
          h(
            'tbody',
            index.chuong.map((c) => {
              const tk = thongKeChuong(c.ma);
              return h('tr', h('td', h('a', { href: `#/${c.ma}/hoc` }, `${c.so}. ${c.ten}`)), h('td', `${tk.theXem}/${c.so_the}`), h('td', tk.tiLe == null ? 'chưa làm' : `${Math.round(tk.tiLe * 100)}%`), h('td', `${demVung(index, c)}/${c.dang.length}`), h('td', String(tk.sai)));
            }),
          ),
        ),
      ),
      h('h2', 'Mức vững theo dạng bài'),
      h('p.phu', cachTinhMuc(index), ' Khi luyện tập, dạng chưa vững ra nhiều câu hơn, dạng đã vững thỉnh thoảng ra lại một câu.'),
      index.chuong.map((c) =>
        h(
          'details.dang-chuong',
          { open: c.ma === maChuong },
          h('summary', `${c.so}. ${c.ten}`, h('span.phu.nho', ` vững ${demVung(index, c)}/${c.dang.length}`)),
          bangDang(
            c.dang.map((d) => {
              const muc = mucDang(index, d);
              return { dang: d, muc, them: `${muc.lam}/${d.cau.length}` };
            }),
            'Số câu đã làm',
          ),
        ),
      ),
      h('h2', 'Thi thử'),
      td.thi.length
        ? h(
            'div.cuon-ngang',
            h(
              'table.bang',
              h('thead', h('tr', h('th', 'Ngày'), h('th', 'Đề'), h('th', 'Điểm'), h('th', 'Đúng · sai · trống'), h('th', 'Theo phần'))),
              h('tbody', [...td.thi].reverse().map((t) => h('tr', h('td', new Date(t.ngay).toLocaleString('vi-VN')), h('td', t.de), h('td', h('strong', String(t.diem))), h('td', `${t.dung} · ${t.sai} · ${t.trong}`), h('td', Object.entries(t.theo_phan ?? {}).map(([m, [d, n]]) => `${m} ${d}/${n}`).join(' · '))))),
            ),
          )
        : h('p.phu', 'Chưa làm đề thi thử nào.'),
      h('h2', 'Chuyển tiến độ'),
      h(
        'div.hang-nut',
        h('button.nut', { type: 'button', onclick: xuatFile }, 'Xuất file tiến độ'),
        h('label.nut', { for: 'nhap-tien-do', tabindex: 0, onkeydown: (e) => (e.key === 'Enter' || e.key === ' ') && chonFile.click() }, 'Nhập file tiến độ'),
        chonFile,
        h('button.nut.nut-nhat', { type: 'button', onclick: () => confirm('Xóa toàn bộ tiến độ trên trình duyệt này? Không hoàn tác được.') && (xoaHet(), location.reload()) }, 'Xóa tiến độ'),
      ),
      h('p.phu.nho', 'Nhập file sẽ gộp với tiến độ đang có: mỗi câu giữ kết quả làm gần nhất.'),
      thongBao,
    ),
  );
}
