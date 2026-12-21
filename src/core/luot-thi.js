// Xếp một lượt làm đề thi thử (hàm thuần, có test trong tests/web.test.mjs).
//  - Giữ thứ tự các phần (xác suất, kiểm định, ANOVA, hồi quy); trong mỗi phần xáo thứ tự bài gộp và câu lẻ.
//    Câu trong một bài gộp giữ thứ tự (nhận diện → điều kiện → tính → kết luận).
//  - Chọn biến thể (bộ số) khác lượt trước nếu có từ 2 biến thể.
//  - Xáo phương án sao cho mỗi chữ cái A–E làm đáp án đúng gần bằng nhau trong cả đề.
//    Phương án "cuoi" ("Các câu kia sai") luôn ở cuối (E).

export const CHU = ['A', 'B', 'C', 'D', 'E'];

export function xao(ds, rnd = Math.random) {
  const a = [...ds];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

/** Thứ tự phương án (mảng chỉ số): xáo các phương án thường, phương án "cuoi" đứng cuối. */
export function thuTuPhuongAn(pa, rnd = Math.random) {
  const chiSo = pa.map((_, i) => i);
  return [...xao(chiSo.filter((i) => !pa[i].cuoi), rnd), ...chiSo.filter((i) => pa[i].cuoi)];
}

/** Thứ tự phương án đặt đáp án đúng vào vị trí `viTri` (nếu được). */
export function thuTuDatDapAn(pa, viTri, rnd = Math.random) {
  const t = thuTuPhuongAn(pa, rnd);
  const dung = t.findIndex((i) => pa[i].dung);
  if (pa[t[dung]].cuoi || viTri == null || viTri >= t.length || pa[t[viTri]].cuoi) return t;
  [t[dung], t[viTri]] = [t[viTri], t[dung]];
  return t;
}

/** Chọn biến thể khác biến thể lần trước (nếu có từ 2 biến thể). */
export function chonBienThe(soBienThe, cu, rnd = Math.random) {
  const ung = [...Array(soBienThe).keys()].filter((i) => soBienThe < 2 || i !== cu);
  return ung[Math.floor(rnd() * ung.length)];
}

/**
 * Chia chữ cái đáp án đúng cho các câu sao cho mỗi chữ cái gần bằng nhau.
 * cauHoi: [{ id, pa }] (pa của biến thể đã chọn). Câu có đáp án là phương án "cuoi" cố định ở chữ cuối.
 * Câu có phương án "cuoi" (không phải đáp án) không nhận chữ cuối. Trả về { id: chỉ số chữ cái }.
 */
export function chiaChuCai(cauHoi, cu = {}, rnd = Math.random) {
  const dem = CHU.map(() => 0);
  const kq = {};
  const tuDo = [];
  for (const c of cauHoi) {
    const d = c.pa.find((p) => p.dung);
    if (d?.cuoi) {
      kq[c.id] = c.pa.length - 1;
      dem[c.pa.length - 1]++;
    } else tuDo.push(c);
  }
  // Câu bị giới hạn (có "cuoi") chọn trước để còn chỗ.
  const xep = [...xao(tuDo.filter((c) => c.pa.some((p) => p.cuoi)), rnd), ...xao(tuDo.filter((c) => !c.pa.some((p) => p.cuoi)), rnd)];
  for (const c of xep) {
    const duoc = [...Array(c.pa.length).keys()].filter((i) => !(c.pa.some((p) => p.cuoi) && i === c.pa.length - 1));
    const it = Math.min(...duoc.map((i) => dem[i]));
    let ung = duoc.filter((i) => dem[i] === it);
    if (ung.length > 1 && cu[c.id] != null) ung = ung.filter((i) => i !== cu[c.id]).length ? ung.filter((i) => i !== cu[c.id]) : ung;
    const v = ung[Math.floor(rnd() * ung.length)];
    kq[c.id] = v;
    dem[v]++;
  }
  return kq;
}

/**
 * Xếp một lượt mới của một đề.
 * @param {{ phan: Array<{ khoi, ten, muc: Array<{cau}|{nhom}> }> }} de
 * @param {(id) => {bt}} timCau câu lẻ
 * @param {(id) => {so_lieu, cau: [{id, bt}]}} timNhom bài gộp
 * @param {object} truoc lượt trước: { bt: { id: chỉ số }, dung: { id: chỉ số chữ cái } }
 * @returns {{ muc: Array<{phan, cau}|{phan, nhom}>, bt, thuTuPa, dauVet }}
 */
export function xepLuot(de, timCau, timNhom, truoc = {}, rnd = Math.random) {
  const muc = [];
  const bt = {};
  for (const [k, p] of de.phan.entries()) for (const m of xao(p.muc, rnd)) muc.push({ phan: k, ...m });
  const cauHoi = [];
  for (const m of muc) {
    if (m.cau) {
      const c = timCau(m.cau);
      bt[m.cau] = chonBienThe(c.bt.length, truoc.bt?.[m.cau], rnd);
      cauHoi.push({ id: m.cau, pa: c.bt[bt[m.cau]].pa });
    } else {
      const g = timNhom(m.nhom);
      bt[m.nhom] = chonBienThe(g.so_lieu.length, truoc.bt?.[m.nhom], rnd);
      for (const c of g.cau) cauHoi.push({ id: c.id, pa: c.bt[bt[m.nhom]].pa });
    }
  }
  const chu = chiaChuCai(cauHoi, truoc.dung, rnd);
  const thuTuPa = {};
  for (const c of cauHoi) thuTuPa[c.id] = thuTuDatDapAn(c.pa, chu[c.id], rnd);
  const dung = Object.fromEntries(cauHoi.map((c) => [c.id, thuTuPa[c.id].findIndex((i) => c.pa[i].dung)]));
  return { muc, bt, thuTuPa, dauVet: { bt, dung } };
}

/** Điểm theo quy định thi: đúng +1, sai −0.25, bỏ trống 0 (theo cham); quy về thang điểm, < 0 tính 0, làm tròn mức 0.5. */
export function tinhDiem({ dung, sai, tong }, cham, thang = 10, lamTron = 0.5) {
  const tho = dung * cham.dung + sai * cham.sai;
  const thang10 = Math.max(0, (tho / tong) * thang);
  const tron = lamTron ? Math.round(thang10 / lamTron + 1e-9) * lamTron : thang10;
  return { tho, diem: thang10, diem_tron: tron };
}
