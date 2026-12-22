// Tạo hai bản của mỗi hình SVG: bản sáng và bản tối.
// Lý do: hình hiện bằng thẻ <img>, nên bên trong hình không biết trang đang ở chế độ nào
// (currentColor luôn ra màu đen, @media prefers-color-scheme theo máy chứ không theo nút đổi giao diện).
// Build xuất cả hai bản; trang hiện bản khớp với nút đổi giao diện (xem .hinh-sang/.hinh-toi trong app.css).
//
// Hình được viết theo một trong ba kiểu:
//  1. Dùng currentColor cho nét và chữ: bản sáng tô chữ đen, bản tối tô chữ sáng.
//  2. Có khối @media (prefers-color-scheme: dark) {...} trong <style>: bản sáng bỏ khối đó,
//     bản tối áp dụng khối đó luôn (không phụ thuộc máy).
//  3. Màu viết cứng (fill="#..."): bản tối đổi màu theo bảng BANG_TOI dưới đây.
//     Màu nào chưa có trong bảng thì script kiểm tra báo lỗi.

export const MAU_CHU_SANG = '#0f0f0f';
export const MAU_CHU_TOI = '#f5f5f5';
const MAU_VANG = '#fde68a';
const MAU_CHU_TREN_VANG = '#1c1c1a';

// Màu cứng ở bản sáng -> màu ở bản tối. Nền sáng thành nền tối, chữ tối thành chữ sáng,
// ô tô màu nhạt thành cùng tông nhưng tối để chữ sáng vẫn đọc rõ.
export const BANG_TOI = {
  '#ffffff': '#1c1c1a', // nền hình
  '#1e293b': '#ececea', // nét và chữ chính
  '#1d4ed8': '#7db4ff', // mũi tên, chữ nhấn màu xanh
  '#dbeafe': '#1c2f4d', // ô xanh nhạt
  '#fde68a': '#d9a900', // ô vàng: giữ vàng đậm để khớp chữ "vùng vàng"; chữ nằm trên ô đổi sang màu tối
  '#e9d5ff': '#3b2a4d', // ô tím nhạt
  '#bbf7d0': '#173d26', // ô xanh lá nhạt
  '#e2e8f0': '#2a2f36', // ô xám nhạt
};

