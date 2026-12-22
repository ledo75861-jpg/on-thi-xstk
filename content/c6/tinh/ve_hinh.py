"""Vẽ các hình SVG của chương 6 vào ../hinh/ (chạy: python3 content/c6/tinh/ve_hinh.py).
Số trên hình lấy đúng từ ví dụ trong thẻ (xem the.yaml). Màu chỉ dùng currentColor và các màu trong BANG_TOI."""
import math, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'tools' / 'tinh'))
from bang import z as zq

OUT = Path(__file__).resolve().parents[1] / 'hinh'
INK, BLUE, YEL, GREY, SKY = 'currentColor', '#1d4ed8', '#fde68a', '#e2e8f0', '#dbeafe'


def svg(w, h, body, name):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="sans-serif" font-size="18">'
         f'{body}</svg>\n')
    (OUT / name).write_text(s, encoding='utf-8')


# Hình có ô vàng tự khai màu nền tối: màu vàng chung của trang ở nền tối quá sẫm, khó nhận ra là "vàng".
# Có khối @media dark thì trang không tự đổi màu cứng nữa, nên mọi màu cứng của hình phải khai ở đây.
STYLE_VANG = ('<style>@media (prefers-color-scheme: dark) {'
              f'[fill="{YEL}"] {{ fill: #d9a900; }} [fill="{GREY}"] {{ fill: #2a2f36; }} [fill="{SKY}"] {{ fill: #1c2f4d; }} '
              f'[fill="{BLUE}"] {{ fill: #7db4ff; }} [stroke="{BLUE}"] {{ stroke: #7db4ff; }} .tren-vang {{ fill: #1c1c1a; }}'
              '}</style>')


def text(x, y, s, anchor='middle', fill=INK, size=None, weight=None):
    extra = (f' font-size="{size}"' if size else '') + (f' font-weight="{weight}"' if weight else '')
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}"{extra}>{s}</text>'


def line(x1, y1, x2, y2, stroke=INK, w=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"{d}/>'


def rect(x, y, w, h, fill, stroke='none'):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}"/>'


