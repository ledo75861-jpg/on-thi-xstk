# Định dạng dữ liệu

`npm run kiem-tra` kiểm mọi điều dưới đây; CI chạy lại trên mỗi PR, không qua thì không gộp được.
Mẫu rỗng để chép: `content/_mau/` (chương) và `content/_mau/bai-gop/bg-mau.yaml` (bài gộp).

## 1. Thư mục

```
content/cX/            một chương (c1 … c8); danh sách chương do build tự tạo từ các thư mục này
  chuong.yaml          ma, so, ten, khoi, muc, dang_bai (danh sách dạng bài, mục 4)
  the.yaml             thẻ học, theo thứ tự học
  cau-hoi.yaml         câu lẻ (luyện và để riêng cho thi thử)
  hinh/  tinh/         hình SVG, script Python tính số
content/bai-gop/       bài gộp, mỗi file một bài: <mã>.yaml; script ở content/bai-gop/tinh/
config/                site.yaml (đề thi thử), kiem-tra.yaml (mã lỗi, số câu), bang-tra.yaml (bảng tra)
```

Thread chương chỉ sửa `content/cX/` của mình; thread bài gộp chỉ thêm file trong `content/bai-gop/`.
Mã cố định sau khi gộp (tiến độ lưu theo mã): thẻ, câu `cX-chu-thuong-khong-dau`; bài gộp `bg-...`.
Chuỗi YAML có `{{`, `$...: `, dấu phẩy trong `{ }` thì đặt trong nháy đơn `'...'`.

## 2. Công thức, số

- KaTeX: `$...$` trong dòng, `$$...$$` dòng riêng; `\$` là dấu $ thường. Công thức lỗi là lỗi.
- Số dùng dấu chấm thập phân. Phương án là số: tối đa 4 chữ số thập phân, do script tính ra (không gõ tay),
  cách kết quả đúng ít nhất max(0.001, 1% × |kết quả|) (đề thật chấm "số gần nhất").
- Tra bảng trong script: `from bang import z, phi, t, F, t_bang, lam_tron` (`tools/tinh/bang.py`).
  Phân vị đã làm tròn 2 chữ số theo quy ước của đề (`t(0.025, 15)` = 2.13; `z(0.05)` = 1.64).

## 3. Thẻ (`the.yaml`)

```yaml
- id: c5-ty-le-mau
  muc: "5.2"
  tieu_de: Tỷ lệ mẫu $f$
  loai: khai-niem        # khai-niem | bay | dieu-kien | noi-phan | vi-du | tom-tat
  ky_hieu_khac: Giáo trình ký hiệu $\hat p$, slide ký hiệu $f$.
  khoi:
    - md: |              # Markdown + KaTeX, bảng GFM
        **Tỷ lệ mẫu** $f$ là ... (định nghĩa một câu)
        Câu hỏi đời thường mà khái niệm trả lời?
        Ví dụ có số ... Hình 5.1 ...
    - hinh: hinh/ty-le.svg
      chu_thich: Hình 5.1. ...
    - bay: Tên bẫy
      md: Chỗ dễ nhầm.
```

**Cách viết thẻ mới** (góp ý duyệt 22/12/2026; thẻ có khối `nho` được coi là thẻ mới):

- Một thẻ một ý, khoảng 60–90 chữ (không kể công thức và "Vì sao?"). Người đọc gần như chưa biết gì về XSTK.
- Thứ tự: tình huống đời thường (1–2 câu) → ý chính bằng lời thường (1 câu) → một ví dụ làm tới kết quả, có hình →
  một câu để nhớ (`- nho: ...`). Thuật ngữ, ký hiệu chỉ xuất hiện sau khi người đọc hiểu nó chỉ cái gì.
- Chứng minh, lý do sâu, cách làm tròn: `- vi_sao: |` (bấm mới mở). Số trang slide, cách gọi (2a)…: `ky_hieu_khac`.
- Hình ngay sau đoạn nói về nó, một ý, cao tối đa ~220 px, viewBox rộng tối đa ~460.
- Ở màn hình 1366 × 768 phải thấy nút "Đã hiểu, tiếp" mà không cuộn: `npm run build && npm run do-the` (thẻ mới
  vượt là lỗi, thẻ cũ chỉ nhắc).
