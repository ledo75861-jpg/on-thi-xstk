// Đọc nội dung (content/cX/ và content/bai-gop/), kiểm định dạng (docs/data-format.md), mở rộng biến thể.
// Dùng chung cho build (tạo dữ liệu cho trang) và script kiểm tra.
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import * as yaml from 'js-yaml';
import { thayMau, timBien } from '../../src/core/mau.js';
import { chuNhinThay } from '../../src/core/toan.js';
import { mauChuaCoBanToi, loiXml, chuNgoaiViewBox } from './hinh.mjs';
import { loiToan } from './toan.mjs';

export const RE_MA_CHUONG = /^c([1-9]|1[0-9])$/;
export const RE_ID = /^c([1-9]|1[0-9])-[a-z0-9]+(-[a-z0-9]+)*$/;
export const RE_ID_GOP = /^bg-[a-z0-9]+(-[a-z0-9]+)*$/;
export const THU_MUC_GOP = 'bai-gop';
// Phương án "Các câu kia sai" có trong đề thật; trang luôn để nó cuối.
export const CAC_CAU_KIA_SAI = 'Các câu kia sai';
export const SO_PHUONG_AN = 5;
const LOAI_THE = ['khai-niem', 'bay', 'dieu-kien', 'noi-phan', 'vi-du', 'tom-tat'];
const NHOM = ['luyen-tap', 'thi-thu'];
const LOAI_CAU = ['trac-nghiem', 'dien'];
const LOAI_NGUON = ['moi', 'slide', 'giao-trinh', 'de-cu'];
// Phương án phụ thuộc vị trí hoặc phương án khác: sai nghĩa khi xáo thứ tự.
const CAM_PHUONG_AN = [
  /\bcả\s+[A-E]\b/i,
  /\b[A-E]\s*(và|,|hoặc)\s*[A-E]\b/,
  /tất cả (các )?(đáp án|phương án|câu|ý)/i,
  /(đáp án|phương án|câu|ý) (trên|dưới)\b/i,
  /^(cả )?(hai|ba|bốn) (đáp án|phương án|câu|ý)/i,
  /\b(đáp án|phương án) [A-E]\b/i,
  /^cả .* đều (đúng|sai)/i,
];
const RE_SO = /^-?\d+(\.\d+)?$/;

export class LoiNoiDung {
  constructor() {
    this.loi = [];
    this.canhBao = [];
  }
  them(noi, thongBao) {
    this.loi.push({ noi, thongBao });
  }
  canh(noi, thongBao) {
    this.canhBao.push({ noi, thongBao });
  }
}

export function docYaml(file, loi) {
  try {
    return yaml.load(readFileSync(file, 'utf8'), { filename: file });
  } catch (e) {
    loi.them(file, 'YAML sai cú pháp: ' + e.message.split('\n')[0]);
    return undefined;
  }
}

const laChuoi = (x) => typeof x === 'string' && x.trim() !== '';
export const soChuong = (ma) => Number(String(ma).slice(1));

function kiemTruong(obj, batBuoc, tuyChon, noi, loi) {
  if (!obj || typeof obj !== 'object' || Array.isArray(obj)) {
    loi.them(noi, 'phải là một đối tượng (các cặp khóa: giá trị)');
    return false;
  }
  for (const k of batBuoc) if (obj[k] === undefined || obj[k] === null || obj[k] === '') loi.them(noi, `thiếu trường bắt buộc "${k}"`);
  const hop = new Set([...batBuoc, ...tuyChon]);
  for (const k of Object.keys(obj)) if (!hop.has(k)) loi.them(noi, `trường lạ "${k}" (các trường hợp lệ: ${[...hop].join(', ')})`);
  return true;
}

/** Mọi chuỗi chữ trong một đối tượng. */
function moiChu(x, out = []) {
  if (typeof x === 'string') out.push(x);
  else if (Array.isArray(x)) x.forEach((y) => moiChu(y, out));
  else if (x && typeof x === 'object') Object.values(x).forEach((y) => moiChu(y, out));
  return out;
}

function kiemToan(chuoi, noi, loi) {
  const daBao = new Set();
  for (const s of chuoi) for (const e of loiToan(s)) if (!daBao.has(e)) (daBao.add(e), loi.them(noi, e));
}

/** Số trong phương án (bỏ $ và khoảng trắng), null nếu phương án không phải một số. */
export function giaTriSo(s) {
  const t = String(s ?? '')
    .replace(/\$/g, '')
    .replace(/\s+/g, '')
    .replace(/^\\?(approx|≈)/, '');
  return RE_SO.test(t) ? Number(t) : null;
}
const soChuSoThapPhan = (s) => String(s ?? '').replace(/\$/g, '').trim().split('.')[1]?.length ?? 0;

