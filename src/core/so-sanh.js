// Chấm ô điền số: so theo giá trị, chấp nhận lệch tuyệt đối tối đa 0.0005 (theo hướng dẫn của giảng viên;
// config/site.yaml > luyen_tap.sai_so_dien). Chấp nhận cả dấu phẩy thập phân.

/** Lời nhắc hiện cùng mọi ô điền số. */
export const NHAC_LAM_TRON = 'Làm tròn kết quả cuối 4 chữ số thập phân, không làm tròn ở bước giữa (số tra bảng lấy theo quy ước của đề).';

/** Đọc số người dùng gõ: "0,1234", "0.1234", " 12 ", "1e-3", "12%" (giữ nguyên 12). null nếu không phải số. */
export function docSo(s) {
  const t = String(s ?? '')
    .trim()
    .replace(/\s+/g, '')
    .replace(/%$/, '')
    .replace(',', '.');
  return /^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$/.test(t) ? Number(t) : null;
}

export function khopSo(traLoi, dapAn, saiSo = 0.0005) {
  const x = docSo(traLoi);
  const y = docSo(dapAn);
  if (x == null || y == null) return false;
  return Math.abs(x - y) <= saiSo + 1e-9; // 1e-9: sai số dấu phẩy động ở đúng mép
}
