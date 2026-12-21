"""Vẽ các hình SVG của chương 4 vào ../hinh/ (chạy: python3 content/c4/tinh/ve_hinh.py).
Số trên hình lấy đúng từ ví dụ trong thẻ (xem the.yaml). Màu chỉ dùng currentColor và các màu trong BANG_TOI.
Hình 4.1 và 4.2 chuyển từ chương 5 (thẻ khoảng tin cậy)."""
import math, random, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'tools' / 'tinh'))
from bang import z as zq, t as tq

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


def h41():
    """Hình 4.1: 50 khoảng tin cậy 95% (mu = 50, sigma = 4.8, n = 16), mỗi khoảng từ một mẫu mới."""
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
    b.append(text(x0, 350, f'xanh: khoảng chứa μ ({trung}/50)   khoảng có chấm: khoảng trật ({50 - trung}/50)', 'start', size=16))
    svg(480, 362, ''.join(b), 'ktc-50-lan.svg')
    return seed, trung, e


def h42():
    """Hình 4.2: hai phía và một phía cho mu từ x̄ = 52.4, sigma = 4.8, n = 16, độ tin cậy 95%."""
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


def h43():
    """Hình 4.3: ngưỡng t_{0.025;nu} theo nu = 4, 9, 15, 29 và vô cực (z_0.025 = 1.96)."""
    x0, x1 = 60, 440
    lo, hi = 1.9, 3.0
    Y = lambda v: 150 - (v - lo) / (hi - lo) * 110
    cot = [(4, 'ν = 4'), (9, 'ν = 9'), (15, 'ν = 15'), (29, 'ν = 29'), ('inf', 'ν → ∞')]
    b = [line(x0, 150, x1, 150), line(x0, 150, x0, 36)]
    b.append(line(x0, Y(zq(0.025)), x1, Y(zq(0.025)), BLUE, 1.5, '6 4'))
    b.append(text(x0 + 6, Y(zq(0.025)) - 8, f'z₀.₀₂₅ = {zq(0.025)}', 'start', fill=BLUE, size=16))
    for i, (nu, nhan) in enumerate(cot):
        x = x0 + 40 + i * 78
        v = tq(0.025, nu)
        b.append(f'<circle cx="{x}" cy="{Y(v):.1f}" r="5" fill="{BLUE}"/>')
        b.append(text(x, Y(v) - 12, f'{v}', size=16, weight='bold'))
        b.append(text(x, 172, nhan, size=16))
    b.append(text(x0 + 2, 20, 't₀.₀₂₅;ν (bảng Student, làm tròn 2 chữ số)', 'start', size=16))
    svg(480, 185, ''.join(b), 'nguong-student.svg')


def h44():
    """Hình 4.4: khoảng tin cậy 95% quanh cùng x̄, sigma = 3, n = 25, 100, 400."""
    sigma = 3.0
    x0, x1 = 20, 460
    X = lambda v: (x0 + x1) / 2 + v / 1.9 * (x1 - x0) / 2
    b = [line(X(0), 40, X(0), 168, INK, 1, '3 4'), text(X(0), 24, 'x̄')]
    for i, n in enumerate((25, 100, 400)):
        y = 70 + i * 40
        e = zq(0.025) * sigma / math.sqrt(n)
        b.append(line(X(-e), y, X(e), y, BLUE, 4))
        for v in (-e, e):
            b.append(line(X(v), y - 7, X(v), y + 7, BLUE, 3))
        b.append(text(x0 + 2, y - 12, f'n = {n}', 'start', size=16))
        b.append(text(X(e) + 6, y + 5, f'ε = {e:.3f}', 'start', size=16))
    svg(480, 185, ''.join(b), 'co-mau.svg')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    print('h41 seed, trung, eps =', h41())
    h42(); h43(); h44()
