"""Vẽ các hình SVG của chương 1 vào ../hinh/ (chạy: python3 content/c1/tinh/ve_hinh.py).
Số trên hình lấy đúng từ ví dụ trong thẻ (xem the.yaml). Màu chỉ dùng currentColor và các màu trong BANG_TOI."""
from math import comb
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'hinh'
INK, BLUE, YEL, GREY, XANH = 'currentColor', '#1d4ed8', '#fde68a', '#e2e8f0', '#dbeafe'
W = 480


def svg(h, body, name):
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" font-family="sans-serif" font-size="17">{body}</svg>\n', encoding='utf-8')


def tx(x, y, s, a='middle', fill=INK, size=None, bold=False):
    e = (f' font-size="{size}"' if size else '') + (' font-weight="bold"' if bold else '')
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" fill="{fill}"{e}>{s}</text>'


def rc(x, y, w, h, fill='none', stroke=INK, sw=1.2):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def ln(x1, y1, x2, y2, w=1.5, dash=None, stroke=INK):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"{d}/>'


def cham(x, y, r, fill):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>'


def hang(y, tap, nhan, mau, h=30, dam=()):
    """Một hàng sáu mặt xúc xắc, tô các mặt thuộc tập."""
    b = [tx(40, y + h / 2 + 6, nhan, bold=True)]
    for i in range(1, 7):
        x = 80 + (i - 1) * 60
        b += [rc(x, y, 54, h, mau if i in tap else 'none', sw=4 if i in dam else 1.2), tx(x + 27, y + h / 2 + 6, str(i))]
    return ''.join(b)


def bien_co():
    svg(70, hang(10, {3, 6}, 'D', YEL, 44), 'bien-co.svg')


def quan_he():
    svg(122, hang(4, {2, 4, 6}, 'B', YEL) + hang(46, {1, 3, 5}, 'C', XANH) + hang(88, {3, 6}, 'D', GREY), 'quan-he.svg')


def he_day_du():
    b = hang(4, {1, 3, 5}, 'C', XANH, 26, {3}) + hang(36, {2}, 'A₂', YEL, 26) + hang(68, {4}, 'A₄', YEL, 26) + hang(100, {3, 6}, 'D', GREY, 26, {3})
    svg(130, b, 'he-day-du.svg')


def luoi_tong_7():
    b, x0, y0, cw, ch = [], 110, 26, 46, 24
    b += [tx(x0 + 3 * cw, 16, 'con thứ hai', size=15), tx(40, y0 + 3 * ch - 4, 'con thứ', size=15), tx(40, y0 + 3 * ch + 16, 'nhất', size=15)]
    for r in range(1, 7):
        b.append(tx(x0 - 14, y0 + (r - 1) * ch + 17, str(r), size=15))
        for k in range(1, 7):
            x, y = x0 + (k - 1) * cw, y0 + (r - 1) * ch
            b += [rc(x, y, cw, ch, YEL if r + k == 7 else 'none'), tx(x + cw / 2, y + 17, f'{r}-{k}', size=15)]
    svg(y0 + 6 * ch + 4, ''.join(b), 'hai-xuc-xac.svg')


def tong_khong_deu():
    """Số cặp cho mỗi tổng 2..12."""
    b, yb = [], 108
    for i, s in enumerate(range(2, 13)):
        dem = 6 - abs(s - 7)
        x = 24 + i * 40
        b += [rc(x, yb - dem * 13, 32, dem * 13, YEL if s == 7 else XANH), tx(x + 16, yb - dem * 13 - 4, str(dem), size=15), tx(x + 16, yb + 18, str(s), size=15)]
    b.append(ln(16, yb, 464, yb))
    b.append(tx(240, 146, 'tổng số chấm (trên mỗi cột: số cặp)', size=15))
    svg(152, ''.join(b), 'tong-khong-deu.svg')


