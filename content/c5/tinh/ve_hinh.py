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
    """Hình 5.3: cùng thống kê -2, một phía (ngưỡng -1.75) và hai phía (ngưỡng ±2.13)."""
    t1, t2 = tq(0.05, 15), tq(0.025, 15)
    assert (t1, t2) == (1.75, 2.13) and T_QS < -t1 and T_QS > -t2
    b = []
    for x0, h1, ketqua, hai in ((10, 'H₁: μ &lt; 500', 'bác bỏ', False), (250, 'H₁: μ ≠ 500', 'chưa bác bỏ', True)):
        c = Cong(x0, 100, 220, 66)
        ng = t2 if hai else t1
        b.append(c.vung(c.lo, -ng))
        if hai:
            b.append(c.vung(ng, c.hi))
        b += [c.vien(), line(c.X(-ng), c.y, c.X(-ng), 54, INK, 1.5, '5 4')]
        if hai:
            b += [line(c.X(ng), c.y, c.X(ng), 54, INK, 1.5, '5 4'), text(c.X(ng), 122, f'{ng}')]
        m = c.X(T_QS)
        b.append(f'<circle cx="{m:.1f}" cy="{c.y:.1f}" r="6" fill="{BLUE}"/>')
        if hai:
            b += [text(m + 5, 122, '−2', 'start', BLUE), text(c.X(-ng) - 2, 122, f'−{ng}', 'end')]
        else:
            b += [text(m, 122, '−2', 'end', BLUE), text(c.X(-ng) + 2, 122, f'−{ng}', 'start')]
        b += [text(x0 + 110, 20, h1, weight='bold'), text(x0 + 110, 148, ketqua, weight='bold')]
    svg(480, 156, ''.join(b), 'mien-bac-bo.svg')


def h53():
    """Hình 5.4: z = 1.80 nằm giữa z_0.05 = 1.64 và z_0.025 = 1.96."""
    c = Cong(30, 120, 420, 74)
    z1, z2, zt = zq(0.05), zq(0.025), 1.8
    b = [c.vung(z1, c.hi), c.vien(),
         line(c.X(z1), c.y, c.X(z1), 34, INK, 1.5, '5 4'), line(c.X(z2), c.y, c.X(z2), 34, INK, 1.5, '5 4'),
         line(c.X(zt), c.y, c.X(zt), 34, BLUE, 3),
         text(c.X(z1) - 6, 26, f'z₀.₀₅ = {z1}', 'end'), text(c.X(z2) + 6, 26, f'z₀.₀₂₅ = {z2}', 'start'),
         text(c.X(zt), 142, f'z = {zt:.2f}', fill=BLUE, weight='bold'),
         text(c.X(0), 96, 'chưa bác bỏ', size=16), text(c.X(2.9), 108, 'miền bác bỏ', size=16)]
    svg(480, 150, ''.join(b), 'bay-alpha.svg')


def h55():
    """Hình 5.5: thống kê -1.70 nằm giữa -t_0.05(15) = -1.75 và -z_0.05 = -1.64 (miền bác bỏ bên trái)."""
    x0, x1 = 20, 460
    X = lambda v: x0 + (v + 1.9) / 0.4 * (x1 - x0)
    zc, tc, st = zq(0.05), tq(0.05, 15), (497.45 - MU0) / SE
    assert round(st, 4) == -1.7 and -tc < st < -zc
    b = []
    for y, nhan, a in ((22, 'Dùng Z (sai): bác bỏ', zc), (66, 'Dùng T (đúng): chưa bác bỏ', tc)):
        b.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="22" fill="{GREY}"/>')
        b.append(f'<rect x="{x0}" y="{y}" width="{X(-a) - x0:.1f}" height="22" fill="{YEL}"/>')
        b.append(line(X(-a), y - 4, X(-a), y + 26, INK, 2))
        b.append(text(x1, y - 8, nhan, 'end', size=16))
    b.append(line(X(st), 16, X(st), 90, BLUE, 3))
    b.append(text(X(-tc) - 4, 106, f'−{tc}', 'end'))
    b.append(text(X(-zc) + 4, 106, f'−{zc}', 'start'))
    b.append(text(X(st), 124, f'thống kê = −{-st:.2f}', fill=BLUE, weight='bold'))
    svg(480, 130, ''.join(b), 'bay-z-n-nho.svg')


