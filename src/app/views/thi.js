// Thi thử như đề thật: chỉ trắc nghiệm 5 phương án, số câu và thời gian trong config/site.yaml (22 câu, 70 phút).
// Chấm: đúng +1, sai −0.25, bỏ trống 0; quy về thang 10, tổng < 0 tính 0, làm tròn mức 0.5. Cho phép bỏ trống,
// cho bỏ chọn. Bảng tra mở được ngay trên trang. Nộp (hoặc hết giờ) mới chấm, rồi hiện đáp án và lời giải.
import { h, xoaVa, them } from '../ui.js';
import { md, mdDong } from '../md.js';
import { layThiThu } from '../du-lieu.js';
import { ghiThi, layTienDo } from '../tien-do.js';
import { CHU, deCau, danhDau } from '../cau-hoi.js';
import { xepLuot, tinhDiem } from '../../core/luot-thi.js';
import { moTheTrongHop, nutBaoLoi, dongNguon, nutCongCu } from '../hop-the.js';
import { khoiSoLieu, TEN_BUOC } from './bai-gop.js';

const KHOA_DANG_LAM = 'xstk-thi-dang-lam';
// Cách xếp lượt gần nhất của từng đề (biến thể, chữ cái đáp án đúng), để lượt sau xếp khác đi.
const KHOA_LUOT_TRUOC = 'xstk-thi-luot-truoc';

const moTaCham = (tt) => `đúng +${tt.cham.dung}, sai ${tt.cham.sai}, bỏ trống ${tt.cham.bo_trong}`;

export async function dsThi(main) {
  const thi = await layThiThu();
  const daLam = layTienDo().thi;
  const dangLam = JSON.parse(localStorage.getItem(KHOA_DANG_LAM) || 'null');
  const tt = thi.cau_hinh;
  them(main,
    h(
      'div.doc',
      h('h1', 'Thi thử'),
      h('p', `Mỗi đề ${tt.so_cau} câu trắc nghiệm 5 phương án, làm trong ${tt.thoi_gian_phut} phút. Chấm như đề thật: ${moTaCham(tt)}; quy về thang ${tt.thang_diem}, tổng âm tính 0, làm tròn mức ${tt.lam_tron_diem}.`),
      h('p.thong-bao.canh', tt.ghi_chu, ' Các phần: ', tt.phan.map((p) => `${p.ten} ${p.so_cau} câu`).join(', '), '.'),
      h(
        'ul',
        h('li', 'Được bỏ trống; bấm lại phương án đã chọn để bỏ chọn. Bảng tra mở được ngay trên trang.'),
        h('li', 'Câu toàn số: chọn số gần kết quả của bạn nhất. Có "Các câu kia sai" thì số lệch không quá 0.0005 mới tính là đúng.'),
        h('li', 'Mỗi lần làm lại, thứ tự câu trong từng phần, thứ tự phương án và bộ số đều đổi.'),
        h('li', 'Câu trong đề thi thử không có ở phần luyện tập, và các đề không trùng câu nhau.'),
      ),
      dangLam ? h('p.thong-bao.canh', `Bạn đang làm dở đề ${dangLam.so}. `, h('a', { href: `#/thi/${dangLam.so}` }, 'Làm tiếp')) : null,
      thi.de.length ? null : h('p.thong-bao', 'Chưa đủ câu để ghép đề thi thử. Đề sẽ có khi các chương và bài gộp soạn xong phần để riêng.'),
    ),
    h(
      'div.luoi',
      thi.de.map((d) => {
        const ls = daLam.filter((x) => x.de === d.so);
        const tot = ls.length ? Math.max(...ls.map((x) => x.diem)) : null;
        return h('a.o', { href: `#/thi/${d.so}` }, h('div.o-so', `${tt.so_cau} câu · ${tt.thoi_gian_phut} phút`), h('div.o-ten', `Đề ${d.so}`), h('div.o-dem', tot == null ? 'Chưa làm' : `Đã làm ${ls.length} lần · cao nhất ${tot} điểm`));
      }),
    ),
  );
}

