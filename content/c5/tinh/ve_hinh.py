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


def h52():
    """Miền bác bỏ ở ba trường hợp (để dành cho thẻ "Một phía và hai phía"), alpha = 0.05 (xếp dọc để chữ đủ lớn trên điện thoại)."""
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
    """Hình 5.4: z = 1.80 nằm giữa z_0.05 = 1.64 và z_0.025 = 1.96."""
    c = Cong(30, 150, 420, 100)
    z1, z2, zt = zq(0.05), zq(0.025), 1.8
    b = [c.vung(z1, c.hi), c.vien(),
         line(c.X(z1), c.y, c.X(z1), 40, INK, 1.5, '5 4'), line(c.X(z2), c.y, c.X(z2), 40, INK, 1.5, '5 4'),
         line(c.X(zt), c.y, c.X(zt), 40, BLUE, 3),
         text(c.X(z1) - 6, 34, f'z₀.₀₅ = {z1}', 'end'), text(c.X(z2) + 6, 34, f'z₀.₀₂₅ = {z2}', 'start'),
         text(c.X(zt), 174, f'z = {zt:.2f}', fill=BLUE, weight='bold'),
         text(c.X(0), 120, 'chưa bác bỏ', size=16), text(c.X(2.9), 135, 'miền bác bỏ', size=16)]
    svg(480, 190, ''.join(b), 'bay-alpha.svg')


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


def h57():
    """Hình 5.6: f = 0.088 cách p0 = 0.06 gần 1.86 sai số chuẩn (n = 250)."""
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
    b.append(text((X(p0) + X(f)) / 2, 44, f'z = (0.088 − 0.06)/√(0.06·0.94/250) ≈ {(f - p0) / se:.2f}', fill=BLUE, weight='bold', size=16))
    b.append(text(x0, 168, f'ô vàng: sai số chuẩn dưới H₀ = √(p₀(1−p₀)/n) ≈ {se:.4f}', 'start', size=16))
    svg(480, 182, ''.join(b), 'ty-le-mau.svg')


# Ví dụ xuyên suốt của chương (góp ý duyệt 22/12): máy đóng gói 500 g, n = 16, x̄ = 497, s = 6, α = 0.05.
MU0, N, XB, S, ALPHA = 500, 16, 497, 6, 0.05
SE = S / math.sqrt(N)
T_QS = (XB - MU0) / SE
T_TH = tq(ALPHA, N - 1)
assert (SE, T_QS, T_TH) == (1.5, -2.0, 1.75) and T_QS < -T_TH  # số viết trong ba thẻ đầu


def the1():
    """Hình 5.1: trung bình 16 gói (497 g) nằm dưới mức ghi trên bao bì (500 g)."""
    x0, x1 = 20, 460
    X = lambda v: x0 + (v - 493) / 10 * (x1 - x0)
    b = [f'<rect x="{X(493):.1f}" y="52" width="{X(MU0) - X(493):.1f}" height="26" fill="{YEL}"/>',
         line(x0, 65, x1, 65), line(X(MU0), 42, X(MU0), 88, INK, 2.5),
         text((X(493) + X(MU0)) / 2, 34, 'vùng "máy đóng thiếu"'), text(X(MU0) + 8, 34, 'đóng đúng: 500 g', 'start'),
         f'<circle cx="{X(XB):.1f}" cy="65" r="7" fill="{BLUE}"/>',
         text(X(XB), 108, '16 gói đã cân: 497 g', fill=BLUE, weight='bold')]
    svg(480, 120, ''.join(b), 'gia-thuyet-may.svg')


def the2():
    """Hình 5.2: 500 - 497 = hai lần sai số chuẩn 1.5 g."""
    x0, x1 = 30, 450
    X = lambda v: x0 + (v - 495.5) / 6 * (x1 - x0)
    b = []
    for k in (1, 2):
        a = MU0 - k * SE
        b.append(f'<rect x="{X(a):.1f}" y="38" width="{X(a + SE) - X(a):.1f}" height="28" fill="{YEL}" stroke="{INK}" stroke-width="1.2"/>')
        b.append(text(X(a + SE / 2), 58, f'{SE} g'))
    b += [line(x0, 84, x1, 84), line(X(MU0), 30, X(MU0), 92, INK, 2), line(X(XB), 30, X(XB), 92, BLUE, 3),
          text(X(MU0), 114, '500 g'), text(X(XB), 114, '497 g', fill=BLUE, weight='bold'),
          text((X(XB) + X(MU0)) / 2, 22, 'thiếu 3 g = 2 lần sai số chuẩn', weight='bold')]
    svg(480, 124, ''.join(b), 'lech-sai-so.svg')


def the3():
    """Hình 5.3: kiểm định phía trái, ngưỡng -1.75, thống kê -2."""
    c = Cong(20, 140, 440, 100)
    b = [c.vung(c.lo, -T_TH), c.vien(),
         line(c.X(-T_TH), c.y, c.X(-T_TH), 48, INK, 1.5, '5 4'), line(c.X(T_QS), c.y, c.X(T_QS), 48, BLUE, 3),
         text(c.X(T_QS) - 6, 62, 't = −2', 'end', BLUE, weight='bold'),
         text(c.X(-T_TH) + 2, 162, f'−{T_TH}', 'start'), text(c.X(-2.7), 162, 'bác bỏ'),
         text(c.X(0.3), 120, 'chưa bác bỏ')]
    svg(480, 170, ''.join(b), 'nguong-mot-phia.svg')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    the1(); the2(); the3(); h52(); h53(); h55(); h57()
