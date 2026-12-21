// Đo độ cân giữa đáp án đúng và 4 phương án sai, đếm theo ký tự nhìn thấy (bỏ dấu $ của công thức).
// Mục tiêu: người chưa hiểu bài không đoán được đáp án nhờ độ dài.
//  a) (cảnh báo) Đáp án đúng dài lệch quá `lech_toi_da` so với trung bình 4 phương án sai; lệch dưới `lech_bo_qua_duoi` ký tự thì bỏ qua.
//  b) (LỖI) Mỗi chương và cả kho bài gộp: cách "luôn chọn phương án dài nhất" trúng quá `dai_nhat_toi_da` (30%).
//     Phương án dài nhất bằng nhau thì chia đều (k phương án cùng dài nhất, trúng 1/k). "Các câu kia sai" không tính.
// Tính trên mọi biến thể (đã thay số).
import { chuNhinThay } from '../../src/core/toan.js';
import { CAC_CAU_KIA_SAI } from './noi-dung.mjs';

export const doDai = (s) => chuNhinThay(s).length;
const MAC_DINH = { lech_toi_da: 0.3, lech_bo_qua_duoi: 6, dai_nhat_toi_da: 0.3 };

/** Đo một biến thể { dap_an, sai: [{chon}] }. */
export function doBienThe(v, cfg = {}) {
  const c = { ...MAC_DINH, ...cfg };
  const laCCKS = (x) => String(x).trim() === CAC_CAU_KIA_SAI;
  const sai = v.sai.map((x) => x.chon).filter((x) => !laCCKS(x));
  if (laCCKS(v.dap_an) || !sai.length) return { trung: null, canh: null };
  const d = doDai(v.dap_an);
  const s = sai.map(doDai);
  const tb = s.reduce((a, b) => a + b, 0) / s.length;
  let canh = null;
  if (Math.abs(d - tb) >= c.lech_bo_qua_duoi && tb && Math.abs(d - tb) / tb > c.lech_toi_da)
    canh = `(a) đáp án đúng ${d} ký tự, trung bình phương án sai ${tb.toFixed(1)} ký tự (lệch ${Math.round((Math.abs(d - tb) / tb) * 100)}%, ngưỡng ${Math.round(c.lech_toi_da * 100)}%); 5 phương án nên dài gần bằng nhau`;
  const max = Math.max(d, ...s);
  return { trung: d === max ? 1 / (1 + s.filter((x) => x === max).length) : 0, canh };
}

/** Đo một kho câu (danh sách { noi, bts: [biến thể đã thay số] }, chỉ câu trắc nghiệm). */
export function doKho(ten, ds, cfg = {}) {
  const c = { ...MAC_DINH, ...cfg };
  let trung = 0;
  let coSo = 0;
  const canhCau = [];
  for (const q of ds) {
    let canh = null;
    for (const v of q.bts) {
      const r = doBienThe(v, c);
      if (r.trung == null) continue;
      coSo++;
      trung += r.trung;
      canh ??= r.canh;
    }
    if (canh) canhCau.push({ noi: q.noi, thongBao: canh });
  }
  const tiLe = coSo ? trung / coSo : 0;
  const loiKho = tiLe > c.dai_nhat_toi_da ? `(b) luôn chọn phương án dài nhất trúng ${Math.round(tiLe * 100)}% (${coSo} lượt tính trên mọi biến thể), cần không quá ${Math.round(c.dai_nhat_toi_da * 100)}%` : null;
  return { ten, coSo, tiLeDaiNhat: tiLe, canhCau, loiKho };
}