def lo_hang():
    """10 sản phẩm, 3 phế phẩm."""
    b = []
    for i in range(10):
        x = 40 + i * 44
        b += [cham(x, 24, 18, YEL if i < 3 else XANH), tx(x, 30, 'P' if i < 3 else 'T', size=15)]
    b.append(tx(240, 66, 'P: phế phẩm (3 cái)   T: chính phẩm (7 cái)', size=15))
    svg(74, ''.join(b), 'lo-hang.svg')


def tan_suat():
    """Số liệu slide ch.1 tr.29."""
    d = [('Buffon', 4040, 2048), ('Kerrich', 10000, 5067), ('Pearson 1', 12000, 6019), ('Pearson 2', 24000, 12012)]
    yb = 108
    Y = lambda f: yb - (f - 0.49) / 0.02 * 86
    b = [ln(60, yb, 464, yb), ln(60, Y(0.5), 464, Y(0.5), 1.5, '6 4', BLUE), tx(34, Y(0.5) + 6, '0.5', fill=BLUE)]
    for i, (ten, n, k) in enumerate(d):
        x = 110 + i * 102
        f = k / n
        b += [cham(x, Y(f), 6, YEL), tx(x, Y(f) - 10, f'{f:.4f}', size=15), tx(x, yb + 18, f'n={n}', size=14), tx(x, yb + 36, ten, size=14)]
    svg(150, ''.join(b), 'tan-suat.svg')


def hinh_hoc():
    """Miền x + y <= 4 trong hình vuông 10 x 10."""
    x0, y0, s = 170, 10, 14
    X, Y = lambda v: x0 + v * s, lambda v: y0 + (10 - v) * s
    b = [f'<polygon points="{X(0)},{Y(0)} {X(4)},{Y(0)} {X(0)},{Y(4)}" fill="{YEL}" stroke="{INK}" stroke-width="1.2"/>',
         rc(x0, y0, 10 * s, 10 * s), tx(X(0) - 8, Y(4) + 6, '4', 'end'), tx(X(0) - 8, Y(10) + 12, '10', 'end'),
         tx(X(4), Y(0) + 18, '4'), tx(X(10), Y(0) + 18, '10'), tx(X(0), Y(0) + 18, '0'), tx(X(7), Y(7), 'Ω'), tx(X(10) + 16, Y(5), 'x + y ≤ 4: vùng vàng', 'start', size=15)]
    svg(176, ''.join(b), 'hinh-hoc.svg')


def venn(ten, a, ab, bb, ngoai):
    """Lớp 40 em: 15 chỉ A, 7 cả hai, 11 chỉ B, 7 không. Tham số là màu từng vùng."""
    # Hai hình tròn bán kính 56, tâm (200, 76) và (280, 76); giao điểm tại x = 240.
    dy = (56 ** 2 - 40 ** 2) ** 0.5
    y1, y2 = 76 - dy, 76 + dy

    def p(d, mau):
        return f'<path d="{d}" fill="{mau}" stroke="{INK}" stroke-width="1.5"/>'
    b = [rc(60, 6, 360, 140, ngoai),
         p(f'M240 {y1:.1f} A56 56 0 1 0 240 {y2:.1f} A56 56 0 0 1 240 {y1:.1f} Z', a),
         p(f'M240 {y1:.1f} A56 56 0 1 1 240 {y2:.1f} A56 56 0 0 0 240 {y1:.1f} Z', bb),
         p(f'M240 {y1:.1f} A56 56 0 0 1 240 {y2:.1f} A56 56 0 0 1 240 {y1:.1f} Z', ab),
         tx(180, 82, '15'), tx(240, 82, '7', bold=True), tx(300, 82, '11'), tx(402, 136, '7'),
         tx(100, 30, 'A: bóng đá', size=15), tx(382, 30, 'B: bơi', size=15)]
    # Chữ nằm trên vùng tô vàng bằng <path>: build chỉ tự đổi màu chữ trên rect, circle, polygon,
    # nên vẽ thêm nền tròn nhỏ cùng màu dưới số.
    for x, mau in ((180, a), (240, ab), (300, bb)):
        if mau != 'none' and (mau == YEL or ngoai == YEL):
            b.insert(-6, f'<circle cx="{x}" cy="76" r="13" fill="{mau}"/>')
    if ngoai == YEL:
        b.insert(-6, f'<circle cx="402" cy="130" r="14" fill="{YEL}"/>')
    svg(152, ''.join(b), ten)


