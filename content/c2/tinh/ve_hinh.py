"""Vẽ các hình SVG của chương 2 vào ../hinh/ (chạy: python3 content/c2/tinh/ve_hinh.py).
Số trên hình lấy đúng từ ví dụ trong thẻ. Màu chỉ dùng currentColor và các màu trong BANG_TOI."""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'hinh'
INK, BLUE, YEL, XANH = 'currentColor', '#1d4ed8', '#fde68a', '#dbeafe'


def svg(h, body, name):
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 {h}" font-family="sans-serif" font-size="16">{"".join(body)}</svg>\n', encoding='utf-8')


def tx(x, y, s, a='middle', fill=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" fill="{fill}">{s}</text>'


def rc(x, y, w, h, fill='none', stroke=INK):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'


def ln(x1, y1, x2, y2, stroke=INK, w=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"{d}/>'


def dot(x, y, fill=INK, r=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>'


def da(pts, fill='none', stroke=INK, w=2):
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    tag = 'polygon' if fill != 'none' else 'polyline'
    return f'<{tag} points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'


def hai_loai():
    b = [tx(10, 22, 'Rời rạc: số lần sấp X', 'start'), ln(40, 55, 420, 55)]
    for i in range(4):
        b += [dot(80 + i * 100, 55, YEL, 7), tx(80 + i * 100, 80, str(i))]
    b += [tx(10, 115, 'Liên tục: thời gian chờ X (phút)', 'start'), ln(40, 145, 420, 145),
          rc(80, 138, 300, 14, XANH), tx(80, 172, '0'), tx(380, 172, '10')]
    svg(182, b, 'hai-loai.svg')


def bang():
    b = [ln(40, 190, 440, 190)]
    for i, (p, s) in enumerate([(7 / 24, '7/24'), (21 / 40, '21/40'), (7 / 40, '7/40'), (1 / 120, '1/120')]):
        x, h = 70 + i * 100, p * 300
        b += [rc(x, 190 - h, 50, h, YEL), tx(x + 25, 184 - h, s), tx(x + 25, 210, f'x = {i}')]
    svg(222, b, 'bang.svg')


def mat_do():
    X = lambda x: 60 + x * 90
    Y = lambda f: 180 - f * 300
    b = [da([(X(1), Y(0)), (X(1), Y(1 / 8)), (X(3), Y(3 / 8)), (X(3), Y(0))], YEL),
         ln(50, 180, 440, 180), ln(60, 185, 60, 15), da([(X(0), Y(0)), (X(4), Y(.5)), (X(4), Y(0))]),
         tx(X(2), Y(.08), '0.5'), tx(X(4) - 5, Y(.5) - 8, 'f(x) = x/8', 'end'), tx(52, Y(.5) + 5, '0.5', 'end'),
         ln(60, Y(.5), 68, Y(.5))]
    for i in (0, 1, 3, 4):
        b.append(tx(X(i), 200, str(i)))
    svg(212, b, 'mat-do.svg')


def phan_phoi():
    Y = lambda f: 170 - f * 130
    b = [ln(25, 170, 215, 170), ln(255, 170, 445, 170), ln(25, Y(1), 215, Y(1), INK, 1, '4 4'), ln(255, Y(1), 445, Y(1), INK, 1, '4 4')]
    X = lambda x: 55 + x * 42
    F = [7 / 24, 7 / 24 + 21 / 40, 119 / 120, 1]
    b.append(ln(25, Y(0), X(0), Y(0), BLUE, 3))
    for i, f in enumerate(F):
        b += [ln(X(i), Y(f), X(i + 1) if i < 3 else 215, Y(f), BLUE, 3), dot(X(i), Y(f), BLUE, 4), tx(X(i), 190, str(i))]
    U = lambda x: 265 + x * 40
    b.append(da([(255, Y(0))] + [(U(i / 10), Y((i / 10) ** 2 / 16)) for i in range(41)] + [(445, Y(1))], stroke=BLUE, w=3))
    b += [tx(U(0), 190, '0'), tx(U(4), 190, '4'), tx(120, 20, 'Rời rạc: bậc thang'), tx(350, 20, 'Liên tục: x²/16'), tx(230, Y(1) + 5, '1')]
    svg(202, b, 'phan-phoi.svg')


def ky_vong():
    X = lambda x: 70 + x * 110
    b = [ln(50, 150, 420, 150, INK, 4)]
    for i, (p, s) in enumerate([(7 / 24, '7/24'), (21 / 40, '21/40'), (7 / 40, '7/40'), (1 / 120, '1/120')]):
        h = p * 200
        b += [rc(X(i) - 18, 148 - h, 36, h, YEL), tx(X(i), 142 - h, s), tx(X(i), 198, str(i))]
    b += [da([(X(.9), 153), (X(.9) - 14, 180), (X(.9) + 14, 180)], BLUE, BLUE), tx(X(.9), 218, 'E(X) = 0.9', fill=BLUE)]
    svg(228, b, 'ky-vong.svg')


def phuong_sai():
    X = lambda x: 20 + x * 40
    b = [ln(30, 150, 450, 150)]
    for x1, p in zip([3, 4, 6, 7, 9, 10], [.1, .2, .3, .2, .1, .1]):
        b.append(rc(X(x1) - 16, 150 - p * 350, 15, p * 350, YEL))
    for x2, p in zip([2, 3, 5, 8, 9, 10], [.2, .2, .1, .1, .1, .3]):
        b.append(rc(X(x2), 150 - p * 350, 15, p * 350, XANH))
    for i in range(2, 11):
        b.append(tx(X(i), 170, str(i)))
    b += [ln(X(6.2), 20, X(6.2), 150, BLUE, 2, '6 4'), tx(X(6.2), 16, 'E = 6.2', fill=BLUE),
          rc(30, 185, 14, 14, YEL), tx(50, 197, 'X1: V = 4.36', 'start'), rc(220, 185, 14, 14, XANH), tx(240, 197, 'X2: V = 11.16', 'start')]
    svg(208, b, 'phuong-sai.svg')


def trung_vi():
    b = [ln(40, 170, 440, 170)]
    F = 0
    pts = []
    for i, p in enumerate([.1, .35, .15, .2, .2], 1):
        F += p
        x = 20 + i * 75
        b += [rc(x - 18, 170 - p * 140, 36, p * 140, YEL if i == 2 else 'none'), tx(x, 190, str(i))]
        pts.append((x, 170 - F * 140))
    b += [da(pts, stroke=BLUE)] + [dot(x, y, BLUE, 4) for x, y in pts]
    b += [ln(40, 100, 440, 100, INK, 1, '5 4'), tx(36, 105, '0.5', 'end'), tx(170, 212, 'mốt = 2'), tx(248, 212, 'trung vị = 3', 'start', BLUE), ln(245, 100, 245, 170, BLUE, 1.5, '4 3'),
          tx(395, 22, 'F', 'start', BLUE)]
    svg(222, b, 'trung-vi.svg')


def ham():
    b = [tx(100, 18, 'x (xác suất)'), tx(350, 18, 'y = x² (xác suất)')]
    ys = {-1: 45, 0: 85, 1: 125, 2: 165}
    dich = {0: 70, 1: 115, 4: 165}
    for x, p in zip([-1, 0, 1, 2], ['0.2', '0.3', '0.3', '0.2']):
        y = x * x
        b += [ln(150, ys[x] - 5, 300, dich[y] - 5, BLUE if y == 1 else INK, 2), tx(100, ys[x], f'{x}  ({p})')]
    for y, p in [(0, '0.3'), (1, '0.5'), (4, '0.2')]:
        b.append(tx(350, dich[y], f'{y}  ({p})'))
    svg(180, b, 'ham.svg')


def noi_phan():
    X = lambda x: 60 + (x - 2) * 95
    f = lambda x: 3 / x ** 4
    Y = lambda v: 170 - v * 750
    vung = lambda a, c, col: da([(X(a), 170)] + [(X(a + (c - a) * i / 30), Y(f(a + (c - a) * i / 30))) for i in range(31)] + [(X(c), 170)], col, INK, 1)
    b = [vung(2, 4, YEL), vung(4, 6, XANH), ln(50, 170, 450, 170), tx(X(2), 190, '2'), tx(X(4), 190, '4'), tx(X(6), 190, '6'),
         tx(X(2) + 90, 80, 'f(x) = 3/x⁴', 'start'), tx(X(4) + 60, 140, 'X &gt; 4: 1/64'), tx(X(2) + 90, 110, 'X &gt; 2: 1/8 (vàng và xanh)', 'start')]
    svg(200, b, 'noi-phan.svg')


def luoi(b, x0, y0, o_mau):
    V = [['0.1', '0.2', '0.1'], ['0.2', '0.3', '0.1']]
    for j in range(3):
        b.append(tx(x0 + j * 60 + 30, y0 - 8, f'Y = {j}'))
    for i in range(2):
        b.append(tx(x0 - 8, y0 + i * 36 + 23, f'X = {i}', 'end'))
        for j in range(3):
            b += [rc(x0 + j * 60, y0 + i * 36, 60, 36, o_mau(i, j)), tx(x0 + j * 60 + 30, y0 + i * 36 + 23, V[i][j])]


def dong_thoi():
    b = []
    luoi(b, 90, 30, lambda i, j: YEL if j == 1 else XANH if i == 0 else 'none')
    b += [tx(305, 53, '0.4', 'start', BLUE), tx(305, 89, '0.6', 'start', BLUE), tx(305, 22, 'P(X)', 'start', BLUE)]
    for j, s in enumerate(['0.3', '0.5', '0.2']):
        b.append(tx(120 + j * 60, 124, s, fill=BLUE))
    b.append(tx(82, 124, 'P(Y)', 'end', BLUE))
    svg(136, b, 'dong-thoi.svg')


def co_dieu_kien():
    b = [tx(80, 18, 'Cột Y = 1'), rc(50, 30, 60, 36, YEL), tx(80, 53, '0.2'), rc(50, 66, 60, 36, YEL), tx(80, 89, '0.3'), tx(80, 122, 'tổng 0.5'),
         ln(140, 66, 230, 66, BLUE, 3), da([(230, 58), (245, 66), (230, 74)], BLUE, BLUE), tx(188, 55, 'chia 0.5'),
         tx(340, 18, 'X khi biết Y = 1'), rc(270, 30, 140, 29, XANH), tx(340, 50, 'X = 0: 0.4'), rc(270, 59, 140, 43, YEL), tx(340, 86, 'X = 1: 0.6'),
         tx(340, 122, 'tổng 1')]
    svg(134, b, 'co-dieu-kien.svg')


def tuong_quan():
    b = []
    for k, (ten, pts) in enumerate([('R gần 1', [(10, 100), (30, 85), (45, 80), (60, 60), (80, 50), (100, 30), (115, 20)]),
                                    ('R gần −1', [(10, 20), (30, 35), (45, 40), (60, 62), (80, 70), (100, 90), (115, 100)]),
                                    ('R = 0 (hình U)', [(10, 20), (28, 65), (45, 92), (62, 102), (80, 92), (97, 65), (115, 20)])]):
        x0 = 15 + k * 150
        b += [rc(x0, 10, 130, 112)] + [dot(x0 + x, y + 8, YEL) for x, y in pts] + [tx(x0 + 65, 142, ten)]
    svg(152, b, 'tuong-quan.svg')


for ham_ve in [hai_loai, bang, mat_do, phan_phoi, ky_vong, phuong_sai, trung_vi, ham, noi_phan, dong_thoi, co_dieu_kien, tuong_quan]:
    ham_ve()