const RE_MEDIA_TOI = /@media\s*\(\s*prefers-color-scheme\s*:\s*dark\s*\)\s*\{/g;
const RE_MAU_CUNG = /\b(fill|stroke|stop-color|color)\s*=\s*"(#[0-9a-fA-F]{3,8})"/g;

// Tìm các khối @media dark, trả về [{ dau, cuoi, trong }] (dau..cuoi là cả khối, trong là phần giữa hai ngoặc).
function timKhoiMediaToi(svg) {
  const kq = [];
  for (const m of svg.matchAll(RE_MEDIA_TOI)) {
    const moNgoac = m.index + m[0].length - 1;
    let sau = 0;
    let i = moNgoac;
    for (; i < svg.length; i++) {
      if (svg[i] === '{') sau++;
      else if (svg[i] === '}' && --sau === 0) break;
    }
    if (sau !== 0) throw new Error('khối @media (prefers-color-scheme: dark) thiếu dấu }');
    kq.push({ dau: m.index, cuoi: i + 1, trong: svg.slice(moNgoac + 1, i) });
  }
  return kq;
}

function thayKhoi(svg, khoi, lay) {
  let out = '';
  let tu = 0;
  for (const k of khoi) {
    out += svg.slice(tu, k.dau) + lay(k);
    tu = k.cuoi;
  }
  return out + svg.slice(tu);
}

// Đặt màu chữ (cho currentColor) trên thẻ <svg> gốc.
function datMauChu(svg, mau) {
  return svg.replace(/<svg\b([^>]*)>/, (all, attrs) => {
    if (/\sstyle\s*=\s*"/.test(attrs)) return `<svg${attrs.replace(/\sstyle\s*=\s*"/, (s) => `${s}color:${mau};`)}>`;
    return `<svg${attrs} style="color:${mau}">`;
  });
}

// Các màu cứng chưa có bản tối (chỉ xét hình kiểu 3, tức không có khối @media dark).
export function mauChuaCoBanToi(svg) {
  if (timKhoiMediaToi(svg).length) return [];
  const thieu = new Set();
  for (const m of svg.matchAll(RE_MAU_CUNG)) {
    const mau = m[2].toLowerCase();
    if (!(chuanHoa(mau) in BANG_TOI)) thieu.add(m[2]);
  }
  return [...thieu];
}

function chuanHoa(mau) {
  const m = mau.toLowerCase();
  return /^#[0-9a-f]{3}$/.test(m) ? '#' + [...m.slice(1)].map((c) => c + c).join('') : m;
}

export function banSang(svg) {
  const khoi = timKhoiMediaToi(svg);
  return datMauChu(thayKhoi(svg, khoi, () => ''), MAU_CHU_SANG);
}

// Chữ nằm trên ô vàng (rect, circle, polygon) phải tối thì mới đọc được trên vàng đậm ở bản tối.
function chuTrenVang(svg) {
  const so = (a, ten) => parseFloat(thuocTinh(a, ten) ?? '0');
  const hinh = [...svg.matchAll(/<(rect|circle|polygon)\b([^>]*?)\/?>/g)]
    .map(([, loai, a]) => ({ loai, a, mau: thuocTinh(a, 'fill')?.toLowerCase() }))
    .filter((h) => h.mau && h.mau !== 'none');
  if (!hinh.some((h) => h.mau === MAU_VANG)) return svg;
  // Điểm nằm trong đa giác: đếm số cạnh cắt tia đi sang phải (lẻ là trong).
  const trongDaGiac = (a, x, y) => {
    const d = (thuocTinh(a, 'points') ?? '').trim().split(/\s+/).map((c) => c.split(',').map(Number));
    return d.reduce((trong, [x1, y1], i) => {
      const [x2, y2] = d[(i + 1) % d.length];
      return y1 > y !== y2 > y && x < x1 + ((y - y1) / (y2 - y1)) * (x2 - x1) ? !trong : trong;
    }, false);
  };
  const chua = ({ loai, a }, x, y) =>
    loai === 'polygon'
      ? trongDaGiac(a, x, y)
      : loai === 'circle'
      ? Math.hypot(x - so(a, 'cx'), y - so(a, 'cy')) <= so(a, 'r')
      : x >= so(a, 'x') && x <= so(a, 'x') + so(a, 'width') && y >= so(a, 'y') && y <= so(a, 'y') + so(a, 'height');
  return svg.replace(/<text\b([^>]*)>/g, (all, a) => {
    const x = so(a, 'x');
    // Tâm chữ nằm trên đường chân chữ khoảng 0.3 cỡ chữ.
    const y = so(a, 'y') - 0.3 * (parseFloat(thuocTinh(a, 'font-size') ?? '') || 16);
    // Hình vẽ sau nằm trên: chỉ đổi màu khi hình trên cùng tại chỗ đó là màu vàng.
    if (hinh.findLast((h) => chua(h, x, y))?.mau !== MAU_VANG) return all;
    return /\sfill="/.test(a) ? all.replace(/\sfill="[^"]*"/, ` fill="${MAU_CHU_TREN_VANG}"`) : `<text fill="${MAU_CHU_TREN_VANG}"${a}>`;
  });
}

export function banToi(svg) {
  const khoi = timKhoiMediaToi(svg);
  let out;
  if (khoi.length) {
    // Quy tắc trong khối @media đứng sau quy tắc thường nên vẫn thắng khi bỏ vỏ @media.
    out = thayKhoi(svg, khoi, (k) => k.trong);
  } else {
    out = chuTrenVang(svg).replace(RE_MAU_CUNG, (all, ten, mau) => {
      const moi = BANG_TOI[chuanHoa(mau)];
      return moi ? `${ten}="${moi}"` : all;
    });
  }
  return datMauChu(out, MAU_CHU_TOI);
}

// Lỗi XML hay gặp làm trình duyệt không vẽ được hình (hình trống): dấu & hoặc < chưa viết thành &amp; &lt;.
export function loiXml(svg) {
  const loi = [];
  const bo = svg.replace(/<!--[\s\S]*?-->/g, '').replace(/<!\[CDATA\[[\s\S]*?\]\]>/g, '');
  if (/&(?!(#\d+|#x[0-9a-fA-F]+|[a-zA-Z][a-zA-Z0-9]*);)/.test(bo)) loi.push('có dấu & chưa viết thành &amp;');
  if (/<(?![a-zA-Z/?!])/.test(bo)) loi.push('có dấu < chưa viết thành &lt;');
  if (!/^\s*(<\?xml[^>]*\?>\s*)?<svg\b/.test(bo)) loi.push('file không bắt đầu bằng thẻ <svg>');
  return loi;
}

// Tên file bản tối: hinh/for.svg -> hinh/for.toi.svg
export const tenBanToi = (duongDan) => duongDan.replace(/\.svg$/i, '.toi.svg');

// Chữ nằm ngoài viewBox thì trang cắt mất (ví dụ nhãn ở y = 208 trong hình cao 195 không hiện).
// Ước lượng: chiều ngang mỗi ký tự khoảng 0.45 cỡ chữ (hơi thấp để không báo oan; chỉ bắt lỗi lộ rõ), phần nhô lên trên đường chân chữ 0.8, xuống dưới 0.2.
// Bỏ qua chữ có transform (chính nó hoặc <g> bao ngoài) vì không tính được vị trí thật.
const THAM_SO_CHU = { ngang: 0.45, tren: 0.8, duoi: 0.2, du: 1 };
const GIAI_MA = { '&amp;': '&', '&lt;': '<', '&gt;': '>', '&quot;': '"', '&apos;': "'" };

function thuocTinh(chuoi, ten) {
  const m = new RegExp(`(?:^|\\s)${ten}\\s*=\\s*"([^"]*)"`).exec(chuoi);
  return m ? m[1] : undefined;
}