/* ------------------------------------------------------------------ */
/* Thẻ học                                                            */
/* ------------------------------------------------------------------ */

// Ước số dòng thẻ chiếm khi hiện: chữ 70 ký tự một dòng, công thức dòng riêng 2 dòng, hình khoảng 12 dòng.
// Một màn hình laptop (1440×900) chứa khoảng 30 dòng như vậy.
const DAI_THE_NEN = 32;
const DAI_THE_TOI_DA = 45;
const dongChu = (s) =>
  String(s ?? '')
    .trim()
    .split('\n')
    .reduce((a, l) => a + (/^\s*\$\$/.test(l) ? 2 : Math.max(1, Math.ceil(chuNhinThay(l).length / 70))), 0);
/** Thẻ viết theo cách mới (góp ý duyệt 22/12/2026) là thẻ có khối "nho" (câu để nhớ). */
export const laTheMoi = (t) => Array.isArray(t?.khoi) && t.khoi.some((k) => k?.nho !== undefined || k?.vi_sao !== undefined);
const CHU_THE_MOI = [60, 90];
/** Số chữ người đọc phải đọc: bỏ công thức, mục "Vì sao?", chú thích hình và ghi chú cuối thẻ. */
export function demChu(t) {
  const van = (t.khoi ?? []).map((k) => [k?.bay, k?.md, k?.nho].filter(Boolean).join(' ')).join(' ');
  return van.replace(/\$\$[\s\S]*?\$\$|\$[^$]*\$/g, ' ').split(/\s+/).filter((x) => /[\p{L}\p{N}]/u.test(x)).length;
}
export function uocDoDaiThe(t) {
  let n = 3;
  for (const k of t.khoi ?? []) {
    if (!k) continue;
    if (k.hinh !== undefined) n += 12;
    else if (k.bay !== undefined) n += 2 + dongChu(k.md);
    else if (k.md !== undefined) n += dongChu(k.md) + 1;
  }
  return n;
}

function kiemHinh(k, nk, dir, loi, truoc, theMoi = false) {
  kiemTruong(k, ['hinh', 'chu_thich'], [], nk, loi);
  if (laChuoi(k.hinh) && !existsSync(join(dir, k.hinh))) return loi.them(nk, `không thấy file hình ${k.hinh} trong thư mục chương`);
  if (laChuoi(k.hinh) && !/\.svg$/i.test(k.hinh)) loi.them(nk, `hình ${k.hinh} phải là SVG (vẽ bằng script, đúng số của ví dụ)`);
  if (laChuoi(k.hinh) && /\.svg$/i.test(k.hinh)) {
    const svg = readFileSync(join(dir, k.hinh), 'utf8');
    for (const e of loiXml(svg)) loi.them(nk, `hình ${k.hinh} ${e}`);
    for (const e of chuNgoaiViewBox(svg)) loi.them(nk, `hình ${k.hinh} có ${e}`);
    const thieu = mauChuaCoBanToi(svg);
    if (thieu.length)
      loi.them(nk, `hình ${k.hinh} có màu viết cứng chưa có bản tối: ${thieu.join(', ')}. Dùng currentColor, khối @media (prefers-color-scheme: dark), hoặc màu trong BANG_TOI (tools/lib/hinh.mjs)`);
    if (!/\bviewBox\s*=/.test(svg)) loi.them(nk, `hình ${k.hinh} thiếu viewBox (cần để hình co giãn trên điện thoại)`);
    // Số trên hình phải là số có trong đoạn văn đứng trước (hình vẽ bằng đúng số của ví dụ).
    const chuHinh = [...svg.matchAll(/<text\b[^>]*>([\s\S]*?)<\/text>/g)].map((m) => m[1].replace(/<[^>]+>/g, '').trim()).filter(Boolean);
    const vanTruoc = String(truoc?.md ?? '').toLowerCase();
    const so = chuHinh.join(' ').match(/\d+(\.\d+)?/g) ?? [];
    for (const s of so) if (vanTruoc && !vanTruoc.includes(s)) loi.canh(nk, `hình ${k.hinh} có số "${s}" không thấy trong đoạn chữ ngay trước hình`);
  }
  if (laChuoi(k.chu_thich) && !/^Hình\s+\d+(\.\d+)*/.test(k.chu_thich)) loi.them(nk, 'chu_thich phải bắt đầu bằng "Hình <số>"');
  const so = String(k.chu_thich ?? '').match(/^Hình\s+(\d+(?:\.\d+)*)/)?.[1];
  // Thẻ kiểu mới ít chữ: hình chỉ cần đứng ngay sau đoạn nói về nó, không cần câu "(Hình …)".
  if (so && !(truoc?.md && (theMoi || truoc.md.includes('Hình ' + so)))) loi.them(nk, `hình phải đặt ngay sau đoạn md nhắc tới "Hình ${so}"`);
}