- Mỗi chương một ví dụ xuyên suốt.
- Bảng trong thẻ căn trái sẵn; cột số muốn căn phải ghi `|--:|`. Công thức trong ô dùng `\dfrac`.
- Ô vàng `#fde68a` trong SVG ở nền tối vẫn vàng đậm (chữ đè lên ô tự đổi sang tối), nên chữ gọi "vùng vàng" được.

Thẻ cũ (chưa viết lại):

- `khai-niem`: khối md đầu có câu hỏi (dấu "?") trong 3 dòng đầu. Mỗi thẻ tối đa một bẫy; `bay` có đúng một.
- `dieu-kien` ghi `phuong_phap` (khoang-tin-cay, kiem-dinh-trung-binh, kiem-dinh-ty-le, anova, hoi-quy);
  `noi-phan` ghi `chuong_lien_quan: [c1, c3]`.
- Thẻ cũ dài khoảng một màn hình: trên 32 dòng ước tính thì cảnh báo, trên 45 dòng là lỗi.
- Hình: SVG có `viewBox`, đặt ngay sau khối md nhắc "Hình <số>"; màu dùng `currentColor`, khối
  `@media (prefers-color-scheme: dark)`, hoặc màu trong `BANG_TOI` (`tools/lib/hinh.mjs`).
  Chữ (`<text>` có `x`, `y`) nằm ngoài `viewBox` là lỗi (trang cắt mất chữ); `kiem-tra` ước lượng bề ngang chữ nên chỉ bắt lỗi lộ rõ.

## 4. Câu lẻ (`cau-hoi.yaml`)

```yaml
- id: c5-z-ty-le
  nhom: luyen-tap        # luyen-tap (mặc định) | thi-thu (để riêng cho đề thi thử, chỉ trắc nghiệm)
  loai: trac-nghiem      # trac-nghiem (mặc định) | dien (điền số, chỉ ở phần luyện; chấm lệch tối đa 0.0005)
  dang: tinh             # nhan-dien | dieu-kien | tinh | ket-luan | ly-thuyet
  the: c5-ty-le-mau      # làm sai thì nút "Xem lại thẻ" mở thẻ này
  dang_bai: ty-le        # dạng bài, một mã trong chuong.yaml > dang_bai; bắt buộc với câu luyện
  muc: "5.2"
  nguon: { loai: moi }   # moi | slide | giao-trinh (chi_tiet có số trang) | de-cu (chi_tiet; dap_an_goc; ghi_chu_dap_an_goc nếu gốc sai)
  tinh: tinh/ty-le.py    # def tinh(bt): return {...}; trả cả giá trị của từng phương án sai
  bien_the:              # ít nhất 3; script kiểm tra chạy lại và so từng giá trị
    - { n: 200, x: 14, p0: 0.05, zqs: 1.2978, sai_f: 1.1085, ... }
  de: 'Kiểm {{n}} sản phẩm thấy {{x}} lỗi. Với $H_0: p = {{p0}}$, thống kê $z$ là'
  dap_an: '{{zqs}}'
  sai:                   # đúng 4 (5 phương án A–E); loi: mã trong config/kiem-tra.yaml > loi
    - { chon: '{{sai_f}}', loi: f-thay-p0, vi_sao: 'Dùng $f$ thay $p_0$ ở mẫu số.' }
    - { chon: Các câu kia sai, loi: khac, vi_sao: ... }   # viết đúng chữ này; trang để cuối (E)
  ket_qua: '{{zqs}}'     # bắt buộc khi dap_an là "Các câu kia sai" và các phương án khác là số
  giai_thich: |
    Mẫu số dùng $p_0$ vì ta tính trong điều kiện $H_0$ đúng ...
```

- Dạng bài (`dang_bai`): trang tính mức vững theo dạng, không theo từng câu. Khai trong `chuong.yaml`:
  `dang_bai: { ty-le: Kiểm định tỷ lệ một mẫu, ... }`. Mỗi dạng cần ít nhất 4 câu lẻ để luyện
  (`config/site.yaml > luyen_tap.muc_vung.vung`); ít hơn là lỗi. Tên dạng chỉ hiện sau khi trả lời.
