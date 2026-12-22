"""Vẽ các hình SVG của chương 4 vào ../hinh/ (chạy: python3 content/c4/tinh/ve_hinh.py).
Số trên hình lấy đúng từ ví dụ trong thẻ (xem the.yaml): máy đóng gói, mẫu 16 gói có x̄ = 497, s = 6.
Màu chỉ dùng currentColor và các màu trong BANG_TOI."""
import math, random, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'tools' / 'tinh'))
from bang import z as zq, t as tq

OUT = Path(__file__).resolve().parents[1] / 'hinh'
INK, BLUE, DAM = 'currentColor', '#1d4ed8', '#1e293b'

XB, S, N, MU0 = 497, 6, 16, 500
SE = S / math.sqrt(N)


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


def cham(x, y, fill=BLUE, r=6):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"/>'


def truc(lo, hi, x0=30, x1=450):
    return lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)


def khoang(X, a, b, y, tam=None, trai=20):
    """Đoạn thẳng xanh từ a đến b (None: kéo ra ngoài, có mũi tên), chấm ở tâm."""
    aa = X(a) if a is not None else trai
    bb = X(b) if b is not None else 460
    out = [line(aa, y, bb, y, BLUE, 4)]
    for v, x, huong in ((a, aa, 1), (b, bb, -1)):
        if v is None:
            out.append(f'<path d="M{x + 10 * huong:.1f},{y - 7} L{x:.1f},{y} L{x + 10 * huong:.1f},{y + 7}" '
                       f'fill="none" stroke="{BLUE}" stroke-width="3"/>')
        else:
            out.append(line(x, y - 8, x, y + 8, BLUE, 3))
    if tam is not None:
        out.append(cham(X(tam), y))
    return ''.join(out)


def nam_goi():
    """Hình 4.1: 5 gói 491, 491, 497, 503, 503 quanh trung bình 497."""
    X = truc(488, 506)
    b = [line(20, 78, 460, 78)]
    for v, k in ((491, 2), (497, 1), (503, 2)):
        for i in range(k):
            b.append(cham(X(v), 66 - i * 15))
        b += [line(X(v), 74, X(v), 82), text(X(v), 102, f'{v}')]
    b += [line(X(497), 24, X(497), 56, INK, 1.5, '5 4'), text(X(497), 18, 'x̄ = 497')]
    for v, nhan in ((491, '−6'), (503, '+6')):
        b.append(line(X(497), 36, X(v), 36, BLUE, 2.5))
        b.append(line(X(v), 30, X(v), 42, BLUE, 2.5))
        b.append(text((X(v) + X(497)) / 2, 28, nhan, fill=BLUE))
    svg(480, 110, ''.join(b), 'nam-goi.svg')


def mo_phong(seed, mu=498.0, sigma=6.0, n=16, lan=50):
    rnd = random.Random(seed)
    ds = []
    for _ in range(lan):
        xs = [rnd.gauss(mu, sigma) for _ in range(n)]
        xb = sum(xs) / n
        s = math.sqrt(sum((x - xb) ** 2 for x in xs) / (n - 1))
        e = tq(0.025, n - 1) * s / math.sqrt(n)
        ds.append((xb - e, xb + e))
    return ds


def khoang_50():
    """Hình 4.2: 50 khoảng tin cậy 95% (mu = 498), mỗi khoảng từ một mẫu 16 gói mới."""
    for seed in range(1, 2000):
        ds = mo_phong(seed)
        lo, hi = min(a for a, _ in ds), max(b for _, b in ds)
        if sum(a <= 498 <= b for a, b in ds) == 47 and lo > 490 and hi < 506:
            break
    else:
        raise SystemExit('không tìm được seed')
    Y = lambda v: 170 - (v - 490) / 16 * 140
    b = [line(14, Y(498), 466, Y(498), INK, 1.8, '7 4'), text(14, 20, 'vạch nét đứt: μ = 498 g', 'start')]
    for i, (a, c) in enumerate(ds):
        x = 22 + i * 8.9
        ok = a <= 498 <= c
        b.append(line(x, Y(c), x, Y(a), BLUE if ok else DAM, 2.5 if ok else 4.5))
        if not ok:
            b.append(cham(x, Y(a) + 8 if a > 498 else Y(c) - 8, DAM, 4.5))
    b.append(text(14, 196, 'xanh: trùm μ (47/50)   khoảng có chấm: trật (3/50)', 'start', size=17))
    svg(480, 204, ''.join(b), 'ktc-50-lan.svg')
    return seed


def mau_ta():
    """Hình 4.3: khoảng 95% của mẫu 16 gói."""
    X = truc(492, 502)
    e = tq(0.025, N - 1) * SE
    a, b_ = XB - e, XB + e
    b = [khoang(X, a, b_, 56, XB), text(X(XB), 40, '497'),
         text(X(a), 86, f'{a:.3f}'), text(X(b_), 86, f'{b_:.3f}'),
         text((X(a) + X(XB)) / 2, 40, f'ε = {e:.3f}', fill=BLUE),
         text((X(b_) + X(XB)) / 2, 40, f'ε = {e:.3f}', fill=BLUE)]
    svg(480, 94, ''.join(b), 'khoang-mau-ta.svg')


