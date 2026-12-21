"""Vẽ các hình SVG của chương 6 vào ../hinh/ (chạy: python3 content/c6/tinh/ve_hinh.py).
Số trên hình lấy đúng từ ví dụ trong thẻ (xem the.yaml). Màu chỉ dùng currentColor và các màu trong BANG_TOI."""
from pathlib import Path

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
    """Hình 6.1: ba cách đặt H1 trên trục hiệu mu1 - mu2."""
    x0, x1, mid = 160, 420, 290
    b = [text(8, 22, 'Trục hiệu μ₁ − μ₂', 'start', size=16)]
    hang = [('H₁: μ₁ ≠ μ₂', [(x0, mid), (mid, x1)]), ('H₁: μ₁ &gt; μ₂', [(mid, x1)]), ('H₁: μ₁ &lt; μ₂', [(x0, mid)])]
    for i, (nhan, vung) in enumerate(hang):
        y = 50 + i * 50
        b.append(text(8, y + 6, nhan, 'start'))
        b.append(rect(x0, y - 10, x1 - x0, 20, GREY))
        b += [rect(a, y - 10, c - a, 20, YEL) for a, c in vung]
        b.append(line(mid, y - 16, mid, y + 16, INK, 2))
    b.append(text(mid, 188, '0'))
    svg(440, 200, STYLE_VANG + ''.join(b), 'gia-thuyet.svg')


def doc_lap_cap():
    """Hình 6.2: theo cặp (nối từng người) và độc lập (hai nhóm rời)."""
    b = [text(110, 24, 'Theo cặp', weight='bold'), text(345, 24, 'Độc lập', weight='bold')]
    ys = [52, 78, 104, 130, 156]
    for y in ys:
        b += [line(60, y, 160, y, INK, 1.5), dot(60, y), dot(160, y)]
    b += [text(60, 182, 'trước', size=16), text(160, 182, 'sau', size=16)]
    for y in ys:
        b += [dot(295, y), dot(395, y, INK)]
    b += [text(295, 182, 'ca sáng', size=16), text(395, 182, 'ca chiều', size=16), line(228, 14, 228, 190, INK, 1, '4 4')]
    svg(460, 196, ''.join(b), 'doc-lap-cap.svg')


def sai_so_hieu():
    """Hình 6.3: phương sai 0.64 + 0.36 = 1."""
    x0, w = 60, 360
    b = [text(8, 24, 'Phương sai cộng lại', 'start', size=16),
         rect(x0, 36, w * 0.64, 36, YEL, INK), rect(x0 + w * 0.64, 36, w * 0.36, 36, SKY, INK),
         text(x0 + w * 0.32, 60, '0.64').replace('<text ', '<text class="tren-vang" '), text(x0 + w * 0.82, 60, '0.36'),
         text(x0 + w * 0.32, 94, 'của x̄₁', size=16), text(x0 + w * 0.82, 94, 'của x̄₂', size=16),
         text(x0 + w / 2, 128, 'tổng 1, lấy căn: sai số chuẩn = 1', fill=BLUE, weight='bold')]
    svg(480, 140, STYLE_VANG + ''.join(b), 'sai-so-hieu.svg')


def phuong_sai_gop():
    """Hình 6.4: s_p^2 = 12.0625 nằm giữa 9 và 16."""
    X = lambda v: 40 + (v - 8) / 9 * 400
    b = [line(40, 80, 440, 80)]
    for v, nhan in ((9, 's₁² = 9'), (16, 's₂² = 16')):
        b += [line(X(v), 70, X(v), 90, INK, 2), text(X(v), 112, nhan)]
    b += [dot(X(12.0625), 80, BLUE, 7), text(X(12.0625), 56, 's<tspan font-size="13" dy="4">p</tspan><tspan dy="-4">² = 12.0625</tspan>', fill=BLUE, weight='bold'),
          line(X(12.5), 72, X(12.5), 88, INK, 1.5, '3 3'), text(X(12.5) + 4, 112, '12.5', 'start', size=16),
          text(40, 144, 'mẫu 1 có 10 quan sát, mẫu 2 có 8', 'start', size=16)]
    svg(480, 156, ''.join(b), 'phuong-sai-gop.svg')


def hieu_cap():
    """Hình 6.5: năm hiệu 3, 4, 1, 5, 2 trên một trục, trung bình 3."""
    X = lambda v: 60 + v * 65
    b = [line(30, 90, 450, 90), line(X(0), 76, X(0), 104, INK, 2), text(X(0), 126, '0')]
    for d in (1, 2, 3, 4, 5):
        b += [dot(X(d), 90), text(X(d), 126, str(d))]
    b += [line(X(3), 50, X(3), 82, BLUE, 3), text(X(3), 40, 'trung bình 3', fill=BLUE, weight='bold'),
          text(30, 156, 'mỗi chấm: hiệu trước − sau của một người (giây)', 'start', size=16)]
    svg(480, 168, ''.join(b), 'hieu-cap.svg')


def ty_le_gop():
    """Hình 6.6: f_gop = 0.14 nằm giữa 0.12 và 0.2."""
    X = lambda v: 40 + (v - 0.1) / 0.12 * 400
    b = [line(40, 80, 440, 80)]
    for v, nhan in ((0.12, 'f₂ = 0.12'), (0.2, 'f₁ = 0.2')):
        b += [line(X(v), 70, X(v), 90, INK, 2), text(X(v), 112, nhan)]
    b += [dot(X(0.14), 80, BLUE, 7), text(X(0.14), 56, 'f̄ = 0.14', fill=BLUE, weight='bold'),
          text(40, 144, 'máy 1: 100 sản phẩm, máy 2: 300 sản phẩm', 'start', size=16)]
    svg(480, 156, ''.join(b), 'ty-le-gop.svg')


def ktc_hieu():
    """Hình 6.7: ba khoảng 95% quanh hiệu 2."""
    X = lambda v: 150 + (v + 1) * 60
    b = [line(X(0), 20, X(0), 180, INK, 1.5, '5 4'), text(X(0), 200, '0'),
         line(X(2), 20, X(2), 180, INK, 1, '2 3'), text(X(2), 200, '2')]
    hang = [('hai phía', 0.04, 3.96, '0.04', '3.96'), ('chặn dưới', 0.36, 3.95, '0.36', None), ('chặn trên', -1, 3.64, None, '3.64')]
    for i, (ten, a, c, na, nc) in enumerate(hang):
        y = 50 + i * 50
        b += [text(8, y + 6, ten, 'start'), line(X(a), y, X(c), y, BLUE, 4), dot(X(2), y)]
        if na:
            b += [line(X(a), y - 8, X(a), y + 8, BLUE, 3), text(X(a) + 4, y - 10, na, 'start', size=16)]
        else:
            b.append(text(X(a) - 6, y + 6, '−∞', 'end', size=16))
        if nc:
            b += [line(X(c), y - 8, X(c), y + 8, BLUE, 3), text(X(c), y - 10, nc, size=16)]
        else:
            b.append(text(X(c) + 6, y + 6, '+∞', 'start', size=16))
    svg(480, 210, ''.join(b), 'ktc-hieu.svg')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    gia_thuyet(); doc_lap_cap(); sai_so_hieu(); phuong_sai_gop(); hieu_cap(); ty_le_gop(); ktc_hieu()