def cay(goc, nhanh, ten_file):
    """Cây hai tầng: nhanh = [(nhãn nhánh 1, xs1, [(nhãn nhánh 2, xs2, kết quả)...]), ...]."""
    b, hangs, ycur = [], [], 20
    for _, _, con in nhanh:
        ys = [ycur + 34 * i for i in range(len(con))]
        ycur += 34 * len(con)
        hangs.append((sum(ys) / len(ys), ys))
    goc_y = sum(y1 for y1, _ in hangs) / len(hangs)
    for (lab, p, con), (y1, ys) in zip(nhanh, hangs):
        yl = goc_y + (y1 - goc_y) * (150 - 60) / 130
        b += [ln(60, goc_y, 190, y1), tx(146, yl - 7 if y1 <= goc_y else yl + 18, p, size=15), rc(190, y1 - 14, 60, 28), tx(220, y1 + 6, lab)]
        for (l2, p2, kq), y in zip(con, ys):
            giua = (y1 + y) / 2
            b += [ln(250, y1, 300, y), tx(275, giua - 5 if y <= y1 else giua + 15, p2, size=14), tx(308, y + 5, f'{l2}: {kq}', 'start', size=15)]
    b.append(tx(12, goc_y + 6, goc, 'start', size=15))
    svg(ycur - 34 + 40, ''.join(b), ten_file)


def cac_cay():
    cay('Hộp', [('Đ₁', '5/10', [('Đ₂', '4/9', '5/10·4/9 = 2/9'), ('V₂', '5/9', '5/10·5/9 = 5/18')]),
                ('V₁', '5/10', [('Đ₂', '5/9', '5/10·5/9 = 5/18'), ('V₂', '4/9', '5/10·4/9 = 2/9')])], 'cay-nhan.svg')
    cay('Hộp', [('Đ₁', '5/10', [('Đ₂', '5/10', '0.25'), ('V₂', '5/10', '0.25')]),
                ('V₁', '5/10', [('Đ₂', '5/10', '0.25'), ('V₂', '5/10', '0.25')])], 'cay-hoan-lai.svg')
    cay('Kho', [('H₁', '0.45', [('F', '0.01', '0.0045')]), ('H₂', '0.35', [('F', '0.02', '0.007')]),
                ('H₃', '0.20', [('F', '0.04', '0.008')])], 'cay-toan-phan.svg')


def hai_may():
    """Ô vuông chia theo máy 1 (ngang: 0.9 tốt, 0.1 hỏng) và máy 2 (dọc: 0.7 tốt, 0.3 hỏng)."""
    x0, y0, w, h = 120, 24, 300, 110
    xm, ym = x0 + 0.8 * w, y0 + 0.65 * h  # bề rộng phần hỏng được nới ra cho đủ chỗ ghi số
    b = [rc(x0, y0, xm - x0, ym - y0, XANH), rc(xm, y0, x0 + w - xm, ym - y0, XANH), rc(x0, ym, xm - x0, y0 + h - ym, XANH),
         rc(xm, ym, x0 + w - xm, y0 + h - ym, YEL), tx((xm + x0 + w) / 2, ym + 25, '0.03'),
         tx((x0 + xm) / 2, 16, 'máy 1 tốt 0.9', size=15), tx((xm + x0 + w) / 2, 16, 'hỏng 0.1', size=15),
         tx(x0 - 8, (y0 + ym) / 2 + 6, 'máy 2 tốt 0.7', 'end', size=15), tx(x0 - 8, (ym + y0 + h) / 2 + 6, 'hỏng 0.3', 'end', size=15),
         tx((x0 + xm) / 2, (y0 + ym) / 2 + 6, 'ít nhất một cái tốt')]
    svg(140, ''.join(b), 'hai-may.svg')


