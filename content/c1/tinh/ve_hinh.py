"""Vẽ các hình SVG của chương 1 vào ../hinh/ (chạy: python3 content/c1/tinh/ve_hinh.py).
Số trên hình lấy đúng từ ví dụ trong thẻ (xem the.yaml). Màu chỉ dùng currentColor và các màu trong BANG_TOI."""
from math import comb
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'hinh'
INK, BLUE, YEL, GREY, XANH = 'currentColor', '#1d4ed8', '#fde68a', '#e2e8f0', '#dbeafe'


def svg(w, h, body, name):
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="sans-serif" font-size="18">{body}</svg>\n', encoding='utf-8')


def tx(x, y, s, a='middle', fill=INK, size=None, bold=False):
    e = (f' font-size="{size}"' if size else '') + (' font-weight="bold"' if bold else '')
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" fill="{fill}"{e}>{s}</text>'


def rc(x, y, w, h, fill=GREY, stroke=INK, sw=1.5):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def ln(x1, y1, x2, y2, w=1.5, dash=None, stroke=INK):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"{d}/>'


def hang_xuc_xac(y, tap, nhan, mau):
    b = [tx(10, y + 30, nhan, 'start', bold=True)]
    for i in range(1, 7):
        x = 70 + (i - 1) * 62
        b.append(rc(x, y, 54, 44, mau if i in tap else 'none'))
        b.append(tx(x + 27, y + 29, str(i)))
    return ''.join(b)


def h11():
    """Hình 1.1: sáu biến cố sơ cấp của một con xúc xắc; D = chia hết cho 3."""
    b = [tx(10, 24, 'Không gian mẫu Ω: 6 biến cố sơ cấp', 'start', size=16), hang_xuc_xac(36, {3, 6}, 'D', YEL),
         tx(10, 112, 'Vùng vàng: D = {3, 6} gồm 2 biến cố sơ cấp', 'start', size=16)]
    svg(460, 124, ''.join(b), 'bien-co.svg')


def h12():
    """Hình 1.2: B (chẵn), C (lẻ), D (chia hết cho 3) trên cùng 6 mặt."""
    b = [hang_xuc_xac(12, {2, 4, 6}, 'B', YEL), hang_xuc_xac(72, {1, 3, 5}, 'C', XANH), hang_xuc_xac(132, {3, 6}, 'D', GREY),
         tx(10, 204, 'B và C: không chung ô nào, hợp đủ 6 ô (đối lập)', 'start', size=16),
         tx(10, 228, 'B và D: chung đúng ô 6 (không xung khắc)', 'start', size=16)]
    svg(460, 240, ''.join(b), 'quan-he.svg')


def h13():
    """Hình 1.3: lưới 6x6 hai con xúc xắc; vàng = tổng 7, viền xanh = có ít nhất một mặt 6."""
    b = [tx(240, 18, 'con thứ hai', size=15), tx(14, 160, 'con 1', 'start', size=15)]
    x0, y0, c = 70, 28, 44
    for i in range(1, 7):
        b.append(tx(x0 + (i - 1) * c + c / 2, y0 + 18 - 2, str(i), size=15) if False else '')
    for r in range(1, 7):
        b.append(tx(x0 - 10, y0 + (r - 1) * c + 28, str(r), 'end', size=15))
        for k in range(1, 7):
            x, y = x0 + (k - 1) * c, y0 + (r - 1) * c
            tong7 = r + k == 7
            co6 = r == 6 or k == 6
            b.append(rc(x, y, c, c, YEL if tong7 else 'none', BLUE if co6 else INK, 2.5 if co6 else 1))
            b.append(tx(x + c / 2, y + 28, f'{r}{k}', size=14))
    b.append(tx(x0, y0 + 6 * c + 22, 'Vàng: tổng bằng 7 (6 ô)   Viền xanh: có mặt 6 (11 ô)', 'start', size=15))
    svg(460, y0 + 6 * c + 36, ''.join(b), 'hai-xuc-xac.svg')


def h14():
    """Hình 1.4: tần suất mặt sấp của bốn người gieo đồng xu (số liệu slide ch.1 tr.29) hội tụ về 0.5."""
    d = [('Buffon', 4040, 2048), ('Kerrich', 10000, 5067), ('Pearson 1', 12000, 6019), ('Pearson 2', 24000, 12012)]
    x0, x1, yb, yt = 80, 440, 190, 40
    Y = lambda f: yb - (f - 0.49) / 0.03 * (yb - yt)
    b = [ln(x0, yb, x1, yb), ln(x0, yb, x0, yt - 10), ln(x0, Y(0.5), x1, Y(0.5), 1.5, '6 4', BLUE),
         tx(x0 - 8, Y(0.5) + 5, '0.5', 'end', BLUE), tx(x0 - 8, Y(0.52) + 5, '0.52', 'end', size=14), tx(x0 - 8, Y(0.49) + 5, '0.49', 'end', size=14)]
    for i, (ten, n, k) in enumerate(d):
        x = x0 + 50 + i * 90
        f = k / n
        b.append(f'<circle cx="{x}" cy="{Y(f):.1f}" r="6" fill="{YEL}" stroke="{INK}" stroke-width="1.5"/>')
        b.append(tx(x, Y(f) - 12, f'{f:.4f}', size=14))
        b.append(tx(x, yb + 20, f'n={n}', size=13))
        b.append(tx(x, yb + 38, ten, size=13))
    svg(460, 245, ''.join(b), 'tan-suat.svg')


