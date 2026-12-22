"""Vẽ các hình SVG của thẻ chương 3 vào ../hinh/ (chạy: python3 content/c3/tinh/ve_hinh.py).
Số trên hình lấy đúng từ ví dụ trong thẻ. Màu: currentColor và các màu trong BANG_TOI."""
from math import comb, exp, factorial, pi, sqrt
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'hinh'
INK, BLUE, YEL, XANH = 'currentColor', '#1d4ed8', '#fde68a', '#dbeafe'


def svg(h, body, name):
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 {h}" font-family="sans-serif" font-size="18">{"".join(body)}</svg>\n', encoding='utf-8')


def tx(x, y, s, a='middle', fill=INK, bold=False):
    b = ' font-weight="bold"' if bold else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" fill="{fill}"{b}>{s}</text>'


def rc(x, y, w, h, fill='none', stroke=INK):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'


def ln(x1, y1, x2, y2, stroke=INK, w=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"{d}/>'


def dot(x, y, fill=BLUE, r=6):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"/>'


def npdf(x, m=0, s=1):
    return exp(-(x - m) ** 2 / (2 * s * s)) / (s * sqrt(2 * pi))


def pts(f, a, b, X, Y, n=80):
    return [(X(a + (b - a) * i / n), Y(f(a + (b - a) * i / n))) for i in range(n + 1)]


def curve(f, a, b, X, Y, stroke=INK, w=1.8, dash=None):
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts(f, a, b, X, Y))
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<polyline points="{p}" fill="none" stroke="{stroke}" stroke-width="{w}"{d}/>'


def area(f, a, b, X, Y, fill=YEL):
    p = [(X(a), Y(0))] + pts(f, a, b, X, Y) + [(X(b), Y(0))]
    s = ' '.join(f'{x:.1f},{y:.1f}' for x, y in p)
    return f'<polygon points="{s}" fill="{fill}" stroke="none"/>'


def binom(n, p):
    return [comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]


def cot(vals, ks, x0, dx, base, scale, w, to=(), nhan=()):
    b = [ln(x0 - 10, base, x0 + dx * len(ks), base)]
    for i, k in enumerate(ks):
        x = x0 + i * dx
        v = vals[k]
        b += [rc(x, base - v * scale, w, v * scale, YEL if k in to else XANH), tx(x + w / 2, base + 22, str(k))]
        if k in nhan:
            b.append(tx(x + w / 2, base - v * scale - 6, f'{v:.4f}'))
    return b


def bernoulli():
    base = 108
    b = [ln(120, base, 360, base), rc(150, base - 80, 60, 80, XANH), rc(270, base - 20, 60, 20, YEL),
         tx(180, base - 86, '0.8'), tx(300, base - 26, '0.2'), tx(180, base + 22, 'X = 0'), tx(300, base + 22, 'X = 1')]
    svg(136, b, 'bernoulli.svg')


def nhi_thuc():
    svg(136, cot(binom(10, .2), range(8), 62, 48, 108, 270, 32, to=(2,), nhan=(2,)), 'nhi-thuc.svg')


def nhi_thuc_tb():
    b = cot(binom(10, .2), range(8), 62, 48, 90, 220, 32, to=(2,))
    # khoảng 2 ± 1.2649 lần, dưới trục
    X = lambda k: 78 + k * 48
    b += [ln(X(2 - 1.2649), 126, X(2 + 1.2649), 126, BLUE, 3), tx(X(2 + 1.2649) + 10, 132, '2 ± 1.26', 'start', BLUE)]
    svg(140, b, 'nhi-thuc-tb.svg')


def it_nhat():
    b = []
    for k in range(11):
        x = 20 + k * 40
        b += [rc(x, 36, 36, 36, YEL if k >= 2 else 'none'), tx(x + 18, 60, str(k))]
    b += [ln(20, 24, 96, 24, INK, 2), tx(58, 16, 'phần bù'), ln(100, 84, 456, 84, BLUE, 3),
          tx(278, 108, 'ít nhất 2 gói lỗi', fill=BLUE)]
    svg(116, b, 'it-nhat.svg')


