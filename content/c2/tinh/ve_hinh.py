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


def hop_bi():
    b = [rc(20, 10, 250, 90)]
    for i in range(10):
        b.append(dot(50 + (i % 5) * 47, 35 + (i // 5) * 40, BLUE if i in (1, 5, 8) else 'none', 15))
    b += [ln(285, 55, 325, 55, BLUE, 3), da([(325, 48), (337, 55), (325, 62)], BLUE, BLUE), tx(395, 42, 'lấy 3 bi'), tx(395, 70, 'X = 0, 1, 2, 3')]
    svg(110, b, 'hop-bi.svg')


def hai_loai():
    b = [tx(10, 18, 'Rời rạc: số bi xanh', 'start'), ln(40, 40, 420, 40)]
    for i in range(4):
        b += [dot(80 + i * 100, 40, YEL, 7), tx(80 + i * 100, 64, str(i))]
    b += [tx(10, 90, 'Liên tục: thời gian chờ (phút)', 'start'), ln(40, 112, 420, 112), rc(80, 105, 300, 14, XANH), tx(80, 138, '0'), tx(380, 138, '4')]
    svg(146, b, 'hai-loai.svg')


XS = [(7 / 24, '7/24'), (21 / 40, '21/40'), (7 / 40, '7/40'), (1 / 120, '1/120')]


def bang():
    b = [ln(40, 120, 440, 120)]
    for i, (p, s) in enumerate(XS):
        x, h = 70 + i * 100, p * 180
        b += [rc(x, 120 - h, 50, h, YEL), tx(x + 25, 114 - h, s), tx(x + 25, 140, f'x = {i}')]
    svg(148, b, 'bang.svg')


def mat_do():
    X = lambda x: 60 + x * 90
    Y = lambda f: 125 - f * 200
    b = [da([(X(1), Y(0)), (X(1), Y(1 / 8)), (X(3), Y(3 / 8)), (X(3), Y(0))], YEL),
         ln(50, 125, 440, 125), ln(60, 130, 60, 10), da([(X(0), Y(0)), (X(4), Y(.5)), (X(4), Y(0))]),
         tx(X(2), Y(.08), '0.5'), tx(X(4) - 30, Y(.5) + 2, 'f(x) = x/8', 'end'), tx(52, Y(.5) + 5, '0.5', 'end'), ln(60, Y(.5), 68, Y(.5))]
    for i in (0, 1, 3, 4):
        b.append(tx(X(i), 145, str(i)))
    svg(152, b, 'mat-do.svg')


def bay_mat_do():
    X = lambda x: 80 + x * 600
    b = [rc(X(.1), 30, 60, 90, YEL, 'none'), ln(60, 120, 420, 120), ln(X(0), 125, X(0), 10), da([(X(0), 30), (X(.5), 30), (X(.5), 120)]),
         tx(X(.15), 80, '0.2'), tx(70, 35, '2', 'end'), tx(X(.3), 22, 'f(x) = 2')]
    for x in (0, .1, .2, .5):
        b.append(tx(X(x), 140, str(x)))
    svg(148, b, 'bay-mat-do.svg')


def bac_thang():
    X = lambda x: 90 + x * 90
    Y = lambda f: 115 - f * 95
    F = [7 / 24, 7 / 24 + 21 / 40, 119 / 120, 1]
    b = [ln(40, 115, 440, 115), ln(40, Y(1), 440, Y(1), INK, 1, '4 4'), tx(34, Y(1) + 5, '1', 'end'), ln(40, Y(0), X(0), Y(0), BLUE, 3)]
    for i, f in enumerate(F):
        b += [ln(X(i), Y(f), X(i + 1) if i < 3 else 440, Y(f), BLUE, 3), dot(X(i), Y(f), BLUE, 4), tx(X(i), 135, str(i))]
    b.append(tx(X(1) + 45, Y(F[1]) + 20, '49/60', fill=BLUE))
    svg(142, b, 'bac-thang.svg')


def ham_pp_lien_tuc():
    X = lambda x: 90 + x * 70
    Y = lambda f: 115 - f * 95
    b = [ln(40, 115, 440, 115), ln(40, Y(1), 440, Y(1), INK, 1, '4 4'), tx(34, Y(1) + 5, '1', 'end'),
         da([(40, Y(0))] + [(X(i / 10), Y((i / 10) ** 2 / 16)) for i in range(41)] + [(440, Y(1))], stroke=BLUE, w=3),
         ln(X(3), Y(9 / 16), X(3), 115, INK, 1, '4 4'), dot(X(3), Y(9 / 16), BLUE), tx(X(3) - 12, Y(9 / 16) - 6, '9/16', 'end', BLUE),
         tx(X(0), 135, '0'), tx(X(3), 135, '3'), tx(X(4), 135, '4')]
    svg(142, b, 'ham-pp-lien-tuc.svg')


def ky_vong():
    X = lambda x: 70 + x * 110
    b = [ln(50, 100, 420, 100, INK, 4)]
    for i, (p, s) in enumerate(XS):
        h = p * 130
        b += [rc(X(i) - 18, 98 - h, 36, h, YEL), tx(X(i), 92 - h, s), tx(X(i), 128, str(i))]
    b += [da([(X(.9), 103), (X(.9) - 9, 112), (X(.9) + 9, 112)], BLUE, BLUE), tx(X(.9), 144, 'E(X) = 0.9', fill=BLUE)]
    svg(150, b, 'ky-vong.svg')


def phuong_sai():
    X = lambda x: 20 + x * 40
    b = [ln(30, 105, 450, 105)]
    for x1, p in zip([3, 4, 6, 7, 9, 10], [.1, .2, .3, .2, .1, .1]):
        b.append(rc(X(x1) - 16, 105 - p * 260, 15, p * 260, YEL))
    for x2, p in zip([2, 3, 5, 8, 9, 10], [.2, .2, .1, .1, .1, .3]):
        b.append(rc(X(x2), 105 - p * 260, 15, p * 260, XANH))
    for i in range(2, 11):
        b.append(tx(X(i), 123, str(i)))
    b += [ln(X(6.2), 20, X(6.2), 105, BLUE, 2, '6 4'), tx(X(6.2), 14, 'E = 6.2', fill=BLUE),
          rc(30, 132, 14, 14, YEL), tx(50, 144, 'X1: V = 4.36', 'start'), rc(220, 132, 14, 14, XANH), tx(240, 144, 'X2: V = 11.16', 'start')]
    svg(152, b, 'phuong-sai.svg')


P5 = [.1, .35, .15, .2, .2]


def mot():
    b = [ln(40, 100, 440, 100)]
    for i, p in enumerate(P5, 1):
        x = 20 + i * 75
        b += [rc(x - 18, 100 - p * 200, 36, p * 200, YEL if i == 2 else 'none'), tx(x, 120, str(i)), tx(x, 94 - p * 200, f'{p:g}')]
    svg(128, b, 'mot.svg')


def trung_vi():
    F, pts = 0, []
    Y = lambda f: 115 - f * 90
    b = [ln(40, 115, 440, 115), ln(40, Y(.5), 440, Y(.5), INK, 1, '5 4'), tx(36, Y(.5) + 5, '0.5', 'end')]
    for i, p in enumerate(P5, 1):
        F += p
        x = 20 + i * 75
        pts.append((x, Y(F)))
        b += [tx(x, 135, str(i)), tx(x + 8, Y(F) + 18, f'{F:g}', 'start') if i == 2 else tx(x - 8, Y(F) - 8, f'{F:g}', 'end')]
    b += [da(pts, stroke=BLUE)] + [dot(x, y, YEL if i == 2 else BLUE, 5) for i, (x, y) in enumerate(pts)]
    b.append(ln(245, Y(.5), 245, 115, BLUE, 1.5, '4 3'))
    svg(142, b, 'trung-vi.svg')


def ham():
    b = [tx(100, 16, 'x (xác suất)'), tx(350, 16, 'y = x² (xác suất)')]
    ys = {-1: 40, 0: 68, 1: 96, 2: 124}
    dich = {0: 54, 1: 88, 4: 124}
    for x, p in zip([-1, 0, 1, 2], ['0.2', '0.3', '0.3', '0.2']):
        y = x * x
        b += [ln(150, ys[x] - 5, 300, dich[y] - 5, BLUE if y == 1 else INK, 2), tx(100, ys[x], f'{x}  ({p})')]
    for y, p in [(0, '0.3'), (1, '0.5'), (4, '0.2')]:
        b.append(tx(350, dich[y], f'{y}  ({p})'))
    svg(134, b, 'ham.svg')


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


def chu_u():
    b = [ln(90, 100, 390, 100)]
    for x, y, s in [(130, 30, '(−1; 1)'), (240, 100, '(0; 0)'), (350, 30, '(1; 1)')]:
        b += [dot(x, y, YEL, 8), tx(x, y - 14, s)]
    b.append(da([(130, 30), (240, 100), (350, 30)], stroke=BLUE))
    b += [dot(x, y, YEL, 8) for x, y in [(130, 30), (240, 100), (350, 30)]]
    svg(112, b, 'chu-u.svg')


for ham_ve in [hop_bi, hai_loai, bang, mat_do, bay_mat_do, bac_thang, ham_pp_lien_tuc, ky_vong, phuong_sai, mot, trung_vi, ham, dong_thoi, co_dieu_kien, tuong_quan, chu_u]:
    ham_ve()