def h15():
    """Hình 1.5: hai hình tròn A, B của lớp 40 học sinh: 15 chỉ A, 7 cả hai, 11 chỉ B, 7 không."""
    b = [rc(10, 10, 440, 190, 'none'),
         f'<circle cx="170" cy="105" r="75" fill="{YEL}" fill-opacity="0.7" stroke="{INK}" stroke-width="1.5"/>',
         f'<circle cx="290" cy="105" r="75" fill="{XANH}" fill-opacity="0.7" stroke="{INK}" stroke-width="1.5"/>',
         tx(120, 112, '15'), tx(230, 112, '7', bold=True), tx(340, 112, '11'), tx(425, 190, '7', 'end'),
         tx(120, 38, 'A: bóng đá', 'end', size=15), tx(340, 38, 'B: bơi', 'start', size=15), tx(230, 215, 'Cả lớp 40 học sinh', size=15)]
    svg(460, 226, ''.join(b), 'venn.svg')


def cay(ten, goc, nhanh, ten_file, w=460, h=None):
    """Cây hai tầng: nhanh = [(nhãn nhánh 1, xs1, [(nhãn nhánh 2, xs2, kết quả)...]), ...]."""
    b = []
    n2 = sum(len(c[2]) for c in nhanh)
    h = h or 40 + n2 * 34
    hang, ycur = [], 24
    for lab, p, con in nhanh:
        ys = [ycur + 34 * i for i in range(len(con))]
        ycur += 34 * len(con)
        hang.append((sum(ys) / len(ys), ys))
    goc_y = sum(y1 for y1, _ in hang) / len(hang)   # gốc nằm giữa các nhánh
    for (lab, p, con), (y1, ys) in zip(nhanh, hang):
        # Số ghi phía ngoài đường nhánh (nhánh đi lên: phía trên; đi xuống: phía dưới) để không bị gạch ngang.
        yl = goc_y + (y1 - goc_y) * (150 - 60) / 130
        b += [ln(60, goc_y, 190, y1), tx(150, yl - 7 if y1 <= goc_y else yl + 17, p, size=14), rc(190, y1 - 14, 66, 28, 'none'), tx(223, y1 + 5, lab, size=15)]
        for (l2, p2, kq), y in zip(con, ys):
            giua = (y1 + y) / 2
            b += [ln(256, y1, 300, y), tx(278, giua - 6 if y <= y1 else giua + 15, p2, size=13), tx(306, y + 5, f'{l2}: {kq}', 'start', size=14)]
    b.append(tx(10, goc_y + 5, goc, 'start', size=15))
    svg(w, h, ''.join(b), ten_file)


def h16():
    """Hình 1.6: rút 2 bi không hoàn lại từ hộp 5 đỏ 5 vàng; viền cây theo xác suất có điều kiện."""
    cay('', 'Hộp', [('Đ₁', '5/10', [('Đ₂', '4/9', '5/10·4/9 = 2/9'), ('V₂', '5/9', '5/10·5/9 = 5/18')]),
                    ('V₁', '5/10', [('Đ₂', '5/9', '5/10·5/9 = 5/18'), ('V₂', '4/9', '5/10·4/9 = 2/9')])], 'cay-nhan.svg', w=470)


def h17():
    """Hình 1.7: phân phối Bernoulli n = 6, p = 0.3."""
    n, p = 6, 0.3
    v = [comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
    x0, yb, ht = 50, 190, 150
    b = [ln(30, yb, 440, yb)]
    for k, pk in enumerate(v):
        x = x0 + k * 55
        h = pk / max(v) * ht
        b.append(rc(x, yb - h, 40, h, YEL if k == 2 else XANH))
        b.append(tx(x + 20, yb - h - 6, f'{pk:.4f}', size=12))
        b.append(tx(x + 20, yb + 20, f'k={k}'))
    b.append(tx(30, 236, 'Vàng: k = 2, cao nhất (P = 0.3241)', 'start', size=15))
    svg(460, 250, ''.join(b), 'bernoulli.svg')


def h18():
    """Hình 1.8: cây toàn phần, ba phân xưởng 45% / 35% / 20%, phế phẩm 1% / 2% / 4%."""
    cay('', 'Kho', [('H₁', '0.45', [('F', '0.01', '0.0045')]), ('H₂', '0.35', [('F', '0.02', '0.007')]),
                    ('H₃', '0.20', [('F', '0.04', '0.008')])], 'cay-toan-phan.svg', w=470)


def h19():
    """Hình 1.9: 10 000 người, 0.5% mắc bệnh, xét nghiệm 100% dương ở người bệnh, 4% dương ở người khỏe."""
    ben, kh_duong = 50, 398
    W = 360
    t = ben + kh_duong
    b = [tx(10, 24, '10 000 người cho xét nghiệm', 'start', size=16),
         rc(10, 40, W * ben / t, 40, YEL), rc(10 + W * ben / t, 40, W * kh_duong / t, 40, XANH),
         tx(10 + W * ben / t / 2, 66, '50', size=15), tx(10 + W * ben / t + W * kh_duong / t / 2, 66, '398 người khỏe dương tính giả', size=15),
         tx(10, 104, 'Vàng: 50 người bệnh, đều dương tính', 'start', size=15),
         tx(10, 130, 'Xanh: 4% của 9 950 người khỏe = 398', 'start', size=15),
         tx(10, 160, 'Trong 448 người dương tính chỉ 50 người bệnh', 'start', size=15, bold=True)]
    svg(460, 176, ''.join(b), 'bayes.svg')


for f in (h11, h12, h13, h14, h15, h16, h17, h18, h19):
    f()
