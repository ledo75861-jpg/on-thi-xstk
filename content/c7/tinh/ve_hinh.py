"""Vẽ các hình SVG của chương 7 vào ../hinh/ (chạy: python3 content/c7/tinh/ve_hinh.py).
Số trên hình và số viết trong thẻ lấy từ cùng một ví dụ, được kiểm lại bằng assert bên dưới.
Màu chỉ dùng currentColor và các màu trong BANG_TOI (tools/lib/hinh.mjs)."""
import math
import sys
from pathlib import Path

GOC = Path(__file__).resolve()
sys.path.insert(0, str(GOC.parents[3] / 'tools' / 'tinh'))
sys.path.insert(0, str(GOC.parent))
from anova import Anova, F, lam_tron, t  # noqa: E402

OUT = GOC.parents[1] / 'hinh'
INK, BLUE, YEL, GREY = 'currentColor', '#1d4ed8', '#fde68a', '#e2e8f0'

# Ví dụ xuyên suốt của chương: ba cách ôn thi, điểm thang 10.
NHOM = [[3, 6, 6], [6, 8, 8, 10], [4, 4, 5, 6, 6]]
A = Anova({'d': ['; '.join(map(str, g)) for g in NHOM]})
assert A.n == [3, 4, 5] and A.xb == [5, 8, 5] and A.tb == 6
assert (A.ssb, A.ssw, A.sst, A.msb, A.msw, A.f) == (24, 18, 42, 12, 2, 6)
assert A.ssj == [6, 8, 4] and F(0.05, 2, 9) == 4.26 and t(0.025, 9) == 2.26
LSD12, LSD13, LSD23 = (lam_tron(2.26 * A.se_hieu(*c)) for c in ((0, 1), (0, 2), (1, 2)))
assert (LSD12, LSD13, LSD23) == (2.4411, 2.3341, 2.144)
assert lam_tron(A.ssb / A.sst) == 0.5714
# Bẫy gộp hai nhóm: chỉ lấy nhóm 1 và 2.
SP2 = (A.ssj[0] + A.ssj[1]) / 5
assert SP2 == 2.8 and t(0.025, 5) == 2.57 and lam_tron(2.57 * math.sqrt(2.8 * (1 / 3 + 1 / 4))) == 3.2845


def svg(h, body, name):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 {h}" font-family="sans-serif" font-size="18">'
         f'{body}</svg>\n')
    (OUT / name).write_text(s, encoding='utf-8')


def text(x, y, s, anchor='middle', fill=INK, weight=None, size=None):
    extra = (f' font-weight="{weight}"' if weight else '') + (f' font-size="{size}"' if size else '')
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}"{extra}>{s}</text>'