export function chuNgoaiViewBox(svg) {
  const vb = /viewBox\s*=\s*"([^"]+)"/.exec(svg)?.[1]?.trim().split(/[\s,]+/).map(Number);
  if (!vb || vb.length !== 4 || vb.some((x) => !Number.isFinite(x))) return [];
  const [x0, y0, w, h] = vb;
  const [x1, y1] = [x0 + w, y0 + h];
  const goc = /<svg\b([^>]*)>/.exec(svg)?.[1] ?? '';
  const coChuGoc = parseFloat(thuocTinh(goc, 'font-size')) || 16;
  const loi = [];
  const ngan = [];
  const bo = svg.replace(/<!--[\s\S]*?-->/g, '');
  const re = /<(\/?)([a-zA-Z][\w:-]*)([^>]*?)(\/?)>/g;
  let m;
  while ((m = re.exec(bo))) {
    const [all, dong, ten, thuoc, tuDong] = m;
    if (ten === 'g') {
      if (dong) ngan.pop();
      else if (!tuDong) ngan.push(/\btransform\s*=/.test(thuoc));
      continue;
    }
    if (ten !== 'text' || dong) continue;
    const hetText = bo.indexOf('</text>', re.lastIndex);
    if (hetText < 0) continue;
    const noiDung = bo.slice(re.lastIndex, hetText).replace(/<[^>]+>/g, '').replace(/&[a-z]+;/g, (e) => GIAI_MA[e] ?? 'x').trim();
    if (!noiDung || ngan.includes(true) || /\btransform\s*=/.test(thuoc)) continue;
    const x = parseFloat(thuocTinh(thuoc, 'x'));
    const y = parseFloat(thuocTinh(thuoc, 'y'));
    if (!Number.isFinite(x) || !Number.isFinite(y)) continue;
    const co = parseFloat(thuocTinh(thuoc, 'font-size')) || coChuGoc;
    const rong = [...noiDung].length * co * THAM_SO_CHU.ngang;
    const neo = thuocTinh(thuoc, 'text-anchor') ?? 'start';
    const [trai, phai] = neo === 'middle' ? [x - rong / 2, x + rong / 2] : neo === 'end' ? [x - rong, x] : [x, x + rong];
    const du = THAM_SO_CHU.du;
    const ra = [];
    if (y + THAM_SO_CHU.duoi * co > y1 + du) ra.push(`dưới đáy (y = ${y}, đáy viewBox ${y1})`);
    if (y - THAM_SO_CHU.tren * co < y0 - du) ra.push(`trên đỉnh (y = ${y}, đỉnh viewBox ${y0})`);
    if (trai < x0 - du) ra.push(`bên trái (x = ${+trai.toFixed(1)}, mép viewBox ${x0})`);
    if (phai > x1 + du) ra.push(`bên phải (ước lượng tới x = ${+phai.toFixed(1)}, mép viewBox ${x1})`);
    if (ra.length) loi.push(`chữ "${noiDung.slice(0, 40)}" nằm ngoài viewBox: ${ra.join('; ')}`);
  }
  return loi;
}