function kiemThe(t, noi, ch, loi, ctx) {
  if (!kiemTruong(t, ['id', 'muc', 'tieu_de', 'loai', 'khoi'], ['ky_hieu_khac', 'phuong_phap', 'chuong_lien_quan'], noi, loi)) return;
  if (!LOAI_THE.includes(t.loai)) loi.them(noi, `loai phải là một trong: ${LOAI_THE.join(', ')}`);
  if (!Array.isArray(t.khoi) || !t.khoi.length) return loi.them(noi, '"khoi" phải là danh sách khối nội dung, không rỗng');
  const soBay = t.khoi.filter((k) => k?.bay !== undefined).length;
  const moi = laTheMoi(t);
  if (soBay > 1) loi.them(noi, `thẻ có ${soBay} bẫy; mỗi bẫy một thẻ riêng`);
  if (t.loai === 'bay' && soBay !== 1) loi.them(noi, 'thẻ loại bay phải có đúng một khối "bay"');
  // Thẻ kiểu mới đo chiều cao thật trên trình duyệt (npm run do-the), ở đây chỉ đếm chữ.
  const dai = moi ? 0 : uocDoDaiThe(t);
  if (moi) {
    const chu = demChu(t);
    if (chu > CHU_THE_MOI[1] || chu < CHU_THE_MOI[0]) loi.canh(noi, `thẻ có ${chu} chữ (không kể công thức và "Vì sao?"), nên khoảng ${CHU_THE_MOI.join('–')}`);
  }
  if (dai > DAI_THE_TOI_DA) loi.them(noi, `thẻ quá dài (khoảng ${dai} dòng, tối đa ${DAI_THE_TOI_DA}); tách thành nhiều thẻ, mỗi thẻ một ý`);
  else if (dai > DAI_THE_NEN) loi.canh(noi, `thẻ hơi dài (khoảng ${dai} dòng, nên dưới ${DAI_THE_NEN})`);
  if (t.loai === 'khai-niem' && !moi) {
    // Thứ tự: định nghĩa một câu -> câu hỏi đời thường mà khái niệm trả lời -> ví dụ có số ...
    const dong = String(t.khoi[0]?.md ?? '').split('\n').filter((x) => x.trim());
    if (!dong.slice(0, 3).some((x) => /\?/.test(x))) loi.them(noi, 'thẻ khái niệm: khối md đầu tiên mở đầu bằng định nghĩa một câu rồi câu hỏi đời thường (có dấu "?") trong 3 dòng đầu');
  }
  if (t.loai === 'dieu-kien' && !(ctx.cfg.the_dieu_kien ?? []).includes(t.phuong_phap))
    loi.them(noi, `thẻ điều kiện áp dụng phải ghi phuong_phap là một trong: ${(ctx.cfg.the_dieu_kien ?? []).join(', ')}`);
  if (t.loai === 'noi-phan' && !(Array.isArray(t.chuong_lien_quan) && t.chuong_lien_quan.length >= 2))
    loi.them(noi, 'thẻ nối phần phải ghi chuong_lien_quan gồm ít nhất 2 chương (vd [c1, c3])');
  if (t.phuong_phap !== undefined && t.loai !== 'dieu-kien') loi.them(noi, 'phuong_phap chỉ dùng cho thẻ loai: dieu-kien');
  t.khoi.forEach((k, i) => {
    const nk = `${noi} > khoi[${i}]`;
    const loai = ['bay', 'hinh', 'md', 'vi_sao', 'nho'].filter((x) => k && k[x] !== undefined)[0];
    if (!loai) return loi.them(nk, 'mỗi khối phải có một trong các khóa: md, hinh, bay, vi_sao, nho');
    if (loai === 'md' || loai === 'vi_sao' || loai === 'nho') kiemTruong(k, [loai], [], nk, loi);
    else if (loai === 'bay') kiemTruong(k, ['bay', 'md'], [], nk, loi);
    else if (loai === 'hinh') kiemHinh(k, nk, ch.dir, loi, t.khoi[i - 1], moi);
  });
  kiemToan(moiChu([t.tieu_de, t.khoi, t.ky_hieu_khac]), noi, loi);
}

/* ------------------------------------------------------------------ */
/* Câu hỏi                                                            */
/* ------------------------------------------------------------------ */