def line(x1, y1, x2, y2, stroke=INK, w=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"{d}/>'


def cham(x, y, r=6, fill=INK):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"/>'


def hang_cham(X, y, ds, tb):
    """Một hàng chấm (điểm trùng nhau xếp chồng) và vạch trung bình nhóm."""
    b, dem = [], {}
    for v in ds:
        k = dem.get(v, 0)
        dem[v] = k + 1
        b.append(cham(X(v), y - 11 * k))
    b.append(line(X(tb), y - 20, X(tb), y + 9, BLUE, 4))
    return b


def ba_nhom():
    X = lambda v: 110 + (v - 2) / 9 * 350
    b = [line(X(6), 12, X(6), 140, INK, 1.5, '5 4')]
    for i, (g, tb) in enumerate(zip(NHOM, A.xb)):
        y = 40 + 40 * i
        b.append(text(12, y + 5, f'Cách {i + 1}', 'start'))
        b += hang_cham(X, y, g, tb)
    b += [line(X(2), 140, X(11), 140)]
    b += [text(X(v), 162, f'{v}') for v in (3, 4, 5, 6, 8, 10)]
    svg(170, ''.join(b), 'ba-nhom.svg')


def hai_canh():
    """Cùng ba trung bình 5, 8, 5; bên trái điểm sát trung bình, bên phải điểm tản rộng."""
    b = []
    for x0, nhan, rong in ((8, 'dao động ít', 0.35), (248, 'dao động nhiều', 2.6)):
        X = lambda v, x0=x0: x0 + 12 + (v - 2) / 9 * 200
        b.append(text(x0 + 112, 20, nhan, weight='bold'))
        for i, tb in enumerate((5, 8, 5)):
            y = 52 + 30 * i
            b += [cham(X(tb + d * rong), y, 5) for d in (-1, 0, 1)]
            b.append(line(X(tb), y - 11, X(tb), y + 11, BLUE, 3))
        b.append(line(X(2), 132, X(11), 132))
        b += [text(X(v), 152, f'{v}') for v in (5, 8)]
    b.append(line(240, 8, 240, 150, INK, 1, '3 4'))
    svg(160, ''.join(b), 'hai-canh.svg')


def chia_tong():
    X = lambda v: 20 + v / A.sst * 440
    b = [text(240, 20, 'SST = 42')]
    for a, c, mau, nhan in ((0, 24, YEL, 'SSB = 24'), (24, 42, GREY, 'SSW = 18')):
        b.append(f'<rect x="{X(a):.1f}" y="32" width="{X(c) - X(a):.1f}" height="36" fill="{mau}" stroke="{INK}" stroke-width="1.2"/>')
        b.append(text((X(a) + X(c)) / 2, 56, nhan))
    b += [text((X(0) + X(24)) / 2, 90, 'giữa các nhóm'), text((X(24) + X(42)) / 2, 90, 'trong nhóm')]
    svg(98, ''.join(b), 'chia-tong.svg')


def mien_f():
    """Đường Fisher với bậc tự do 2 và 9, vùng bác bỏ bên phải 4.26, mẫu của ta ở 6."""
    d1, d2 = 2, 9

    def pdf(x):
        c = math.gamma((d1 + d2) / 2) / (math.gamma(d1 / 2) * math.gamma(d2 / 2))
        return c * (d1 / d2) ** (d1 / 2) * x ** (d1 / 2 - 1) * (1 + d1 / d2 * x) ** (-(d1 + d2) / 2)

    X = lambda v: 30 + v / 8 * 420
    Y = lambda v: 120 - pdf(v) / 1.0 * 100

    def diem(a, b, n=80):
        return [(X(a + (b - a) * i / n), Y(a + (b - a) * i / n)) for i in range(n + 1)]

    vung = f'M{X(4.26):.1f},120 ' + ' '.join(f'L{x:.1f},{y:.1f}' for x, y in diem(4.26, 8)) + f' L{X(8):.1f},120 Z'
    vien = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in diem(0.001, 8, 160))
    # Đuôi của đường cong quá mỏng để nhìn thấy, nên đánh dấu thêm cả đoạn F > 4.26 bằng một dải màu.
    b = [f'<rect x="{X(4.26):.1f}" y="30" width="{X(8) - X(4.26):.1f}" height="30" fill="{YEL}"/>',
         f'<path d="{vung}" fill="{YEL}" stroke="none"/>',
         f'<path d="{vien}" fill="none" stroke="{INK}" stroke-width="1.8"/>',
         line(30, 120, 450, 120), line(X(4.26), 120, X(4.26), 30, INK, 1.5, '5 4'),
         text((X(4.26) + X(8)) / 2, 51, 'miền bác bỏ'),
         cham(X(6), 120, 7, BLUE), line(X(6), 112, X(6), 98, BLUE, 2),
         text(X(6), 90, 'mẫu của ta', fill=BLUE, weight='bold'),
         text(X(0), 142, '0'), text(X(4.26), 142, '4.26'), text(X(6), 142, '6', fill=BLUE, weight='bold')]
    svg(150, ''.join(b), 'mien-f.svg')


def lsd():
    """Ba hiệu trung bình so với LSD của từng cặp."""
    X = lambda v: 110 + v / 3.6 * 340
    b = []
    for i, (cap, hieu, nguong) in enumerate((('1 và 2', 3, LSD12), ('2 và 3', 3, LSD23), ('1 và 3', 0, LSD13))):
        y = 30 + 40 * i
        b.append(text(12, y + 6, f'Cặp {cap}', 'start'))
        if hieu:
            b.append(f'<rect x="{X(0):.1f}" y="{y - 10}" width="{X(hieu) - X(0):.1f}" height="22" fill="{GREY}"/>')
        b.append(line(X(nguong), y - 15, X(nguong), y + 17, BLUE, 4))
        b.append(text(X(hieu) - 6, y + 6, f'{hieu}', 'end') if hieu else text(X(0) + 8, y + 6, '0', 'start'))
    b.append(line(X(0), 12, X(0), 132))
    svg(140, ''.join(b), 'lsd.svg')


def khoang_hieu():
    X = lambda v: 40 + (v + 1) / 7.5 * 400
    lo, hi = 3 - LSD12, 3 + LSD12
    assert (lam_tron(lo), lam_tron(hi)) == (0.5589, 5.4411)
    b = [line(20, 60, 460, 60), line(X(0), 34, X(0), 76, INK, 2, '5 4'),
         line(X(lo), 60, X(hi), 60, BLUE, 6), cham(X(3), 60, 7, BLUE),
         line(X(lo), 50, X(lo), 70, BLUE, 3), line(X(hi), 50, X(hi), 70, BLUE, 3),
         text(X(0), 98, '0'), text(X(lo) + 4, 98, '0.5589', 'start'), text(X(3), 40, '3'),
         text(X(hi), 98, '5.4411')]
    svg(108, ''.join(b), 'khoang-hieu.svg')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    ba_nhom(); hai_canh(); chia_tong(); mien_f(); lsd(); khoang_hieu()
