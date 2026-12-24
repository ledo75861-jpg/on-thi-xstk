// Mức vững của một dạng bài (hàm thuần, có test trong tests/web.test.mjs).
// Mỗi câu chỉ tính lần làm gần nhất. Lấy so_cau_xet câu làm gần đây nhất của dạng, đếm số câu đúng:
// từ `vung` câu là vững, từ `tam_on` câu là tạm ổn, ít hơn là chưa vững (config/site.yaml > luyen_tap.muc_vung).
// Đếm trên nhiều câu khác nhau nên lỡ bấm máy nhầm một câu không làm mất mức vững.

export const TEN_MUC = { chua_lam: 'Chưa làm', chua_vung: 'Chưa vững', tam_on: 'Tạm ổn', vung: 'Vững' };

/**
 * @param {string[]} cau mã các câu của dạng (câu lẻ và câu trong bài gộp)
 * @param {(id) => ({ sai_gan, lan_cuoi }|null)} trangThai kết quả lần làm gần nhất của câu
 * @returns {{ muc, dung, xet, lam }} dung/xet: số câu đúng trên số câu được xét; lam: số câu của dạng đã làm
 */
export function mucVung(cau, trangThai, { so_cau_xet, vung, tam_on }) {
  const daLam = cau.map((id) => trangThai(id)).filter(Boolean);
  const gan = daLam.sort((a, b) => (b.lan_cuoi ?? 0) - (a.lan_cuoi ?? 0)).slice(0, so_cau_xet);
  const dung = gan.filter((t) => !t.sai_gan).length;
  const muc = !gan.length ? 'chua_lam' : dung >= vung ? 'vung' : dung >= tam_on ? 'tam_on' : 'chua_vung';
  return { muc, dung, xet: gan.length, lam: daLam.length };
}