- Câu `ly-thuyet` ghi nguồn slide hoặc giáo trình kèm số trang. Câu `tinh` phải có script.
- Câu `dien`: đáp số làm tròn 4 chữ số thập phân, script không làm tròn ở bước giữa. Trang tự hiện lời nhắc
  làm tròn dưới đề, không cần ghi lại trong `de`.
- Cấm phương án dựa vào phương án khác ("Cả A và B đều đúng"); đề không nhắc "câu trên", "câu 14".
- Độ cân phương án (đếm ký tự, bỏ `$`): mỗi chương, "luôn chọn phương án dài nhất" trúng quá 30% là lỗi;
  đáp án đúng dài lệch quá 30% so với trung bình phương án sai thì cảnh báo.

## 5. Bài gộp (`content/bai-gop/<mã>.yaml`)

```yaml
id: bg-kd-tuoi-tho
khoi: kiem-dinh          # xac-suat | kiem-dinh | anova | hoi-quy
chuong: [c4, c5]         # nhãn mọi chương của câu con và thẻ liên quan; chương phải có sẵn
nhom: luyen-tap          # luyen-tap | thi-thu
tieu_de: ...
nguon: { loai: moi }
tinh: tinh/ten.py        # một script, một bộ bien_the cho cả bài
bien_the: [ ... ]
so_lieu: |               # số liệu chung (bảng GFM được), dùng {{biến}}
  | Nhóm | $n$ | $\bar x$ | $f$ |
cau:                     # 2–4 câu trắc nghiệm, buoc theo thứ tự nhan-dien → dieu-kien → tinh → ket-luan
  - { buoc: nhan-dien, chuong: c5, the: c5-..., dang_bai: ty-le, de, dap_an, sai (4), giai_thich, ket_qua? }
```

Mã câu con là `<mã bài>-1`, `-2`, … (trang tự đặt). `dang_bai` là dạng của chương ghi ở `chuong` của câu con,
bắt buộc với bài luyện; kết quả tính chung vào mức vững của dạng đó.

- `so_lieu` chỉ kể tình huống và số liệu; ký hiệu trong bảng giới thiệu bằng lời, độ lệch chuẩn ghi rõ đã hiệu
  chỉnh hay chưa. $H_0$, $H_1$, $\alpha$, độ tin cậy ghi trong từng câu cần tới; nhiều nhóm thì tham số mang tên
  nhóm ($\mu_B$, $p_B$) và câu nói rõ đang xét nhóm nào.
- Câu sau (kể cả phương án của nó) không được làm lộ đáp án câu trước.

## 6. Trang, đề thi thử, bảng tra

- `npm run build` tạo `dist/`; `npm run dev` build rồi mở trang thử ở http://127.0.0.1:8080/.
- Luyện tập (`config/site.yaml > luyen_tap`): mức vững của dạng tính từ 5 câu làm gần đây nhất (mỗi câu tính lần
  cuối; `muc_vung`); mỗi lượt lấy câu sai lần trước, một câu của dạng đã vững, rồi chia theo `trong_so`.
- Đề thi thử (`config/site.yaml > thi_thu`): 22 câu, 70 phút, chấm +1 / −0.25 / 0, quy về thang 10, âm tính 0,
  làm tròn mức 0.5. Mỗi phần lấy `so_nhom` bài gộp để riêng của khối và câu lẻ để riêng của các chương trong phần.
  Hai phần cùng khối (một mẫu, hai mẫu): bài gộp chỉ vào phần có `chuong` chứa đủ mọi nhãn chương của bài.
  Các đề không trùng câu; số đề tối đa `so_de_toi_da`.
- Bảng tra: sửa `config/bang-tra.yaml` rồi `npm run bang-tra` (cần scipy); CI so lại với `doi_chieu`.
- Giải độc lập: `npm run giai-doc-lap -- xuat --chuong c5 > de.md` (đưa agent phụ file này và bảng tra),
  rồi `npm run giai-doc-lap -- so --chuong c5 tra-loi.json`.
- Nút "Báo lỗi câu này": `bao_loi.form_url` (Google Form) hoặc để trống để mở issue GitHub có sẵn mã câu.
- GitHub Pages: Settings → Pages → Source = GitHub Actions.