const dinhDangGio = (ms) => {
  const s = Math.max(0, Math.floor(ms / 1000));
  return `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
};

export async function lamThi(main, { index }, so) {
  const thi = await layThiThu();
  const de = thi.de.find((d) => d.so === so);
  if (!de) throw new Error('Không có đề này.');
  const tt = thi.cau_hinh;
  const timCau = (id) => thi.cau.find((c) => c.id === id);
  const timNhom = (id) => thi.nhom.find((g) => g.id === id);

  // Bài đang làm lưu lại: tải lại trang không mất bài.
  let bl = JSON.parse(localStorage.getItem(KHOA_DANG_LAM) || 'null');
  if (!bl || bl.so !== so) {
    if (bl && !confirm(`Bạn đang làm dở đề ${bl.so}. Bỏ bài đó để làm đề ${so}?`)) {
      location.hash = `#/thi/${bl.so}`;
      return;
    }
    const luotTruoc = JSON.parse(localStorage.getItem(KHOA_LUOT_TRUOC) || '{}');
    const x = xepLuot(de, timCau, timNhom, luotTruoc[so] ?? {});
    luotTruoc[so] = x.dauVet;
    localStorage.setItem(KHOA_LUOT_TRUOC, JSON.stringify(luotTruoc));
    bl = { so, batDau: Date.now(), muc: x.muc, bt: x.bt, thuTuPa: x.thuTuPa, tl: {} };
  }
  const luu = () => localStorage.setItem(KHOA_DANG_LAM, JSON.stringify(bl));
  luu();
  const hetGio = bl.batDau + tt.thoi_gian_phut * 60000;
  const dongHo = h('span.dong-ho', { role: 'timer', 'aria-label': 'Thời gian còn lại' });
  const daTraLoi = h('span.phu.nho');
  const nutNop = h('button.nut.nut-chinh', { type: 'button', onclick: () => nop(false) }, 'Nộp bài');
  const nutNopDuoi = h('button.nut.nut-chinh.nut-to', { type: 'button', onclick: () => nop(false) }, 'Nộp bài');
  let daNop = false;

  // Dựng danh sách câu theo thứ tự hiện, đánh số liên tục; bài gộp có khối số liệu chung đứng trước.
  const cauHien = [];
  const khoiHien = [];
  let soCau = 0;
  let phanTruoc = -1;
  for (const m of bl.muc) {
    if (m.phan !== phanTruoc) {
      const p = de.phan[m.phan];
      khoiHien.push(h('div.muc-thi', h('h2', { style: { margin: 0 } }, p.ten), h('span.phu', `${tt.phan.find((x) => x.khoi === p.khoi && x.ten === p.ten)?.so_cau ?? ''} câu`)));
      phanTruoc = m.phan;
    }
    if (m.cau) {
      const c = timCau(m.cau);
      khoiHien.push(veCau(c, c.bt[bl.bt[c.id]], ++soCau, null));
    } else {
      const g = timNhom(m.nhom);
      const tu = soCau + 1;
      khoiHien.push(khoiSoLieu(g, bl.bt[g.id], tu, tu + g.cau.length - 1));
      for (const c of g.cau) khoiHien.push(veCau(c, c.bt[bl.bt[g.id]], ++soCau, g));
    }
  }
  const capNhatDem = () => (daTraLoi.textContent = `${Object.keys(bl.tl).length}/${cauHien.length} câu`);

  function veCau(c, goc, stt, nhom) {
    const ds = bl.thuTuPa[c.id].map((i) => goc.pa[i]);
    const chon = (i) => {
      if (daNop) return;
      if (bl.tl[c.id] === i) delete bl.tl[c.id];
      else bl.tl[c.id] = i;
      luu();
      capNhatDem();
      nut.forEach((b, j) => {
        const co = bl.tl[c.id] === j;
        b.setAttribute('aria-pressed', String(co));
        b.style.borderColor = co ? 'var(--ink)' : '';
        b.querySelector('.dau-kq').textContent = co ? '●' : '';
      });
    };
    const nut = ds.map((p, i) =>
      h(
        'button.pa',
        { type: 'button', 'aria-pressed': String(bl.tl[c.id] === i), style: bl.tl[c.id] === i ? { borderColor: 'var(--ink)' } : {}, onclick: () => chon(i) },
        h('span.phim', CHU[i]),
        h('span.nd', { html: mdDong(p.chon) }),
        h('span.dau-kq', { 'aria-hidden': 'true' }, bl.tl[c.id] === i ? '●' : ''),
      ),
    );
    const el = h(
      'div.cau-thi',
      { id: 'cau-' + stt },
      h('div.cau-thi-so', `Câu ${stt}`, nhom ? h('span.phu.nho', ` · ${TEN_BUOC[c.buoc] ?? ''}`) : null),
      deCau(goc),
      h('div.phuong-an', nut),
    );
    cauHien.push({ c, bt: goc, ds, nut, el, nhom });
    return el;
  }

  const vungKq = h('div');
  them(main,
    h(
      'div.doc',
      { style: { maxWidth: '820px' } },
      h('div.thanh-thi', h('strong', `Đề thi thử ${so}`), daTraLoi, dongHo, h('span', nutCongCu(index)), nutNop),
      vungKq,
      khoiHien,
      h('div.day-hanh-dong', nutNopDuoi),
    ),
  );
  capNhatDem();

  const demGio = setInterval(() => {
    const con = hetGio - Date.now();
    dongHo.textContent = dinhDangGio(con);
    dongHo.classList.toggle('gap', con < 5 * 60000);
    if (con <= 0 && !daNop) nop(true);
  }, 1000);
  dongHo.textContent = dinhDangGio(hetGio - Date.now());

  function nop(tuDong) {
    if (daNop) return;
    if (!tuDong) {
      const chua = cauHien.filter((p) => bl.tl[p.c.id] == null).length;
      if (!confirm(chua ? `Còn ${chua} câu bỏ trống (bỏ trống được 0 điểm, không bị trừ). Nộp bài?` : 'Nộp bài?')) return;
    }
    daNop = true;
    clearInterval(demGio);
    nutNop.hidden = nutNopDuoi.hidden = dongHo.hidden = true;
    window.scrollTo(0, 0);
    let dung = 0;
    let sai = 0;
    const chiTiet = [];
    const theoPhan = {};
    for (const p of cauHien) {
      const chon = bl.tl[p.c.id];
      const ok = chon != null && !!p.ds[chon]?.dung;
      if (chon == null) chiTiet.push({ id: p.c.id, kq: 'trong' });
      else if (ok) (dung++, chiTiet.push({ id: p.c.id, kq: 'dung' }));
      else (sai++, chiTiet.push({ id: p.c.id, kq: 'sai' }));
      danhDau(p.nut, p.ds, chon);
      them(p.el,
        h('div.ket-qua', { class: ok ? 'dung' : 'sai' }, h('div.ket-qua-dau', ok ? '✓ Đúng' : chon == null ? '○ Bỏ trống' : '✗ Sai'), h('div', { html: md(p.bt.giai_thich) })),
        h(
          'div.hang-nut',
          p.c.the ? h('button.nut', { type: 'button', onclick: () => moTheTrongHop(p.c.the) }, 'Xem lại thẻ') : null,
          nutBaoLoi(index.bao_loi, p.c, { de: p.bt.de, chon: chon != null ? p.ds[chon].chon : '' }),
        ),
        dongNguon(p.c, p.nhom?.nguon ?? p.c.nguon),
      );
    }
    for (const m of bl.muc) {
      const ten = de.phan[m.phan].ten;
      const ids = m.cau ? [m.cau] : timNhom(m.nhom).cau.map((c) => c.id);
      theoPhan[ten] ??= [0, 0];
      for (const id of ids) {
        theoPhan[ten][1]++;
        if (chiTiet.find((x) => x.id === id)?.kq === 'dung') theoPhan[ten][0]++;
      }
    }
    const tong = cauHien.length;
    const d = tinhDiem({ dung, sai, tong }, tt.cham, tt.thang_diem, tt.lam_tron_diem);
    ghiThi({ de: so, diem: d.diem_tron, diem_chua_tron: +d.diem.toFixed(2), dung, sai, trong: tong - dung - sai, tong, theo_phan: theoPhan, chi_tiet: chiTiet, thoi_gian_ms: Date.now() - bl.batDau });
    localStorage.removeItem(KHOA_DANG_LAM);
    xoaVa(
      vungKq,
      h(
        'div.thong-bao',
        h('div.diem-lon', `${d.diem_tron} / ${tt.thang_diem}`),
        h('p', tuDong ? 'Hết giờ, đã tự nộp bài. ' : '', `Đúng ${dung}, sai ${sai}, bỏ trống ${tong - dung - sai} (trên ${tong} câu).`),
        h('p.phu', `Điểm thô ${dung} × ${tt.cham.dung} + ${sai} × (${tt.cham.sai}) = ${d.tho}; quy về thang ${tt.thang_diem}: ${d.diem.toFixed(2)}${d.tho < 0 ? ' (âm nên tính 0)' : ''}; làm tròn mức ${tt.lam_tron_diem}: ${d.diem_tron}.`),
        h('p.phu', 'Theo phần: ', Object.entries(theoPhan).map(([t, [a, b]]) => `${t} ${a}/${b}`).join(' · ')),
        h('div.hang-nut', h('a.nut', { href: '#/thi' }, 'Về danh sách đề'), h('a.nut', { href: '#/tien-do' }, 'Xem tiến độ')),
      ),
    );
  }
  return () => clearInterval(demGio);
}