/** Mở rộng một câu (hoặc câu con của bài gộp, với biến thể của bài) thành danh sách biến thể đã thay số. */
export function moRongCau(c, bienThe = c.bien_the) {
  const ds = Array.isArray(bienThe) && bienThe.length ? bienThe : [{}];
  return ds.map((b) => {
    const t = (s) => (s == null ? s : thayMau(s, b));
    return {
      de: t(c.de),
      dap_an: t(String(c.dap_an)),
      ket_qua: c.ket_qua != null ? t(String(c.ket_qua)) : null,
      sai: (c.sai ?? []).map((s) => ({ chon: t(String(s.chon)), loi: s.loi, vi_sao: t(s.vi_sao) })),
      giai_thich: t(c.giai_thich),
    };
  });
}

function kiemNguon(n, noi, loi, { lyThuyet }) {
  if (!n || typeof n !== 'object') return loi.them(noi, `thiếu "nguon" ({ loai: ${LOAI_NGUON.join(' | ')}, ... })`);
  kiemTruong(n, ['loai'], ['chi_tiet', 'dap_an_goc', 'ghi_chu_dap_an_goc'], noi + ' > nguon', loi);
  if (!LOAI_NGUON.includes(n.loai)) loi.them(noi, `nguon.loai phải là một trong: ${LOAI_NGUON.join(', ')}`);
  const coTrang = /(tr\.|trang|slide)\s*\d+/i.test(n.chi_tiet ?? '');
  if ((n.loai === 'slide' || n.loai === 'giao-trinh') && !coTrang) loi.them(noi, 'nguon.chi_tiet phải ghi số trang (vd "Slide chương 5, tr. 12")');
  if (lyThuyet && !((n.loai === 'slide' || n.loai === 'giao-trinh') && coTrang)) loi.them(noi, 'câu lý thuyết phải ghi nguồn slide hoặc giáo trình kèm số trang');
  if (n.loai === 'de-cu') {
    if (!laChuoi(n.chi_tiet)) loi.them(noi, 'câu lấy từ đề cũ phải ghi nguon.chi_tiet (đề nào, câu mấy)');
    if (n.dap_an_goc !== undefined && !/^[A-E]$/.test(String(n.dap_an_goc))) loi.them(noi, 'nguon.dap_an_goc là chữ cái A–E của đáp án đề gốc');
  }
  if (n.ghi_chu_dap_an_goc !== undefined && !laChuoi(n.ghi_chu_dap_an_goc)) loi.them(noi, 'ghi_chu_dap_an_goc: ghi rõ đáp án gốc sai ở đâu');
}

/**
 * Kiểm phần trắc nghiệm / điền số của một câu (câu lẻ hoặc câu con của bài gộp).
 * bienThe: biến thể dùng để thay số (câu lẻ: của câu; câu con: của bài gộp).
 */
