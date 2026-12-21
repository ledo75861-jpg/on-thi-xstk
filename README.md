# Ôn thi Xác suất và Thống kê (MT2013)

Trang tĩnh ôn thi cuối kỳ môn Xác suất và Thống kê, ĐH Bách Khoa TP.HCM: học theo thẻ, luyện trắc nghiệm 5 phương án
và điền số, bài gộp nhiều câu dùng chung số liệu, thi thử 22 câu trong 70 phút chấm như đề thật (sai trừ 25%),
bảng tra chuẩn, Student, Fisher mở ngay tại câu hỏi. Công thức hiển thị bằng KaTeX.

## Chạy trên máy

Cần Node 20+ và Python 3 (scipy, pyyaml để sinh và kiểm bảng tra).

```
npm ci && pip install scipy pyyaml
npm run kiem-tra                  # kiểm toàn bộ content/ (chỉ in câu, thẻ bị lỗi)
npm run kiem-tra -- --chuong c5   # chỉ in lỗi của chương c5
npm test                          # test script kiểm tra và phần chấm của trang
npm run dev                       # build rồi mở trang ở http://127.0.0.1:8080/
```

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `content/cX/` | Nội dung từng chương: thẻ, câu hỏi, hình, script tính số. Xem `docs/data-format.md`. |
| `content/bai-gop/` | Bài gộp: nhóm 2–4 câu dùng chung số liệu, gắn nhãn các chương liên quan. |
| `content/_mau/` | Chương mẫu rỗng và bài gộp mẫu rỗng để chép. |
| `config/` | Đề thi thử (`site.yaml`), kiểm tra (`kiem-tra.yaml`), bảng tra (`bang-tra.yaml`). |
| `bang-tra/` | Bảng tra do `tools/bang-tra/tao.py` sinh ra. |
| `tools/` | Script kiểm tra, build, sinh bảng tra, giải độc lập. |

Cấu trúc đề thi thử dựa theo mô tả đề năm nay, chưa phải cấu trúc chính thức. Không đưa slide, giáo trình hay ảnh
chụp quiz, đề ôn tập lên repo.