def dot(x, y, fill=BLUE, r=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"/>'


def gia_thuyet():
    """Hình 6.1: hai trung bình mẫu 499 (máy B) và 501 (máy A) trên trục khối lượng."""
    X = lambda v: 40 + (v - 498) / 4 * 400
    b = [line(40, 62, 440, 62)]
    for v, nhan in ((499, 'máy B: 499 g'), (501, 'máy A: 501 g')):
        b += [dot(X(v), 62, BLUE, 7), text(X(v), 90, nhan)]
    b += [line(X(499), 34, X(501), 34, INK, 1.5), line(X(499), 28, X(499), 46), line(X(501), 28, X(501), 46),
          text(X(500), 24, 'chênh 2 g', weight='bold')]
    svg(480, 100, ''.join(b), 'gia-thuyet.svg')


def doc_lap_cap():
    """Hình 6.2: theo cặp (nối từng người) và độc lập (hai nhóm rời)."""
    b = [text(110, 20, 'Theo cặp', weight='bold'), text(345, 20, 'Độc lập', weight='bold')]
    ys = [42, 64, 86, 108, 130]
    for y in ys:
        b += [line(60, y, 160, y, INK, 1.5), dot(60, y), dot(160, y)]
    b += [text(60, 158, 'trước', size=16), text(160, 158, 'sau', size=16)]
    for y in ys:
        b += [dot(295, y), dot(395, y, INK)]
    b += [text(295, 158, 'máy A', size=16), text(395, 158, 'máy B', size=16), line(228, 12, 228, 164, INK, 1, '4 4')]
    svg(460, 170, ''.join(b), 'doc-lap-cap.svg')


def sai_so_hieu():
    """Hình 6.3: từ 499 đến 501 là hai lần sai số chuẩn (1 g)."""
    X = lambda v: 90 + (v - 499) * 150
    b = [text(456, 70, 'g', 'start', size=16), rect(X(499), 30, 150, 34, YEL, INK), rect(X(500), 30, 150, 34, YEL, INK),
         line(40, 64, 440, 64)]
    for v in (499, 500, 501):
        b += [line(X(v), 60, X(v), 72, INK, 2), text(X(v), 94, f'{v}')]
    b += [dot(X(501), 64, BLUE, 7), text(X(499.5), 53, '1 g').replace('<text ', '<text class="tren-vang" '),
          text(X(500.5), 53, '1 g').replace('<text ', '<text class="tren-vang" '),
          text(X(500), 20, 'mỗi ô là một sai số chuẩn', size=16)]
    svg(480, 100, STYLE_VANG + ''.join(b), 'sai-so-hieu.svg')


def nguong_hieu():
    """Hình 6.4: đường chuẩn tắc, vùng bác bỏ bên phải 1.64, mẫu của ta ở 2."""
    ng = zq(0.05)
    assert ng == 1.64
    X = lambda v: 40 + (v + 3.4) / 6.8 * 400
    Y = lambda v: 112 - math.exp(-v * v / 2) * 92
    pts = lambda a, c, n: ' L'.join(f'{X(a + (c - a) * i / n):.1f},{Y(a + (c - a) * i / n):.1f}' for i in range(n + 1))
    b = [f'<path d="M{X(ng):.1f},112 L{pts(ng, 3.4, 40)} L{X(3.4):.1f},112 Z" fill="{YEL}"/>',
         f'<path d="M{pts(-3.4, 3.4, 120)}" fill="none" stroke="{INK}" stroke-width="1.8"/>',
         line(40, 112, 440, 112), line(X(ng), 112, X(ng), 52, INK, 1.5, '5 4'), line(X(0), 108, X(0), 116),
         text(X(0), 134, '0'), text(X(ng) - 4, 134, '1.64', 'end'), dot(X(2), 112, BLUE, 7),
         text(X(2) + 6, 134, '2', 'start', BLUE, weight='bold'), text(X(2.5), 60, '5%', weight='bold'), text(446, 118, 'z', 'start', size=16)]
    svg(480, 142, STYLE_VANG + ''.join(b), 'nguong-hieu.svg')


def phuong_sai_gop():
    """Hình 6.5: s_p^2 = 12.0625 nằm giữa 9 và 16."""
    X = lambda v: 40 + (v - 8) / 9 * 400
    b = [line(40, 50, 440, 50)]
    for v, nhan in ((9, 'máy A: 9'), (16, 'máy B: 16')):
        b += [line(X(v), 40, X(v), 60, INK, 2), text(X(v), 82, nhan)]
    b += [dot(X(12.0625), 50, BLUE, 7), text(X(12.0625), 26, '12.0625', fill=BLUE, weight='bold'),
          line(X(12.5), 42, X(12.5), 58, INK, 1.5, '3 3'), text(X(12.5) + 4, 82, '12.5', 'start', size=16)]
    svg(480, 90, ''.join(b), 'phuong-sai-gop.svg')


def hieu_cap():
    """Hình 6.6: năm hiệu 3, 4, 1, 5, 2 trên một trục, trung bình 3."""
    X = lambda v: 60 + v * 65
    b = [line(30, 50, 450, 50), line(X(0), 38, X(0), 62, INK, 2), text(X(0), 82, '0')]
    for d in (1, 2, 3, 4, 5):
        b += [dot(X(d), 50), text(X(d), 82, str(d))]
    b += [text(472, 30, 'd (giây)', 'end', size=16), line(X(3), 26, X(3), 44, BLUE, 3), text(X(3), 18, 'trung bình 3', fill=BLUE, weight='bold')]
    svg(480, 90, ''.join(b), 'hieu-cap.svg')


def ty_le_gop():
    """Hình 6.7: f_gop = 0.14 nằm giữa 0.12 và 0.2."""
    X = lambda v: 40 + (v - 0.1) / 0.12 * 400
    b = [line(40, 50, 440, 50)]
    for v, nhan in ((0.12, 'máy B: 0.12'), (0.2, 'máy A: 0.2')):
        b += [line(X(v), 40, X(v), 60, INK, 2), text(X(v), 82, nhan)]
    b += [dot(X(0.14), 50, BLUE, 7), text(X(0.14), 26, 'gộp: 0.14', fill=BLUE, weight='bold')]
    svg(480, 90, ''.join(b), 'ty-le-gop.svg')


def ktc_hieu():
    """Hình 6.8: khoảng 95% hai phía quanh hiệu 2."""
    X = lambda v: 60 + v * 90
    b = [line(30, 44, 450, 44, INK, 1), line(X(0), 44, X(0), 66, INK, 2), text(X(0), 82, '0'),
         line(X(0.04), 44, X(3.96), 44, BLUE, 5), dot(X(2), 44, INK, 6), text(X(2), 82, '2'),
         line(X(0.04), 32, X(0.04), 56, BLUE, 3), text(X(0.04) + 4, 24, '0.04', 'start'),
         line(X(3.96), 32, X(3.96), 56, BLUE, 3), text(X(3.96), 24, '3.96')]
    svg(480, 90, ''.join(b), 'ktc-hieu.svg')


def ktc_cap():
    """Hình 6.10: khoảng 95% cho mức giảm trung bình, tâm 3 giây."""
    X = lambda v: 60 + v * 75
    a, c = 3 - 2.78 * math.sqrt(0.5), 3 + 2.78 * math.sqrt(0.5)
    b = [line(30, 44, 450, 44, INK, 1), line(X(0), 36, X(0), 58, INK, 2), text(X(0), 82, '0'),
         line(X(a), 44, X(c), 44, BLUE, 5), dot(X(3), 44, INK, 6), text(X(3), 82, '3'),
         line(X(a), 32, X(a), 56, BLUE, 3), text(X(a), 24, f'{a:.4f}'),
         line(X(c), 32, X(c), 56, BLUE, 3), text(X(c), 24, f'{c:.4f}'), text(472, 82, 'giây', 'end', size=16)]
    svg(480, 90, ''.join(b), 'ktc-cap.svg')


def ktc_mot_phia():
    """Hình 6.9: hai khoảng một phía 95%."""
    X = lambda v: 200 + v * 62
    b = [line(X(0), 12, X(0), 92, INK, 1.5, '5 4'), text(X(0), 112, '0'),
         line(X(2), 12, X(2), 92, INK, 1, '2 3'), text(X(2), 112, '2')]
    b += [text(8, 38, 'ít nhất', 'start'), line(X(0.36), 32, X(3.9), 32, BLUE, 5), line(X(0.36), 22, X(0.36), 42, BLUE, 3),
          text(X(0.36) + 6, 22, '0.36', 'start', size=16), text(X(3.9) + 6, 38, '+∞', 'start', size=16)]
    b += [text(8, 78, 'nhiều nhất', 'start'), line(X(-0.7), 72, X(3.64), 72, BLUE, 5), line(X(3.64), 62, X(3.64), 82, BLUE, 3),
          text(X(3.64), 62, '3.64', size=16), text(X(-0.7) - 4, 78, '−∞', 'end', size=16)]
    svg(480, 120, ''.join(b), 'ktc-mot-phia.svg')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    gia_thuyet(); doc_lap_cap(); sai_so_hieu(); nguong_hieu(); phuong_sai_gop(); hieu_cap(); ty_le_gop(); ktc_hieu()
    ktc_mot_phia(); ktc_cap()