function kiemPhuongAn(c, noi, loi, ctx, { bienThe, coScript, nhomThi }) {
  const loai = c.loai ?? 'trac-nghiem';
  if (!LOAI_CAU.includes(loai)) loi.them(noi, `loai phải là ${LOAI_CAU.join(' hoặc ')}`);
  if (loai === 'dien') {
    if (nhomThi) loi.them(noi, 'câu điền số chỉ dùng ở phần luyện, không để riêng cho thi thử (thi thử chỉ có trắc nghiệm)');
    if (c.sai !== undefined) loi.them(noi, 'câu điền số không có "sai"');
  } else {
    if (!Array.isArray(c.sai) || c.sai.length !== SO_PHUONG_AN - 1) loi.them(noi, `cần đúng ${SO_PHUONG_AN - 1} phương án sai trong "sai" (cộng đáp án là ${SO_PHUONG_AN} phương án A–E)`);
    else
      c.sai.forEach((s, i) => {
        const ns = `${noi} > sai[${i}]`;
        kiemTruong(s, ['chon', 'loi', 'vi_sao'], [], ns, loi);
        if (s?.loi !== undefined && !(s.loi in (ctx.cfg.loi ?? {}))) loi.them(ns, `loi "${s.loi}" không có trong config/kiem-tra.yaml (loi); dùng "khac" và ghi rõ vi_sao`);
      });
  }
  const pa = loai === 'dien' ? [] : [String(c.dap_an ?? ''), ...(c.sai ?? []).map((s) => String(s?.chon ?? ''))];
  for (const p of pa) {
    if (CAM_PHUONG_AN.some((r) => r.test(p))) loi.them(noi, `phương án "${p}" phụ thuộc phương án khác (vd "Cả A và B đều đúng"); không dùng`);
    if (/c[aá]c c[aâ]u kia sai/i.test(p) && p.trim() !== CAC_CAU_KIA_SAI) loi.them(noi, `viết đúng "${CAC_CAU_KIA_SAI}" để trang giữ phương án này ở cuối`);
  }
  // Trang xáo thứ tự câu, nên đề không được dựa vào câu khác.
  for (const s of moiChu([c.de, c.dap_an, c.sai?.map?.((x) => x?.chon)]))
    if (/(?<![\p{L}\p{N}])câu\s+(số\s+)?(\d+|trên|trước|sau|kế|tiếp|vừa rồi)(?![\p{L}\p{N}])/iu.test(String(s)))
      loi.them(noi, 'đề nhắc tới câu khác ("câu 14", "câu trên"); trang xáo thứ tự câu nên phải nói lại dữ kiện ngay trong đề hoặc trong số liệu chung');

  // Biến: mọi {{biến}} trong đề, phương án, lời giải phải có giá trị ở mọi biến thể.
  const bien = new Set();
  for (const s of moiChu([c.de, c.dap_an, c.sai, c.giai_thich, c.ket_qua])) for (const b of timBien(s)) bien.add(b);
  if (bien.size && !Array.isArray(bienThe)) loi.them(noi, `dùng {{${[...bien][0]}}} nhưng không có bien_the`);
  if (Array.isArray(bienThe))
    bienThe.forEach((b, i) => {
      if (!b || typeof b !== 'object' || Array.isArray(b)) return;
      for (const x of bien) if (!(x in b)) loi.them(noi, `bien_the[${i}] thiếu giá trị cho {{${x}}}`);
    });
  // Phương án là số (sau khi thay biến) thì mọi biến trong đó phải do script tính ra (không gõ tay): kiểm sau khi chạy Python.
  const bienPa = new Set();
  const b0 = Array.isArray(bienThe) && bienThe[0] && typeof bienThe[0] === 'object' ? bienThe[0] : {};
  for (const s of [c.dap_an, ...(c.sai ?? []).map((x) => x?.chon), c.ket_qua].filter((x) => x != null)) {
    let so = null;
    try {
      so = giaTriSo(thayMau(String(s), b0));
    } catch {
      /* thiếu biến: đã báo ở trên */
    }
    if (so != null) for (const b of timBien(String(s))) bienPa.add(b);
  }
  if (bienPa.size) {
    if (!coScript) loi.them(noi, `phương án số dùng {{${[...bienPa][0]}}} nhưng không có script tính ("tinh"); số của phương án phải do script tính ra`);
    else ctx.bienPhaiTinh.push({ noi, bien: [...bienPa] });
  }

  let bts = [];
  try {
    bts = moRongCau(c, bienThe);
  } catch (e) {
    loi.them(noi, e.message);
  }
  const cfg = ctx.cfg;
  const toiDa = cfg.chu_so_thap_phan_toi_da ?? 4;
  const pb = cfg.phan_biet_phuong_an_so ?? { tuyet_doi: 0.001, tuong_doi: 0.01 };
  bts.forEach((v, i) => {
    const nb = bts.length > 1 ? `bien_the[${i}]: ` : '';
    kiemToan([v.de, v.dap_an, v.giai_thich, v.ket_qua, ...v.sai.flatMap((s) => [s.chon, s.vi_sao])].filter((x) => x != null), noi, loi);
    if (loai === 'dien') {
      if (giaTriSo(v.dap_an) == null) loi.them(noi, `${nb}câu điền số: dap_an phải là một số (dấu chấm thập phân), đang là "${v.dap_an}"`);
      else if (soChuSoThapPhan(v.dap_an) > toiDa) loi.them(noi, `${nb}đáp số "${v.dap_an}" quá ${toiDa} chữ số thập phân; làm tròn trong script (lam_tron)`);
      return;
    }
    const p = [v.dap_an, ...v.sai.map((s) => s.chon)];
    if (new Set(p.map((x) => chuNhinThay(x).toLowerCase())).size !== p.length) loi.them(noi, `${nb}có hai phương án trùng nhau`);
    const so = p.filter((x) => x.trim() !== CAC_CAU_KIA_SAI);
    const coSo = so.map(giaTriSo);
    if (!coSo.every((x) => x != null)) return;
    // Câu phương án là số: làm tròn tối đa 4 chữ số; đề thật chấm "số gần kết quả đúng nhất" nên phương án sai
    // phải cách kết quả đúng đủ xa để làm tròn khác (vd phân vị 1.645 hay 1.65) không đổi đáp án.
    for (const x of so) if (soChuSoThapPhan(x) > toiDa) loi.them(noi, `${nb}phương án "${x.trim()}" quá ${toiDa} chữ số thập phân; làm tròn trong script (lam_tron)`);
    const dapAnSo = giaTriSo(v.dap_an);
    const dung = dapAnSo ?? (v.ket_qua != null ? giaTriSo(v.ket_qua) : null);
    if (dapAnSo == null && v.dap_an.trim() === CAC_CAU_KIA_SAI && dung == null)
      loi.them(noi, `${nb}đáp án là "${CAC_CAU_KIA_SAI}": ghi ket_qua (kết quả đúng, do script tính) để kiểm các phương án số đều sai`);
    if (dung == null) return;
    const nguong = Math.max(pb.tuyet_doi, pb.tuong_doi * Math.abs(dung));
    for (const x of so) {
      const g = giaTriSo(x);
      if (x === v.dap_an) continue;
      if (Math.abs(g - dung) < nguong)
        loi.them(noi, `${nb}phương án sai ${x.trim()} quá gần kết quả đúng ${dung} (lệch ${+Math.abs(g - dung).toFixed(6)}, cần ít nhất ${+nguong.toFixed(6)}); dễ mơ hồ khi làm tròn`);
    }
  });
}