def mot_hai_phia():
    """Hình 4.4: hai phía và một phía từ cùng một mẫu. Tên hàng ở cột trái để không đè lên số."""
    X = truc(492, 502, 140, 440)
    e2, e1 = tq(0.025, N - 1) * SE, tq(0.05, N - 1) * SE
    b = [line(X(XB), 24, X(XB), 126, INK, 1, '3 4'), text(X(XB), 18, '497')]
    hang = [(40, 'hai phía', XB - e2, XB + e2), (86, 'nhiều nhất', None, XB + e1), (132, 'ít nhất', XB - e1, None)]
    for y, nhan, a, c in hang:
        b += [khoang(X, a, c, y, trai=125), text(14, y + 6, nhan, 'start')]
        if a is not None:
            b.append(text(X(a), y + 26, f'{a:.3f}'))
        if c is not None:
            b.append(text(X(c), y + 26, f'{c:.3f}'))
    svg(480, 164, ''.join(b), 'ktc-mot-hai-phia.svg')


def hai_khoang(ten, tren, duoi, lo, hi):
    """Hai khoảng đặt cạnh nhau, vạch nét đứt ở số trên nhãn (500 g). Tên hàng ở cột trái."""
    X = truc(lo, hi, 170, 440)
    # Vạch đứt quãng ở hàng chữ số để không gạch ngang chữ.
    b = [line(X(MU0), 24, X(MU0), 50, INK, 1.5, '5 4'), line(X(MU0), 72, X(MU0), 97, INK, 1.5, '5 4'),
         text(X(MU0), 18, 'nhãn 500')]
    for y, (nhan, a, c, tam) in zip((40, 88), (tren, duoi)):
        b += [khoang(X, a, c, y, tam), text(14, y + 6, nhan, 'start'),
              text(X(a), y + 26, f'{a:g}'), text(X(c), y + 26, f'{c:g}')]
    svg(480, 120, ''.join(b), ten)


def tam_khoang():
    """Hình 4.5: tâm ở trung bình mẫu (đúng) và tâm ở số trên nhãn (sai)."""
    e = round(tq(0.025, N - 1) * SE, 3)
    hai_khoang('tam-khoang.svg', ('đúng: tâm 497', XB - e, XB + e, XB),
               ('sai: tâm 500', MU0 - e, MU0 + e, MU0), 493, 504)


def student():
    """Hình 4.6: ngưỡng t_{0.025;nu} theo nu = 4, 9, 15, 29 và vô cực (z_0.025 = 1.96)."""
    x0, x1 = 30, 460
    Y = lambda v: 140 - (v - 1.8) / 1.0 * 90
    b = [line(x0, 158, x1, 158),
         line(x0, Y(zq(0.025)), x1, Y(zq(0.025)), BLUE, 1.5, '6 4'),
         text(x1, Y(zq(0.025)) + 21, f'bảng chuẩn: {zq(0.025)}', 'end', fill=BLUE)]
    for i, (nu, n) in enumerate(((4, '5'), (9, '10'), (15, '16'), (29, '30'), ('inf', 'rất lớn'))):
        x = 64 + i * 86
        v = tq(0.025, nu)
        if nu != 'inf':
            b += [cham(x, Y(v)), text(x, Y(v) - 12, f'{v}', weight='bold')]
        b.append(text(x, 180, f'n = {n}' if nu != 'inf' else 'n rất lớn'))
    b.append(text(x0, 18, 'ngưỡng Student, tin cậy 95%', 'start'))
    svg(480, 188, ''.join(b), 'nguong-student.svg')


def z_hay_t():
    """Hình 4.7: cùng mẫu, ngưỡng 2.13 (đúng) và 1.96 (sai)."""
    et, ez = round(tq(0.025, N - 1) * SE, 3), round(zq(0.025) * SE, 3)
    hai_khoang('z-hay-t.svg', ('đúng: t = 2.13', XB - et, XB + et, XB),
               ('sai: z = 1.96', XB - ez, XB + ez, XB), 492, 502)


def co_mau():
    """Hình 4.8: khoảng 95% với sigma = 6, n = 25, 100, 400."""
    X = truc(-3, 3, 70, 370)
    b = [line(X(0), 30, X(0), 140, INK, 1, '3 4'), text(X(0), 20, 'tâm')]
    for i, n in enumerate((25, 100, 400)):
        y = 50 + i * 40
        e = zq(0.025) * 6 / math.sqrt(n)
        b += [khoang(X, -e, e, y), text(14, y + 6, f'n = {n}', 'start'), text(466, y + 6, f'ε = {e:.3f}', 'end')]
    svg(480, 146, ''.join(b), 'co-mau.svg')


def do_dai():
    """Hình 4.9: độ dài khoảng bằng 2 lần độ chính xác."""
    b = [khoang(lambda v: v, 90, 390, 40, 240),
         text(165, 26, 'ε = 2 g', fill=BLUE), text(315, 26, 'ε = 2 g', fill=BLUE),
         line(90, 60, 90, 82), line(390, 60, 390, 82), line(90, 72, 390, 72),
         text(240, 96, 'độ dài = 2ε = 4 g', weight='bold')]
    svg(480, 104, ''.join(b), 'do-dai.svg')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    print('seed =', khoang_50())
    nam_goi(); mau_ta(); mot_hai_phia(); tam_khoang(); student(); z_hay_t(); co_mau(); do_dai()
