// Chấm ô điền số: so theo giá trị, chấp nhận sai số tương đối (config/site.yaml > luyen_tap.sai_so_dien, mặc định 1%)
// để chênh lệch do làm tròn không bị chấm sai. Chấp nhận cả dấu phẩy thập phân.

/** Đọc số người dùng gõ: "0,1234", "0.1234", " 12 ", "1e-3", "12%" (giữ nguyên 12). null nếu không phải số. */
export function docSo(s) {
  const t = String(s ?? '')
    .trim()
    .replace(/\s+/g, '')
    .replace(/%$/, '')
    .replace(',', '.');
  return /^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$/.test(t) ? Number(t) : null;
}

export function khopSo(traLoi, dapAn, saiSo = 0.01) {
  const x = docSo(traLoi);
  const y = docSo(dapAn);
  if (x == null || y == null) return false;
  return Math.abs(x - y) <= Math.max(saiSo * Math.abs(y), 1e-9);
}