const TRUONG_CAU = {
  batBuoc: ['id', 'dang', 'muc', 'nguon', 'de', 'dap_an', 'giai_thich'],
  tuyChon: ['nhom', 'loai', 'the', 'dang_bai', 'sai', 'tinh', 'bien_the', 'ket_qua', 'ky_hieu_khac', 'do_kho'],
};

/** Câu luyện phải thuộc một dạng bài của chương (trang tính mức vững theo dạng); câu thi thử không bắt buộc. */
function kiemDangBai(c, nhom, dangBai, noi, loi) {
  if (c.dang_bai === undefined) {
    if (nhom !== 'thi-thu') loi.them(noi, 'câu luyện thiếu "dang_bai" (một mã trong chuong.yaml > dang_bai)');
  } else if (!(c.dang_bai in (dangBai ?? {}))) loi.them(noi, `dang_bai "${c.dang_bai}" không có trong chuong.yaml > dang_bai`);
}

export function dangHopLe(cfg) {
  return [...(cfg.buoc ?? []), ...(cfg.dang_them ?? [])];
}

function kiemScript(x, dir, noi, loi, ctx) {
  if (x.tinh === undefined) return false;
  if (!laChuoi(x.tinh) || !existsSync(join(dir, x.tinh))) {
    loi.them(noi, `không thấy script tính "${x.tinh}"`);
    return false;
  }
  if (!Array.isArray(x.bien_the) || x.bien_the.length < 3) {
    loi.them(noi, 'câu tính số cần ít nhất 3 biến thể trong "bien_the" (biến thể thay cả cách cho dữ liệu khi được)');
    return false;
  }
  x.bien_the.forEach((b, i) => {
    if (!b || typeof b !== 'object' || Array.isArray(b)) loi.them(noi, `bien_the[${i}] phải là các cặp tên: giá trị`);
  });
  ctx.viecTinh.push({ noi, script: join(dir, x.tinh), bien_the: x.bien_the });
  return true;
}

export function kiemCau(c, noi, ch, loi, ctx) {
  if (!kiemTruong(c, TRUONG_CAU.batBuoc, TRUONG_CAU.tuyChon, noi, loi)) return;
  if (c.nhom !== undefined && !NHOM.includes(c.nhom)) loi.them(noi, `nhom phải là ${NHOM.join(' hoặc ')}`);
  const dang = dangHopLe(ctx.cfg);
  if (!dang.includes(c.dang)) loi.them(noi, `dang phải là một trong: ${dang.join(', ')}`);
  if (c.do_kho !== undefined && ![1, 2, 3].includes(c.do_kho)) loi.them(noi, 'do_kho phải là 1, 2 hoặc 3');
  kiemNguon(c.nguon, noi, loi, { lyThuyet: c.dang === 'ly-thuyet' });
  const coScript = kiemScript(c, ch.dir, noi, loi, ctx);
  if (c.dang === 'tinh' && !coScript) loi.them(noi, 'câu dạng tinh cần script tính ("tinh") và ít nhất 3 biến thể');
  if (c.nguon?.loai === 'de-cu' && c.dang === 'tinh' && !coScript) loi.them(noi, 'câu đề cũ có tính toán: chạy lại đáp án bằng script');
  kiemPhuongAn(c, noi, loi, ctx, { bienThe: c.bien_the, coScript, nhomThi: c.nhom === 'thi-thu' });
  kiemToan(moiChu([c.ky_hieu_khac]), noi, loi);
}

/* ------------------------------------------------------------------ */
/* Bài gộp (content/bai-gop/*.yaml)                                   */
/* ------------------------------------------------------------------ */

const TRUONG_GOP = {
  batBuoc: ['id', 'khoi', 'chuong', 'nguon', 'so_lieu', 'cau'],
  tuyChon: ['nhom', 'tieu_de', 'tinh', 'bien_the', 'ky_hieu_khac'],
};
const TRUONG_CAU_CON = {
  batBuoc: ['buoc', 'chuong', 'de', 'dap_an', 'sai', 'giai_thich'],
  tuyChon: ['the', 'dang_bai', 'ket_qua'],
};