def sieu_boi():
    b = []
    for i in range(20):
        x, y = 70 + (i % 10) * 34, 12 + (i // 10) * 34
        b.append(rc(x, y, 28, 28, YEL if i < 5 else XANH))
    b.append(tx(240, 102, '20 gói, 5 gói lỗi được tô màu'))
    svg(112, b, 'sieu-boi.svg')


def co_hoan_lai():
    b = []
    for r, (ten, v) in enumerate([('không trả lại', .4696), ('có trả lại', .4219)]):
        y = 14 + r * 40
        b += [tx(150, y + 20, ten, 'end'), rc(160, y, v * 500, 28, YEL if r == 0 else XANH), tx(168 + v * 500, y + 20, f'{v:.4f}', 'start')]
    svg(92, b, 'co-hoan-lai.svg')


def poisson():
    v = [exp(-3) * 3 ** k / factorial(k) for k in range(12)]
    svg(136, cot(v, range(9), 45, 45, 108, 340, 30, to=(2,), nhan=(2,)), 'poisson.svg')


def khoang():
    b = [ln(30, 70, 450, 70)]
    for i in range(4):
        x = 30 + i * 140
        b += [ln(x, 60, x, 80), tx(x, 102, f'{i} giờ')]
    b += [tx(100 + i * 140, 56, 'TB 3 lần') for i in range(3)]
    b += [ln(30, 24, 450, 24, BLUE, 3), tx(240, 17, 'cả 3 giờ: TB 9 lần', fill=BLUE)]
    svg(112, b, 'khoang.svg')


def deu():
    X = lambda x: 45 + x * 26
    b = [rc(X(0), 30, X(15) - X(0), 66, XANH), rc(X(10), 30, X(15) - X(10), 66, YEL), ln(30, 96, 460, 96),
         tx(X(5), 70, 'đều như nhau'), tx(X(12.5), 70, '1/3'), tx(X(0), 120, '0'), tx(X(10), 120, '10'), tx(X(15), 120, '15 phút')]
    svg(128, b, 'deu.svg')


def _chuong(ten, vung=None, moc=(), them=(), h=136):
    X = lambda x: 240 + (x - 500) * 7
    Y = lambda f: 108 - f * 2300
    f = lambda x: npdf(x, 500, 10)
    b = []
    if vung:
        b.append(area(f, vung[0], vung[1], X, Y))
    b += [curve(f, 470, 530, X, Y), ln(25, 108, 455, 108)]
    for x, s in moc:
        b += [ln(X(x), 108, X(x), 114), tx(X(x), 132, s)]
    for fn in them:
        b += fn(X, Y, f)
    svg(h, b, ten)


def chuong():
    _chuong('chuong.svg', moc=[(490, '490'), (500, 'μ = 500'), (510, '510')],
            them=[lambda X, Y, f: [ln(X(500), 108, X(500), Y(f(500)), dash='5 4'),
                                   ln(X(500), Y(f(510)), X(510), Y(f(510)), BLUE, 3), tx(X(510) + 24, Y(f(510)) - 4, 'σ = 10', 'start', BLUE)]])


def chuan_hoa():
    _chuong('chuan-hoa.svg', vung=(490, 515), moc=[(490, '490'), (500, '500'), (515, '515 g')],
            them=[lambda X, Y, f: [tx(X(490), 154, '−1'), tx(X(500), 154, '0'), tx(X(515), 154, '1.5 = z')]], h=160)


def doi_xung():
    _chuong('doi-xung.svg', vung=(485, 515), moc=[(485, '485'), (500, '500'), (515, '515')])


def phan_vi():
    _chuong('phan-vi.svg', vung=(516.4, 530), moc=[(500, '500'), (516.4, '516.4')],
            them=[lambda X, Y, f: [tx(X(521), 78, '5%', 'start')]])


def phuong_sai():
    _chuong('phuong-sai.svg', moc=[(480, '480'), (490, '490'), (500, '500'), (510, '510'), (520, '520')],
            them=[lambda X, Y, f: [ln(X(500), Y(f(510)), X(510), Y(f(510)), BLUE, 3), tx(X(510) + 24, Y(f(510)) - 4, 'σ = 10', 'start', BLUE)]])


def hieu():
    X = lambda x: 150 + x * 8.5
    Y = lambda f: 108 - f * 2300
    f = lambda x: npdf(x, 10, 10)
    b = [area(f, 0, 38, X, Y), curve(f, -18, 38, X, Y), ln(0 + 10, 108, 470, 108), ln(X(0), 114, X(0), 30, dash='5 4'),
         tx(X(0), 132, '0'), tx(X(10), 132, '10'), tx(465, 132, 'X − Y (g)', 'end'), tx(X(10), 88, '0.8413')]
    svg(140, b, 'hieu.svg')


def mu():
    X = lambda x: 50 + x * 32
    Y = lambda f: 112 - f * 380
    f = lambda x: .25 * exp(-.25 * x)
    b = [area(f, 0, 2, X, Y), curve(f, 0, 12, X, Y), ln(40, 112, 455, 112), ln(50, 112, 50, 10),
         tx(X(0), 134, '0'), tx(X(2), 134, '2'), tx(X(4), 134, '4'), tx(X(8), 134, '8'), tx(455, 134, 'năm', 'end'),
         tx(X(2.6), 34, 'vùng tô màu: 0.3935', 'start')]
    svg(142, b, 'mu.svg')


def khong_nho():
    X = lambda x: 40 + x * 56
    b = []
    for r, (a, ten) in enumerate([(0, 'máy mới'), (2, 'máy đã chạy 2 năm')]):
        y = 40 + r * 62
        b += [ln(30, y, 450, y), rc(X(a + 4), y - 12, 450 - X(a + 4), 12, YEL), dot(X(a), y),
              tx(X(a), y - 16, ten, 'start'), tx(X(a), y + 22, str(a)), tx(X(a + 4), y + 22, str(a + 4)), tx(450, y - 18, '0.3679', 'end')]
    svg(132, b, 'khong-nho.svg')


def poisson_mu():
    X = lambda t: 30 + t * 140
    b = [ln(20, 60, 460, 60)]
    b += [dot(X(t), 60) for t in (.2, .45, .8, 1.55, 1.85, 2.6)]
    for i in range(4):
        b += [ln(X(i), 52, X(i), 70), tx(X(i), 92, f'{i} giờ')]
    b += [ln(X(.8), 36, X(1.55), 36, INK, 2), tx(X(1.175), 28, 'chờ T'), tx(X(.5), 28, '3 lần kẹt')]
    svg(100, b, 'poisson-mu.svg')


def hai_tang():
    b = [rc(20, 30, 180, 60, XANH), tx(110, 56, 'một máy'), tx(110, 80, 'p = 0.3679'),
         ln(205, 60, 265, 60, INK, 2), ln(265, 60, 253, 53, INK, 2), ln(265, 60, 253, 67, INK, 2),
         rc(270, 30, 190, 60, YEL), tx(365, 56, '5 máy'), tx(365, 80, 'B(5; 0.3679)'),
         tx(110, 18, 'phân phối mũ'), tx(365, 18, 'nhị thức')]
    svg(100, b, 'hai-tang.svg')


def clt():
    def tb(n):
        d = [1.0]
        for _ in range(n):
            moi = [0.0] * (len(d) + 5)
            for i, v in enumerate(d):
                for j in range(6):
                    moi[i + j] += v / 6
            d = moi
        return d
    b = []
    for r, n in enumerate([1, 2, 30]):
        x0, d = 15 + r * 160, tb(n)
        top, w = max(d), 130 / len(d)
        b.append(ln(x0, 92, x0 + 130, 92))
        for i, v in enumerate(d):
            b.append(rc(x0 + i * w, 92 - v / top * 72, w, v / top * 72, YEL, INK if n < 5 else YEL))
        b += [tx(x0 + 65, 116, f'n = {n}'), tx(x0, 138, '1'), tx(x0 + 130, 138, '6')]
    svg(146, b, 'clt.svg')


def trung_binh():
    X = lambda x: 240 + (x - 500) * 7
    Y = lambda f: 112 - f * 600
    b = [area(lambda x: npdf(x, 500, 2.5), 488, 495, X, Y), curve(lambda x: npdf(x, 500, 10), 470, 530, X, Y, dash='6 4'),
         curve(lambda x: npdf(x, 500, 2.5), 488, 512, X, Y), ln(25, 112, 455, 112),
         tx(X(495), 134, '495', 'end'), tx(X(500), 134, '500', 'start'), tx(X(506), 40, 'trung bình 16 gói', 'start'),
         tx(X(513), 94, 'một gói', 'start')]
    svg(142, b, 'trung-binh.svg')


def hieu_chinh():
    X = lambda x: 240 + (x - 60) * 56
    Y = lambda f: 100 - f * 2600
    v = binom(100, .5)
    b = []
    for k in range(57, 64):
        b += [rc(X(k - .5), Y(v[k]), 56, v[k] * 2600, YEL if k >= 60 else XANH), tx(X(k), 122, str(k))]
    b += [ln(30, 100, 450, 100), ln(X(59.5), 100, X(59.5), 20, BLUE, 3), tx(X(59.5) + 8, 30, 'bắt đầu từ 59.5', 'start', BLUE)]
    svg(130, b, 'hieu-chinh.svg')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    for f in (bernoulli, nhi_thuc, nhi_thuc_tb, it_nhat, sieu_boi, co_hoan_lai, poisson, khoang, deu, chuong, chuan_hoa,
              doi_xung, phan_vi, phuong_sai, hieu, mu, khong_nho, poisson_mu, hai_tang, clt, trung_binh, hieu_chinh):
        f()