def h57():
    """Hình 5.6: f = 0.088 cách p0 = 0.06 gần hai lần sai số chuẩn (n = 250)."""
    n, x, p0 = 250, 22, 0.06
    f = x / n
    se = math.sqrt(p0 * (1 - p0) / n)
    x0, x1 = 30, 450
    X = lambda v: x0 + (v - 0.05) / 0.048 * (x1 - x0)
    b = []
    for a, c, nhan in ((p0, p0 + se, f'{se:.4f}'), (p0 + se, f, '')):
        b.append(f'<rect x="{X(a):.1f}" y="18" width="{X(c) - X(a):.1f}" height="28" fill="{YEL}" stroke="{INK}" stroke-width="1.2"/>')
        if nhan:
            b.append(text((X(a) + X(c)) / 2, 38, nhan))
    b += [line(x0, 64, x1, 64), line(X(p0), 10, X(p0), 72, INK, 2), line(X(f), 10, X(f), 72, BLUE, 3),
          text(X(p0), 94, '0.06'), text(X(f), 94, '0.088', fill=BLUE, weight='bold')]
    svg(480, 104, ''.join(b), 'ty-le-mau.svg')


# Ví dụ xuyên suốt của chương (góp ý duyệt 22/12): máy đóng gói 500 g, n = 16, x̄ = 497, s = 6, α = 0.05.
MU0, N, XB, S, ALPHA = 500, 16, 497, 6, 0.05
SE = S / math.sqrt(N)
T_QS = (XB - MU0) / SE
T_TH = tq(ALPHA, N - 1)
assert (SE, T_QS, T_TH) == (1.5, -2.0, 1.75) and T_QS < -T_TH  # số viết trong ba thẻ đầu
# Thẻ bẫy đề cho độ lệch chuẩn chưa hiệu chỉnh 6.75 g: đổi sang s thì chưa bác bỏ, không đổi thì bác bỏ.
S_HC = 6.75 * math.sqrt(N / (N - 1))
T_HC, T_SAI = (XB - MU0) / (S_HC / math.sqrt(N)), (XB - MU0) / (6.75 / math.sqrt(N))
assert (round(S_HC, 4), round(T_HC, 4), round(T_SAI, 4)) == (6.9714, -1.7213, -1.7778) and T_SAI < -T_TH < T_HC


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
          text(X(MU0), 114, '500 g'), text(X(XB), 114, '497 g', fill=BLUE, weight='bold')]
    svg(480, 124, ''.join(b), 'lech-sai-so.svg')


def the3():
    """Hình 5.2: kiểm định phía trái, vùng 5% bên trái -1.75, mẫu của ta ở -2."""
    c = Cong(20, 140, 440, 110)
    nguong, mau = c.X(-T_TH), c.X(T_QS)
    b = [c.vung(c.lo, -T_TH), c.vien(),
         line(nguong, c.y, nguong, 52, INK, 1.5, '5 4'),
         f'<circle cx="{mau:.1f}" cy="{c.y:.1f}" r="7" fill="{BLUE}"/>',
         line(mau, c.y - 8, mau, 70, BLUE, 1.5),
         text(mau + 8, 62, 'mẫu của ta', 'end', BLUE, weight='bold'),
         text(c.X(-2.75), 122, '5%'),
         text(mau, 162, '−2', 'end', BLUE), text(nguong + 2, 162, f'−{T_TH}', 'start')]
    svg(480, 170, ''.join(b), 'nguong-mot-phia.svg')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    the2(); the3(); h52(); h53(); h55(); h57()