function kiemBaiGop(g, noi, dir, loi, ctx, chuongCo, theCo, dangCo) {
  if (!kiemTruong(g, TRUONG_GOP.batBuoc, TRUONG_GOP.tuyChon, noi, loi)) return;
  if (!RE_ID_GOP.test(String(g.id ?? ''))) loi.them(noi, 'mã bài gộp phải có dạng bg-chu-thuong-khong-dau');
  if (g.nhom !== undefined && !NHOM.includes(g.nhom)) loi.them(noi, `nhom phải là ${NHOM.join(' hoặc ')}`);
  if (!(ctx.cfg.khoi ?? []).includes(g.khoi)) loi.them(noi, `khoi phải là một trong: ${(ctx.cfg.khoi ?? []).join(', ')}`);
  const nhan = Array.isArray(g.chuong) ? g.chuong.map(String) : [];
  if (!nhan.length) loi.them(noi, '"chuong" là danh sách nhãn các chương liên quan (vd [c4, c5])');
  for (const m of nhan) if (!chuongCo.has(m)) loi.them(noi, `nhãn chương ${m} chưa có trong content/ (bài gộp chỉ soạn sau khi các chương liên quan đã gộp)`);
  kiemNguon(g.nguon, noi, loi, { lyThuyet: false });
  const coScript = kiemScript(g, dir, noi, loi, ctx);
  if (!Array.isArray(g.cau) || g.cau.length < 2 || g.cau.length > 4) return loi.them(noi, 'bài gộp gồm 2–4 câu ("cau")');
  const buoc = ctx.cfg.buoc ?? [];
  let truoc = -1;
  const canNhan = new Set();
  g.cau.forEach((c, i) => {
    const nc = `${noi} > cau[${i}]`;
    if (!kiemTruong(c, TRUONG_CAU_CON.batBuoc, TRUONG_CAU_CON.tuyChon, nc, loi)) return;
    const k = buoc.indexOf(c.buoc);
    if (k < 0) loi.them(nc, `buoc phải là một trong: ${buoc.join(', ')}`);
    else if (k < truoc) loi.them(nc, `các câu đi theo thứ tự ${buoc.join(' → ')}; câu này (${c.buoc}) đứng sau câu ${buoc[truoc]}`);
    else truoc = k;
    canNhan.add(String(c.chuong));
    if (c.the !== undefined) {
      if (!theCo.has(c.the)) loi.them(nc, `thẻ "${c.the}" không có trong content/`);
      else canNhan.add(String(c.the).split('-')[0]);
    }
    kiemDangBai(c, g.nhom, dangCo.get(String(c.chuong)), nc, loi);
    kiemPhuongAn(c, nc, loi, ctx, { bienThe: g.bien_the, coScript, nhomThi: g.nhom === 'thi-thu' });
  });
  const thieu = [...canNhan].filter((m) => !nhan.includes(m));
  if (thieu.length) loi.them(noi, `thiếu nhãn chương liên quan: ${thieu.join(', ')} (có câu con hoặc thẻ thuộc chương đó)`);
  let soLieu = [];
  try {
    soLieu = (Array.isArray(g.bien_the) && g.bien_the.length ? g.bien_the : [{}]).map((b) => thayMau(g.so_lieu, b));
  } catch (e) {
    loi.them(noi, 'so_lieu: ' + e.message);
  }
  kiemToan([...soLieu, g.tieu_de, g.ky_hieu_khac].filter((x) => x != null), noi, loi);
  const bienSoLieu = timBien(g.so_lieu);
  if (bienSoLieu.size && !coScript && !Array.isArray(g.bien_the)) loi.them(noi, `so_lieu dùng {{${[...bienSoLieu][0]}}} nhưng không có bien_the`);
}

/* ------------------------------------------------------------------ */
/* Đọc toàn bộ                                                        */
/* ------------------------------------------------------------------ */

