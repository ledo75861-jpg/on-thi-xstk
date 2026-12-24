// Chọn câu cho một lượt luyện tập và chọn bài gộp tiếp theo (hàm thuần, có test trong tests/web.test.mjs).
import { xao, thuTuPhuongAn } from '../core/luot-thi.js';
import { mucVung } from '../core/muc-vung.js';

export { xao, thuTuPhuongAn };

const lanCuoi = (t) => t?.lan_cuoi ?? 0;
const trongSoMuc = (muc, trongSo) => trongSo[muc] ?? trongSo.chua_vung; // dạng chưa làm tính như chưa vững

/**
 * Chọn n câu theo mức vững của từng dạng bài:
 *  1. câu sai ở lần làm trước quay lại trước, tối đa nửa lượt (câu sai lâu nhất trước);
 *  2. một câu của dạng đã vững, dạng lâu chưa làm nhất, để kiểm tra lại;
 *  3. chỗ còn lại chia theo trọng số: dạng chưa vững nhiều nhất, tạm ổn ít hơn, vững ít nhất.
 * Trong một dạng: câu chưa làm trước, rồi câu lâu chưa làm.
 * @param {Array<{id, dang_bai}>} ds câu của chương
 * @param {Array<{ma, cau: string[]}>} dang các dạng của chương (cau gồm cả câu trong bài gộp)
 */
export function chonLuot(ds, dang, trangThai, n, { muc_vung, trong_so }, rnd = Math.random) {
  const cuNhat = (a, b) => lanCuoi(trangThai(a.id)) - lanCuoi(trangThai(b.id));
  const nhom = xao(dang, rnd)
    .map((d) => {
      const cau = xao(ds.filter((c) => c.dang_bai === d.ma), rnd);
      const { muc } = mucVung(d.cau, trangThai, muc_vung);
      return {
        cau: [...cau.filter((c) => !trangThai(c.id)), ...cau.filter((c) => trangThai(c.id)).sort(cuNhat)],
        muc,
        trongSo: trongSoMuc(muc, trong_so),
        lanCuoi: Math.max(...d.cau.map((id) => lanCuoi(trangThai(id)))),
        daLay: 0,
      };
    })
    .filter((g) => g.cau.length);
  const chon = [];
  const lay = (g, c = g.cau[0]) => {
    g.cau.splice(g.cau.indexOf(c), 1);
    g.daLay++;
    chon.push(c);
  };

  const sai = nhom.flatMap((g) => g.cau.filter((c) => trangThai(c.id)?.sai_gan).map((c) => ({ g, c })));
  for (const { g, c } of sai.sort((a, b) => cuNhat(a.c, b.c)).slice(0, Math.floor(n / 2))) lay(g, c);

  const vung = nhom.filter((g) => g.muc === 'vung');
  if (vung.length && chon.length < n && !vung.some((g) => g.daLay)) lay(vung.reduce((a, b) => (b.lanCuoi < a.lanCuoi ? b : a)));

  while (chon.length < n) {
    const con = nhom.filter((g) => g.cau.length);
    if (!con.length) break;
    // Chia theo trọng số: dạng đã lấy k câu có phần còn lại là trọng số / (k + 1).
    lay(con.reduce((a, b) => (b.trongSo / (b.daLay + 1) > a.trongSo / (a.daLay + 1) ? b : a)));
  }
  return xao(chon, rnd);
}

/**
 * Bài gộp nên làm tiếp: bài có câu sai lần trước (lâu nhất trước) -> bài chưa làm -> bài đã làm đúng.
 * Trong hai nhóm sau, ưu tiên bài có nhiều câu thuộc dạng chưa vững.
 * @param {Array<{ma, cau: string[]}>} dang dạng của mọi chương
 */
export function chonBaiGop(bai, dang, trangThai, { muc_vung, trong_so }, rnd = Math.random) {
  const trongSo = new Map(dang.map((d) => [d.ma, trongSoMuc(mucVung(d.cau, trangThai, muc_vung).muc, trong_so)]));
  const canLuyen = (g) => g.cau.reduce((s, c) => s + (trongSo.get(c.dang_bai) ?? 0), 0) / g.cau.length;
  const yeuNhat = (ds) => xao(ds, rnd).sort((a, b) => canLuyen(b) - canLuyen(a))[0];
  const cuTruoc = (ds) => [...ds].sort((a, b) => lanCuoi(trangThai(a.id)) - lanCuoi(trangThai(b.id)));
  const sai = bai.filter((g) => trangThai(g.id)?.sai_gan);
  if (sai.length) return cuTruoc(sai)[0];
  const moi = bai.filter((g) => !trangThai(g.id));
  if (moi.length) return yeuNhat(moi);
  // Đã làm đúng hết: chỉ xét nửa số bài lâu chưa làm, để không lặp đi lặp lại vài bài.
  return yeuNhat(cuTruoc(bai).slice(0, Math.ceil(bai.length / 2)));
}
