// Ghép đề thi thử từ phần để riêng (nhom: thi-thu). Hàm thuần, kết quả cố định với cùng dữ liệu.
// Cấu hình: config/site.yaml > thi_thu.phan. Mỗi phần: so_nhom bài gộp của khối đó, phần còn lại là câu lẻ của các
// chương trong `chuong` (rải đều các chương). Các đề không trùng câu, không trùng bài gộp.
// Hai phần có thể cùng khối (một mẫu, hai mẫu): bài gộp có nhãn `chuong` chỉ vào phần chứa đủ mọi nhãn của nó,
// và mỗi bài gộp chỉ dùng một lần.
// Số đề = số đề nhiều nhất ghép được, không quá so_de_toi_da.
import { createHash } from 'node:crypto';

const bam = (s) => createHash('sha1').update(s).digest('hex');
const theoBam = (a, b) => bam(a.id).localeCompare(bam(b.id));

/**
 * @param {{ cau: Record<string, Array<{id}>>, nhom: Record<string, Array<{id, so_cau, chuong?: string[]}>> }} kho
 *   cau: câu lẻ để riêng theo chương; nhom: bài gộp để riêng theo khối (so_cau: số câu con)
 * @param {object} tt cấu hình thi_thu
 * @returns {{ de: Array<{ so, phan: Array<{ khoi, ten, muc: Array<{nhom}|{cau}> }> }>, gioiHan: string[] }}
 */
export function ghepDe(kho, tt) {
  const phan = tt.phan ?? [];
  const thu = (soDe) => {
    const de = Array.from({ length: soDe }, (_, e) => ({ so: e + 1, phan: [] }));
    const daDung = new Set(); // bài gộp đã chia cho phần trước
    for (const p of phan) {
      const nhom = (kho.nhom[p.khoi] ?? [])
        .filter((g) => !daDung.has(g.id) && (g.chuong ?? []).every((m) => (p.chuong ?? []).includes(m)))
        .sort(theoBam);
      if (nhom.length < p.so_nhom * soDe) return { thieu: `${p.ten}: có ${nhom.length} bài gộp, ${soDe} đề cần ${p.so_nhom * soDe}` };
      // Chia bài gộp: đề e lấy các bài e, e + soDe, ...; bài lớn trước để tổng câu không vượt so_cau.
      nhom.sort((a, b) => b.so_cau - a.so_cau || theoBam(a, b));
      const nhomDe = de.map(() => []);
      for (let k = 0; k < p.so_nhom * soDe; k++) {
        // đề đang có ít câu nhất nhận bài tiếp theo
        const e = nhomDe
          .map((ds, i) => [ds.length < p.so_nhom ? ds.reduce((s, g) => s + g.so_cau, 0) : Infinity, i])
          .sort((a, b) => a[0] - b[0] || a[1] - b[1])[0][1];
        nhomDe[e].push(nhom[k]);
        daDung.add(nhom[k].id);
      }
      const canLe = nhomDe.map((ds) => p.so_cau - ds.reduce((s, g) => s + g.so_cau, 0));
      const vuot = canLe.findIndex((x) => x < 0);
      if (vuot >= 0) return { thieu: `${p.ten}: các bài gộp của đề ${vuot + 1} có ${p.so_cau - canLe[vuot]} câu, quá ${p.so_cau} câu của phần` };
      const ro = Object.fromEntries((p.chuong ?? []).map((m) => [m, [...(kho.cau[m] ?? [])].sort(theoBam)]));
      const coLe = Object.values(ro).reduce((s, ds) => s + ds.length, 0);
      const tongLe = canLe.reduce((a, b) => a + b, 0);
      if (coLe < tongLe) return { thieu: `${p.ten}: có ${coLe} câu lẻ để riêng (${(p.chuong ?? []).join(', ') || 'chưa khai báo chương'}), ${soDe} đề cần ${tongLe}` };
      de.forEach((d, e) => {
        const muc = nhomDe[e].map((g) => ({ nhom: g.id }));
        const dem = {};
        for (let k = 0; k < canLe[e]; k++) {
          // chương còn câu mà đề này lấy ít nhất
          const m = Object.keys(ro)
            .filter((x) => ro[x].length)
            .sort((a, b) => (dem[a] ?? 0) - (dem[b] ?? 0) || ro[b].length - ro[a].length)[0];
          dem[m] = (dem[m] ?? 0) + 1;
          muc.push({ cau: ro[m].shift().id });
        }
        d.phan.push({ khoi: p.khoi, ten: p.ten, muc });
      });
    }
    return { de };
  };
  const toiDa = tt.so_de_toi_da ?? 4;
  let soDe = toiDa;
  let r = thu(soDe);
  let thieu = null;
  while (r.thieu && soDe > 0) {
    thieu = `đề thứ ${soDe}: ${r.thieu}`;
    r = thu(--soDe);
  }
  return { de: r.de ?? [], gioiHan: soDe < toiDa && thieu ? [thieu] : [] };
}
