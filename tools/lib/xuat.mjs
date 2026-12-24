// Chuyển câu, thẻ, bài gộp sang dạng trang dùng (dist/data/*.json). Dùng chung cho build, kiem-tra, giai-doc-lap.
import { thayMau } from '../../src/core/mau.js';
import { moRongCau, CAC_CAU_KIA_SAI } from './noi-dung.mjs';
import { tenBanToi } from './hinh.mjs';

const NHAN_NGUON = { moi: 'Soạn mới', slide: 'Slide', 'giao-trinh': 'Giáo trình', 'de-cu': 'Đề cũ' };

export function xuatNguon(n) {
  return {
    loai: n.loai,
    mo_ta: [NHAN_NGUON[n.loai], n.chi_tiet].filter(Boolean).join(': '),
    dap_an_goc: n.dap_an_goc ?? null,
    ghi_chu_dap_an_goc: n.ghi_chu_dap_an_goc ?? null,
  };
}

/** Biến thể của câu (đã thay số) sang dạng trang: pa[0] luôn là đáp án; "Các câu kia sai" đánh dấu cuoi. */
export function xuatBienThe(c, bienThe, cfg) {
  const loai = c.loai ?? 'trac-nghiem';
  return moRongCau(c, bienThe).map((b) => {
    const out = { de: b.de, giai_thich: b.giai_thich };
    if (loai === 'dien') return { ...out, dap_an: b.dap_an };
    out.pa = [{ chon: b.dap_an, dung: true }, ...b.sai.map((s) => ({ chon: s.chon, vi_sao: s.vi_sao, loi: s.loi && s.loi !== 'khac' ? (cfg.loi?.[s.loi]?.ten ?? null) : null }))].map((p) =>
      p.chon.trim() === CAC_CAU_KIA_SAI ? { ...p, cuoi: true } : p,
    );
    return out;
  });
}

/** Mã dạng bài trên trang: mã chương + mã dạng trong chuong.yaml, vd "c5:ty-le". */
export const maDang = (ma, dang) => `${ma}:${dang}`;

export function xuatCau(c, ma, cfg) {
  return {
    id: c.id,
    chuong: ma,
    the: c.the ?? null,
    muc: String(c.muc),
    dang: c.dang,
    dang_bai: c.dang_bai ? maDang(ma, c.dang_bai) : null,
    loai: c.loai ?? 'trac-nghiem',
    nguon: xuatNguon(c.nguon),
    ky_hieu_khac: c.ky_hieu_khac ?? null,
    bt: xuatBienThe(c, c.bien_the, cfg),
  };
}

export function xuatBaiGop(g, cfg) {
  const bts = Array.isArray(g.bien_the) && g.bien_the.length ? g.bien_the : [{}];
  return {
    id: g.id,
    khoi: g.khoi,
    chuong: g.chuong.map(String),
    tieu_de: g.tieu_de ?? null,
    nguon: xuatNguon(g.nguon),
    ky_hieu_khac: g.ky_hieu_khac ?? null,
    so_lieu: bts.map((b) => thayMau(g.so_lieu, b)),
    cau: g.cau.map((c, k) => ({
      id: `${g.id}-${k + 1}`,
      buoc: c.buoc,
      chuong: String(c.chuong),
      the: c.the ?? null,
      dang_bai: c.dang_bai ? maDang(c.chuong, c.dang_bai) : null,
      loai: 'trac-nghiem',
      bt: xuatBienThe(c, g.bien_the, cfg),
    })),
  };
}

export function xuatThe(t, ma) {
  return {
    ...t,
    muc: String(t.muc),
    khoi: t.khoi.map((k) => (k.hinh ? { ...k, hinh: `data/${ma}/${k.hinh}`, hinh_toi: `data/${ma}/${tenBanToi(k.hinh)}` } : k)),
  };
}