def xung_khac_doc_lap():
    x, w, h = 232, 240, 80  # hình vuông xác suất: A chiếm 0.3 bề ngang, B chiếm 0.4 bề cao
    b = [cham(52, 50, 36, YEL), cham(150, 50, 40, XANH), tx(52, 56, 'A'), tx(150, 56, 'B'), tx(100, 110, 'xung khắc: P(AB) = 0', size=15),
         rc(x, 6, w, h), rc(x, 6, w * 0.3, h, YEL), rc(x, 6, w, h * 0.4, XANH), rc(x, 6, w * 0.3, h * 0.4, GREY),
         tx(x + 36, 27, 'AB = 0.12', size=14), tx(x + 36, 66, 'A'), tx(x + 156, 30, 'B'), tx(x + w / 2, 110, 'độc lập: P(AB) = 0.12', size=15)]
    svg(116, ''.join(b), 'xung-khac.svg')


def day_bernoulli():
    b = []
    for i, c in enumerate('SSNNNN'):
        x = 96 + i * 50
        b += [rc(x, 6, 44, 36, YEL if c == 'S' else 'none'), tx(x + 22, 30, c), tx(x + 22, 62, '0.3' if c == 'S' else '0.7')]
    b.append(tx(240, 90, 'S: sấp   N: ngửa', size=15))
    svg(98, ''.join(b), 'day-bernoulli.svg')


def cot_bernoulli(ten, vang):
    n, p, yb = 6, 0.3, 122
    v = [comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
    b = [ln(20, yb, 460, yb)]
    for k, pk in enumerate(v):
        x = 32 + k * 62
        h = pk / max(v) * 98
        b += [rc(x, yb - h, 44, h, YEL if k in vang else XANH), tx(x + 22, yb - h - 5, f'{pk:.4f}', size=14), tx(x + 22, yb + 20, f'k={k}', size=15)]
    svg(148, ''.join(b), ten)


def thanh(x, y, phan):
    """Thanh ngang chia phần: [(bề rộng, màu, chữ)]."""
    b = []
    for w, mau, chu in phan:
        b += [rc(x, y, w, 34, mau), tx(x + w / 2, y + 23, chu, size=15)]
        x += w
    return ''.join(b)


def bayes():
    w = 440
    a = w * 50 / 448
    b = [tx(20, 18, '448 người dương tính', 'start'), thanh(20, 26, [(a, YEL, '50'), (w - a, XANH, '398 người khỏe')]),
         tx(20, 80, '50 người bệnh', 'start', size=15)]
    svg(86, ''.join(b), 'bayes.svg')


def bayes_hai_lan():
    w, a, k = 440, 0.005, 0.995 * 0.0016
    wa = w * a / (a + k)
    b = [tx(20, 18, 'Dương tính cả hai lần', 'start'), thanh(20, 26, [(wa, YEL, '50 người bệnh'), (w - wa, XANH, '15.92 khỏe')])]
    svg(66, ''.join(b), 'bayes-hai-lan.svg')


def hai_chieu():
    a = 440 * 50 / 448
    b = [tx(20, 18, 'Nhóm bệnh: 50 người, cả 50 dương tính', 'start', size=15), thanh(20, 26, [(a, YEL, '50')]),
         tx(20, 88, 'Nhóm dương tính: 448 người, 50 người bệnh', 'start', size=15), thanh(20, 96, [(a, YEL, '50'), (440 - a, XANH, '398 người khỏe')])]
    svg(136, ''.join(b), 'hai-chieu.svg')


for f in (bien_co, quan_he, he_day_du, luoi_tong_7, tong_khong_deu, lo_hang, tan_suat, hinh_hoc, cac_cay, hai_may,
          xung_khac_doc_lap, day_bernoulli, bayes, bayes_hai_lan, hai_chieu):
    f()
venn('venn.svg', YEL, GREY, XANH, 'none')
venn('venn-khong.svg', GREY, GREY, GREY, YEL)
venn('venn-dung-mot.svg', YEL, 'none', YEL, 'none')
cot_bernoulli('bernoulli-it-nhat.svg', {1, 2, 3, 4, 5, 6})
cot_bernoulli('bernoulli.svg', {2})
