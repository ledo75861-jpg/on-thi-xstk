"""Vẽ các hình SVG của chương 5 vào ../hinh/ (chạy: python3 content/c5/tinh/ve_hinh.py).
Số trên hình lấy đúng từ ví dụ trong thẻ (xem the.yaml). Màu chỉ dùng currentColor và các màu trong BANG_TOI."""
import math, random, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'tools' / 'tinh'))
from bang import z as zq, t as tq, phi

OUT = Path(__file__).resolve().parents[1] / 'hinh'
INK, BLUE, YEL, GREY = 'currentColor', '#1d4ed8', '#fde68a', '#e2e8f0'


def svg(w, h, body, name):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="sans-serif" font-size="18">'
         f'{body}</svg>\n')
    (OUT / name).write_text(s, encoding='utf-8')


def text(x, y, s, anchor='middle', fill=INK, size=None, weight=None):
    extra = (f' font-size="{size}"' if size else '') + (f' font-weight="{weight}"' if weight else '')
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}"{extra}>{s}</text>'


def line(x1, y1, x2, y2, stroke=INK, w=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"{d}/>'


def pdf(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


class Cong:
    """Đường chuẩn tắc trong khung (x0, y_day) rộng w, đỉnh cao h; trục z từ -3.4 đến 3.4."""
    def __init__(s, x0, y_day, w, h, lo=-3.4, hi=3.4):
        s.x0, s.y, s.w, s.h, s.lo, s.hi = x0, y_day, w, h, lo, hi

    def X(s, v):
        return s.x0 + (v - s.lo) / (s.hi - s.lo) * s.w

    def Y(s, v):
        return s.y - pdf(v) / pdf(0) * s.h

    def duong(s, a, b, n=60):
        return [(s.X(a + (b - a) * i / n), s.Y(a + (b - a) * i / n)) for i in range(n + 1)]

    def vung(s, a, b, fill=YEL):
        p = s.duong(a, b)
        d = f'M{s.X(a):.1f},{s.y:.1f} ' + ' '.join(f'L{x:.1f},{y:.1f}' for x, y in p) + f' L{s.X(b):.1f},{s.y:.1f} Z'
        return f'<path d="{d}" fill="{fill}" stroke="none"/>'

    def vien(s):
        p = s.duong(s.lo, s.hi, 120)
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in p)
        return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.8"/>' + line(s.x0, s.y, s.x0 + s.w, s.y)

    def moc(s, v, nhan, dash=None, stroke=INK, w=1.5, dy=18, cao=None, anchor='middle'):
        top = s.Y(v) if cao is None else s.y - cao
        return line(s.X(v), s.y, s.X(v), top, stroke, w, dash) + text(s.X(v), s.y + dy, nhan, anchor)


def h51():
    """Hình 5.1: ba cách đặt H1 quanh mu0 = 500."""
    b = []
    x0, x1 = 150, 430
    X = lambda v: x0 + (v - 485) / 30 * (x1 - x0)
    hang = [('H₁: μ ≠ 500', [(485, 500), (500, 515)], 'hai phía'), ('H₁: μ &gt; 500', [(500, 515)], 'phía phải'),
            ('H₁: μ &lt; 500', [(485, 500)], 'phía trái')]
    for i, (nhan, vung, ten) in enumerate(hang):
        y = 50 + i * 62
        b.append(text(8, y + 5, nhan, 'start'))
        b.append(f'<rect x="{x0}" y="{y - 10}" width="{x1 - x0}" height="20" fill="{GREY}"/>')
        for a, c in vung:
            b.append(f'<rect x="{X(a):.1f}" y="{y - 10}" width="{X(c) - X(a):.1f}" height="20" fill="{YEL}"/>')
        b.append(line(X(500), y - 16, X(500), y + 16, INK, 2))
        b.append(text(X(500), y + 34, 'μ₀ = 500') if i == 2 else '')
    b.append(text(8, 22, 'Vùng vàng: μ mà H₁ nghi ngờ', 'start', size=16))
    svg(440, 195, ''.join(b), 'gia-thuyet.svg')


def h52():
    """Hình 5.2: miền bác bỏ ở ba trường hợp, alpha = 0.05 (xếp dọc để chữ đủ lớn trên điện thoại)."""
    b = []
    z1, z2 = zq(0.05), zq(0.025)
    ds = [('H₁: μ &gt; μ₀', 'z &gt; 1.64', 'α = 0.05'), ('H₁: μ &lt; μ₀', 'z &lt; −1.64', 'α = 0.05'), ('H₁: μ ≠ μ₀', '|z| &gt; 1.96', 'mỗi đuôi 0.025')]
    for i, (h1, mien, a) in enumerate(ds):
        c = Cong(14, 82 + i * 118, 250, 56)
        if i == 0:
            b += [c.vung(z1, c.hi), c.vien(), c.moc(z1, f'{z1}', cao=30)]
        elif i == 1:
            b += [c.vung(c.lo, -z1), c.vien(), c.moc(-z1, f'−{z1}', cao=30)]
        else:
            b += [c.vung(c.lo, -z2), c.vung(z2, c.hi), c.vien(), c.moc(-z2, f'−{z2}', cao=30), c.moc(z2, f'{z2}', cao=30)]
        b += [text(290, 52 + i * 118, h1, 'start', weight='bold'), text(290, 76 + i * 118, mien, 'start'), text(290, 100 + i * 118, a, 'start')]
    svg(460, 365, ''.join(b), 'mien-bac-bo.svg')


def h53():
    """Hình 5.3: z = 1.80 nằm giữa z_0.05 = 1.64 và z_0.025 = 1.96."""
    c = Cong(30, 150, 420, 100)
    z1, z2, zt = zq(0.05), zq(0.025), 1.8
    b = [c.vung(z1, c.hi), c.vien(),
         line(c.X(z1), c.y, c.X(z1), 40, INK, 1.5, '5 4'), line(c.X(z2), c.y, c.X(z2), 40, INK, 1.5, '5 4'),
         line(c.X(zt), c.y, c.X(zt), 40, BLUE, 3),
         text(c.X(z1) - 6, 34, f'z₀.₀₅ = {z1}', 'end'), text(c.X(z2) + 6, 34, f'z₀.₀₂₅ = {z2}', 'start'),
         text(c.X(zt), 174, f'z = {zt:.2f}', fill=BLUE, weight='bold'),
         text(c.X(0), 120, 'chưa bác bỏ', size=16), text(c.X(2.9), 135, 'miền bác bỏ', size=16)]
    svg(480, 190, ''.join(b), 'bay-alpha.svg')


def h54():
    """Hình 5.4: x̄ = 52.4 lệch mu0 = 50 đúng 2 sai số chuẩn (s/√n = 1.2)."""
    x0, x1 = 40, 440
    X = lambda v: x0 + (v - 49) / 5 * (x1 - x0)
    b = [line(x0, 90, x1, 90)]
    for v in (50, 51.2, 52.4):
        b.append(line(X(v), 82, X(v), 98, INK, 2))
    b.append(text(X(50), 118, 'μ₀ = 50'))
    b.append(text(X(52.4), 118, 'x̄ = 52.4', fill=BLUE, weight='bold'))
    for a, c, nhan in ((50, 51.2, '1.2'), (51.2, 52.4, '1.2')):
        b.append(f'<rect x="{X(a):.1f}" y="62" width="{X(c) - X(a):.1f}" height="14" fill="{YEL}" stroke="{INK}" stroke-width="1"/>')
        b.append(text((X(a) + X(c)) / 2, 74, nhan, size=16))
    b.append(text((X(50) + X(52.4)) / 2, 40, '2.4 = 2 × 1.2  →  t = 2.0', fill=BLUE, weight='bold'))
    b.append(text(x0, 150, 'mỗi ô vàng: một sai số chuẩn s/√n = 4.8/4 = 1.2', 'start', size=16))
    svg(480, 165, ''.join(b), 'thong-ke-tb.svg')


def h55():
    """Hình 5.5: thống kê 1.70 nằm giữa z_0.05 = 1.64 và t_0.05(15) = 1.75."""
    x0, x1 = 20, 460
    X = lambda v: x0 + (v - 1.5) / 0.4 * (x1 - x0)
    zc, tc, st = zq(0.05), tq(0.05, 15), 1.70
    b = []
    for y, nhan, a in ((30, 'Dùng Z (sai): bác bỏ', zc), (90, 'Dùng T (đúng): chưa bác bỏ', tc)):
        b.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="22" fill="{GREY}"/>')
        b.append(f'<rect x="{X(a):.1f}" y="{y}" width="{x1 - X(a):.1f}" height="22" fill="{YEL}"/>')
        b.append(line(X(a), y - 4, X(a), y + 26, INK, 2))
        b.append(text(x0, y - 8, nhan, 'start', size=16))
    b.append(line(X(st), 24, X(st), 118, BLUE, 3))
    b.append(text(X(zc) - 4, 140, f'{zc}', 'end'))
    b.append(text(X(tc) + 4, 140, f'{tc}', 'start'))
    b.append(text(X(st), 160, f'thống kê = {st:.2f}', fill=BLUE, weight='bold'))
    svg(480, 175, ''.join(b), 'bay-z-n-nho.svg')


def h56():
    """Hình 5.6: p-value của z = 2.00 (phía phải) là 0.0228."""
    c = Cong(30, 150, 420, 100)
    zt = 2.0
    p = round(1 - phi(zt), 4)
    b = [c.vung(zt, c.hi), c.vien(), line(c.X(zq(0.05)), c.y, c.X(zq(0.05)), 70, INK, 1.5, '5 4'),
         line(c.X(zt), c.y, c.X(zt), 40, BLUE, 3),
         text(c.X(zq(0.05)) - 4, 198, f'{zq(0.05)} (α = 0.05)', 'end', size=16),
         text(c.X(zt), 174, f'z = {zt:.2f}', fill=BLUE, weight='bold'),
         text(c.X(2.9), 115, f'p = {p}', size=16, weight='bold'), text(c.X(0), 120, 'Φ(2.00) = 0.9772', size=16)]
    svg(480, 208, ''.join(b), 'p-value.svg')


def h57():
    """Hình 5.7: f = 0.088 cách p0 = 0.06 gần 1.86 sai số chuẩn (n = 250)."""
    n, x, p0 = 250, 22, 0.06
    f = x / n
    se = math.sqrt(p0 * (1 - p0) / n)
    x0, x1 = 30, 450
    X = lambda v: x0 + (v - 0.04) / 0.06 * (x1 - x0)
    b = [line(x0, 100, x1, 100), line(X(p0), 90, X(p0), 110, INK, 2), line(X(f), 90, X(f), 110, BLUE, 3),
         text(X(p0), 132, 'p₀ = 0.06'), text(X(f), 132, 'f = 0.088', fill=BLUE, weight='bold')]
    for k in (1, 2):
        a, c = p0 + (k - 1) * se, p0 + k * se
        if k == 2:
            c = f
        b.append(f'<rect x="{X(a):.1f}" y="66" width="{X(c) - X(a):.1f}" height="16" fill="{YEL}" stroke="{INK}" stroke-width="1"/>')
    b.append(text((X(p0) + X(f)) / 2, 44, f'z = (0.088 − 0.06)/{se:.4f} = {(f - p0) / se:.2f}', fill=BLUE, weight='bold', size=16))
    b.append(text(x0, 168, f'ô vàng: sai số chuẩn dưới H₀ = √(p₀(1−p₀)/n) = {se:.4f}', 'start', size=16))
    svg(480, 182, ''.join(b), 'ty-le-mau.svg')


def mo_phong(seed, mu=50.0, sigma=4.8, n=16, lan=50):
    rnd = random.Random(seed)
    e = zq(0.025) * sigma / math.sqrt(n)
    ds = []
    for _ in range(lan):
        xb = sum(rnd.gauss(mu, sigma) for _ in range(n)) / n
        ds.append((xb - e, xb + e))
    return ds, e


def tim_seed():
    for seed in range(1, 500):
        ds, _ = mo_phong(seed)
        if sum(a <= 50 <= b for a, b in ds) == 47:
            return seed
    raise SystemExit('không tìm được seed')


def h58():
    """Hình 5.8: 50 khoảng tin cậy 95% (mu = 50, sigma = 4.8, n = 16), mỗi khoảng từ một mẫu mới."""
    seed = tim_seed()
    ds, e = mo_phong(seed)
    x0, x1 = 20, 460
    lo, hi = 42, 58
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    b = [line(X(50), 24, X(50), 322, INK, 1.5, '6 4'), text(X(50), 16, 'μ = 50 (giá trị thật)')]
    trung = 0
    for i, (a, c) in enumerate(ds):
        y = 32 + i * 5.8
        ok = a <= 50 <= c
        trung += ok
        mau, w = (BLUE, 2) if ok else ('#1e293b', 3.2)
        b.append(line(X(a), y, X(c), y, mau, w))
        if not ok:
            b.append(f'<circle cx="{X(c) + 7 if a > 50 else X(a) - 7:.1f}" cy="{y:.1f}" r="3.2" fill="#1e293b"/>')
    b.append(text(x0, 350, f'xanh: khoảng chứa μ ({trung}/50)   đen có chấm: khoảng trật ({50 - trung}/50)', 'start', size=16))
    svg(480, 362, ''.join(b), 'ktc-50-lan.svg')
    return seed, trung, e


def h59():
    """Hình 5.9: hai phía và một phía cho mu từ x̄ = 52.4, sigma = 4.8, n = 16, độ tin cậy 95%."""
    xb, se = 52.4, 4.8 / 4
    e2, e1 = zq(0.025) * se, zq(0.05) * se
    x0, x1 = 20, 460
    lo, hi = 46, 58
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    b = [line(X(xb), 24, X(xb), 150, INK, 1, '3 4'), text(X(xb), 16, 'x̄ = 52.4')]
    hang = [(50, 'hai phía', xb - e2, xb + e2), (95, 'cận trên', None, xb + e1), (140, 'cận dưới', xb - e1, None)]
    for y, nhan, a, c in hang:
        aa, cc = (X(a) if a is not None else x0), (X(c) if c is not None else x1)
        b.append(line(aa, y, cc, y, BLUE, 4))
        if a is not None:
            b.append(line(aa, y - 7, aa, y + 7, BLUE, 3)); b.append(text(aa, y + 24, f'{a:.3f}', size=16))
        else:
            b.append(f'<path d="M{x0 + 10},{y - 6} L{x0},{y} L{x0 + 10},{y + 6}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
        if c is not None:
            b.append(line(cc, y - 7, cc, y + 7, BLUE, 3)); b.append(text(cc, y + 24, f'{c:.3f}', size=16))
        else:
            b.append(f'<path d="M{x1 - 10},{y - 6} L{x1},{y} L{x1 - 10},{y + 6}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
        b.append(text(x0 + 2, y - 12, nhan, 'start', size=16))
    svg(480, 190, ''.join(b), 'ktc-mot-hai-phia.svg')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    h51(); h52(); h53(); h54(); h55(); h56(); h57()
    print('h58 seed, trung, eps =', h58())
    h59()
