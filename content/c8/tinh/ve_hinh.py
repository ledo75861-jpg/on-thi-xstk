"""Vẽ các hình SVG của chương 8 vào ../hinh/ (chạy: python3 content/c8/tinh/ve_hinh.py).
Số trên hình lấy từ ví dụ xuyên suốt trong thẻ (the.yaml), các assert bên dưới kiểm số viết trong thẻ.
Màu chỉ dùng currentColor và các màu trong BANG_TOI."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'tools' / 'tinh'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import HoiQuy, q_t, F, lam_tron  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / 'hinh'
INK, BLUE, YEL, GREY = 'currentColor', '#1d4ed8', '#fde68a', '#e2e8f0'

# Ví dụ xuyên suốt: số giờ luyện đề và điểm.
XS, YS = [1, 2, 3, 4, 5], [3, 5, 4, 8, 10]
H = HoiQuy({'x': '; '.join(map(str, XS)), 'y': '; '.join(map(str, YS))})
B0, B1 = lam_tron(H.b0), lam_tron(H.b1)
assert (B0, B1, lam_tron(H.Sxx), lam_tron(H.Syy), lam_tron(H.Sxy)) == (0.9, 1.7, 10, 34, 17)
assert (lam_tron(H.ssr), lam_tron(H.sse), lam_tron(H.r2), lam_tron(H.f), lam_tron(H.mse)) == (28.9, 5.1, 0.85, 17, 1.7)
assert round(H.r, 3) == 0.922 and lam_tron(H.sig) == 1.3038
T3, F13 = q_t(0.025, 3), F(0.05, 1, 3)
assert (T3, F13, F(0.05, 1, 2), F(0.05, 1, 30)) == (3.18, 10.13, 18.51, 4.17)
KTC1 = (lam_tron(B1 - T3 * H.se1), lam_tron(B1 + T3 * H.se1))
KTC0 = (lam_tron(B0 - T3 * H.se0), lam_tron(B0 + T3 * H.se0))
assert KTC1 == (0.3889, 3.0111) and KTC0 == (-3.4486, 5.2486)
assert (lam_tron(B0 - T3 * math.sqrt(1.53)), lam_tron(B0 + T3 * math.sqrt(1.53))) == (-3.0334, 4.8334)
assert (lam_tron(B1 / H.se1), lam_tron(B0 / H.se0)) == (4.1231, 0.6581)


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


def dot(x, y, r=5, fill=BLUE, vien=False):
    v = f' stroke="{INK}" stroke-width="2"' if vien else ''
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"{v}/>'


def rect(x, y, w, h, fill):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>'


def X(v):
    return 60 + v / 5.5 * 390


def Y(v):
    return 150 - v / 11 * 138


def khung():
    b = [line(X(0), Y(0), X(5.5), Y(0)), line(X(0), Y(0), X(0), Y(11))]
    b += [text(X(v), 168, str(v), size=15) for v in XS]
    b += [text(X(0) - 8, Y(v) + 5, str(v), 'end', size=15) for v in (0, 5, 10)]
    b.append(text(X(5.5), 168, 'giờ', 'end', size=15))
    b.append(text(X(0) + 8, 16, 'điểm', 'start', size=15))
    return b


def duong():
    return line(X(0), Y(B0), X(5.4), Y(B0 + B1 * 5.4), INK, 2)


def h81():
    b = khung() + [duong()] + [dot(X(a), Y(c)) for a, c in zip(XS, YS)]
    b.append(text(X(4.1), Y(3.4), f'ŷ = {B0} + {B1}x', 'start'))
    svg(480, 174, ''.join(b), 'duong-qua-cham.svg')


def h82():
    b = khung() + [duong()]
    for a, c in zip(XS, YS):
        b += [line(X(a), Y(c), X(a), Y(B0 + B1 * a), BLUE, 3), dot(X(a), Y(c))]
    assert YS[2] - (B0 + B1 * 3) == -2
    b.append(text(X(3) + 10, Y(4.6), 'e = −2', 'start', BLUE, weight='bold'))
    svg(480, 174, ''.join(b), 'phan-du.svg')


def h83():
    """Ba đám chấm minh họa r gần 1, gần 0, gần -1."""
    len_ = [(0, 8), (1, 20), (2, 26), (3, 40), (4, 47), (5, 61), (6, 66)]
    tan = [(0, 30), (1, 58), (2, 12), (3, 44), (4, 10), (5, 52), (6, 34)]
    b = []
    for i, (ds, nhan) in enumerate(((len_, 'r gần 1'), (tan, 'r gần 0'), ([(a, 70 - c) for a, c in len_], 'r gần −1'))):
        x0 = 12 + i * 162
        b += [line(x0, 84, x0 + 134, 84), line(x0, 6, x0, 84)]
        b += [dot(x0 + 10 + a * 19, 80 - c, 4) for a, c in ds]
        b.append(text(x0 + 67, 106, nhan, size=16))
    svg(480, 112, ''.join(b), 'ba-muc-r.svg')


def h84():
    """Trục điểm, bạn học 5 giờ: 10 - 6 = (9.4 - 6) + (10 - 9.4)."""
    y, yh, tb = YS[4], B0 + B1 * 5, H.yb
    assert (y, lam_tron(yh), tb) == (10, 9.4, 6)
    T = lambda v: 40 + (v - tb) / (y - tb) * 390
    b = [rect(T(tb), 30, T(yh) - T(tb), 22, YEL), rect(T(yh), 30, T(y) - T(yh), 22, BLUE),
         text(T((tb + yh) / 2), 20, 'đường giải thích 3.4', size=16),
         text(462, 20, 'phần dư 0.6', 'end', BLUE, size=16),
         line(T(tb), 24, T(tb), 60), line(T(yh), 24, T(yh), 60), dot(T(y), 41, 7, vien=True),
         text(T(tb) - 10, 80, 'trung bình 6', 'start', size=16), text(T(yh) + 6, 80, 'đoán 9.4', 'end', size=16),
         text(T(y) + 4, 80, 'thật 10', fill=BLUE, size=16, weight='bold')]
    svg(480, 88, ''.join(b), 'ba-doan.svg')


def h85():
    x0, w = 20, 440
    moc = x0 + w * H.r2
    b = [rect(x0, 10, moc - x0, 30, YEL), rect(moc, 10, x0 + w - moc, 30, GREY),
         text((x0 + moc) / 2, 31, 'SSR = 28.9'), text((moc + x0 + w) / 2, 31, '5.1', size=16),
         text(x0 + w / 2, 66, 'SST = 34'), line(x0, 48, x0 + w, 48), line(x0, 42, x0, 54), line(x0 + w, 42, x0 + w, 54)]
    svg(480, 74, ''.join(b), 'ty-le-r2.svg')


def khoang(lo, hi, a, b_, ten):
    T = lambda v: 30 + (v - a) / (b_ - a) * 420
    b = [line(20, 46, 460, 46), rect(T(lo), 34, T(hi) - T(lo), 24, YEL),
         line(T(0), 20, T(0), 68, INK, 2), text(T(0), 90, '0'),
         text(T(lo), 24, f'{lo}', size=16), text(T(hi), 24, f'{hi}', size=16)]
    return b


def h86():
    b = khoang(*KTC1, -0.7, 3.6, 'goc')
    T = lambda v: 30 + (v + 0.7) / 4.3 * 420
    b += [dot(T(B1), 46, 6, vien=True), text(T(B1), 90, f'{B1}', fill=BLUE, weight='bold')]
    svg(480, 98, ''.join(b), 'ktc-goc.svg')


def h87():
    b = khoang(*KTC0, -4.4, 6.2, 'chan')
    T = lambda v: 30 + (v + 4.4) / 10.6 * 420
    b += [dot(T(B0), 46, 6, vien=True), text(T(B0) + 4, 90, f'{B0}', 'start', BLUE, weight='bold')]
    svg(480, 98, ''.join(b), 'ktc-chan.svg')


def h88():
    """Mật độ Fisher (1, 3) vẽ theo dạng, miền bác bỏ bên phải 10.13, mẫu F = 17."""
    T = lambda v: 30 + v / 20 * 430
    pdf = lambda v: v ** -0.5 * (1 + v / 3) ** -2
    # Đuôi phải rất thấp: nâng nhẹ phần đuôi (vẫn giảm đều) để miền bác bỏ nhìn thấy được.
    cao = lambda v: 110 - (min(pdf(v) / pdf(0.35), 1) * 70 + 24 * math.exp(-v / 14))
    diem = [0.35 + (20 - 0.35) * (i / 120) ** 1.6 for i in range(121)]
    d = 'M' + ' L'.join(f'{T(v):.1f},{cao(v):.1f}' for v in diem)
    vung = [F13 + (20 - F13) * i / 40 for i in range(41)]
    p = f'M{T(F13):.1f},110 ' + ' '.join(f'L{T(v):.1f},{cao(v):.1f}' for v in vung) + f' L{T(20):.1f},110 Z'
    b = [f'<path d="{p}" fill="{YEL}" stroke="none"/>', f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.8"/>',
         line(30, 110, 460, 110), line(T(F13), 110, T(F13), 66, INK, 1.5, '5 4'),
         dot(T(17), 110, 7), line(T(17), 102, T(17), 62, BLUE, 1.5),
         text(T(17), 56, 'mẫu của ta', fill=BLUE, weight='bold'),
         text(T(F13), 132, f'{F13}'), text(T(17), 132, '17', fill=BLUE)]
    svg(480, 140, ''.join(b), 'mien-f.svg')


def h89():
    """Ba đồ thị phần dư: đều, hình phễu, cong."""
    deu = [(0, 12), (1, -14), (2, 6), (3, -8), (4, 15), (5, -12), (6, 9), (7, -5), (8, 13), (9, -10)]
    pheu = [(0, 2), (1, -3), (2, 6), (3, -8), (4, 13), (5, -16), (6, 22), (7, -24), (8, 28), (9, -30)]
    cong = [(i, round(26 - 2.6 * (i - 4.5) ** 2)) for i in range(10)]
    b = []
    for i, (ds, nhan) in enumerate(((deu, 'đều'), (pheu, 'hình phễu'), (cong, 'uốn cong'))):
        x0 = 12 + i * 162
        b += [line(x0, 40, x0 + 140, 40, INK, 1.2, '4 3'), line(x0, 4, x0, 76)]
        b += [dot(x0 + 10 + a * 13.5, 40 - c, 3.5) for a, c in ds]
        b.append(text(x0 + 70, 98, nhan, size=16))
    svg(480, 104, ''.join(b), 'do-thi-phan-du.svg')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    for f in (h81, h82, h83, h84, h85, h86, h87, h88, h89):
        f()