export function docNoiDung(goc, ctx) {
  const loi = new LoiNoiDung();
  ctx.viecTinh = [];
  ctx.bienPhaiTinh = [];
  const chuong = [];
  const baiGop = [];
  if (!existsSync(goc)) return { chuong, baiGop, loi };
  const thuMuc = readdirSync(goc, { withFileTypes: true })
    .filter((d) => d.isDirectory() && !d.name.startsWith('_') && d.name !== THU_MUC_GOP)
    .map((d) => d.name)
    .sort((a, b) => soChuong(a) - soChuong(b));
  const idDaCo = new Map();
  const theCo = new Set();
  const ghiId = (id, noi, re, dau) => {
    if (id === undefined) return;
    if (!re.test(id) || (dau && !id.startsWith(dau + '-'))) loi.them(noi, `mã phải có dạng ${dau ?? 'bg'}-chu-thuong-khong-dau`);
    if (idDaCo.has(id)) loi.them(noi, `mã trùng với ${idDaCo.get(id)}`);
    idDaCo.set(id, noi);
  };
  const cauCanThe = [];
  for (const ma of thuMuc) {
    const dir = join(goc, ma);
    if (!RE_MA_CHUONG.test(ma)) {
      loi.them(dir, 'tên thư mục chương phải là c1, c2, …');
      continue;
    }
    const ch = { ma, dir };
    const info = existsSync(join(dir, 'chuong.yaml')) ? docYaml(join(dir, 'chuong.yaml'), loi) : loi.them(dir, 'thiếu chuong.yaml');
    if (!info) continue;
    kiemTruong(info, ['ma', 'so', 'ten', 'muc'], ['gioi_thieu', 'doi_chieu_slide', 'khoi', 'dang_bai'], join(dir, 'chuong.yaml'), loi);
    if (info.ma !== ma) loi.them(join(dir, 'chuong.yaml'), `ma phải là "${ma}" (trùng tên thư mục)`);
    if (info.khoi !== undefined && !(ctx.cfg.khoi ?? []).includes(info.khoi)) loi.them(join(dir, 'chuong.yaml'), `khoi phải là một trong: ${(ctx.cfg.khoi ?? []).join(', ')}`);
    const muc = info.muc && typeof info.muc === 'object' ? info.muc : {};
    const the = existsSync(join(dir, 'the.yaml')) ? (docYaml(join(dir, 'the.yaml'), loi) ?? []) : [];
    const cauHoi = existsSync(join(dir, 'cau-hoi.yaml')) ? (docYaml(join(dir, 'cau-hoi.yaml'), loi) ?? []) : [];
    if (!Array.isArray(the)) loi.them(join(dir, 'the.yaml'), 'phải là danh sách thẻ');
    if (!Array.isArray(cauHoi)) loi.them(join(dir, 'cau-hoi.yaml'), 'phải là danh sách câu hỏi');
    for (const x of Array.isArray(the) ? the : []) {
      const noi = `${ma}/the.yaml > ${x?.id ?? '(chưa có id)'}`;
      ghiId(x?.id, noi, RE_ID, ma);
      if (x?.id) theCo.add(x.id);
      if (x?.muc !== undefined && !(String(x.muc) in muc)) loi.them(noi, `muc "${x.muc}" không có trong chuong.yaml`);
      kiemThe(x, noi, ch, loi, ctx);
    }
    for (const x of Array.isArray(cauHoi) ? cauHoi : []) {
      const noi = `${ma}/cau-hoi.yaml > ${x?.id ?? '(chưa có id)'}`;
      ghiId(x?.id, noi, RE_ID, ma);
      if (x?.muc !== undefined && !(String(x.muc) in muc)) loi.them(noi, `muc "${x.muc}" không có trong chuong.yaml`);
      kiemCau(x, noi, ch, loi, ctx);
      if (x && typeof x === 'object') kiemDangBai(x, x.nhom, info.dang_bai, noi, loi);
      if (x?.the !== undefined) cauCanThe.push([noi, x.the]);
    }
    chuong.push({ ...info, dir, the: Array.isArray(the) ? the : [], cauHoi: Array.isArray(cauHoi) ? cauHoi : [] });
  }
  for (const [noi, id] of cauCanThe) if (!theCo.has(id)) loi.them(noi, `thẻ "${id}" không có trong content/`);

  // Bài gộp: content/bai-gop/<mã>.yaml, mỗi file một bài; script tính ở content/bai-gop/tinh/.
  const dirGop = join(goc, THU_MUC_GOP);
  if (existsSync(dirGop)) {
    const chuongCo = new Set(chuong.map((c) => c.ma));
    const dangCo = new Map(chuong.map((c) => [c.ma, c.dang_bai]));
    for (const f of readdirSync(dirGop).filter((x) => /\.ya?ml$/.test(x)).sort()) {
      const g = docYaml(join(dirGop, f), loi);
      if (g == null) continue;
      const noi = `${THU_MUC_GOP}/${f}`;
      if (g.id !== undefined && f.replace(/\.ya?ml$/, '') !== g.id) loi.them(noi, `tên file phải trùng mã bài: ${g.id}.yaml`);
      ghiId(g.id, noi, RE_ID_GOP, null);
      kiemBaiGop(g, noi, dirGop, loi, ctx, chuongCo, theCo, dangCo);
      if (g && typeof g === 'object' && Array.isArray(g.cau)) baiGop.push({ ...g, dir: dirGop });
    }
  }
  return { chuong, baiGop, loi };
}
