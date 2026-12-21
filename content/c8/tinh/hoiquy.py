"""Phần dùng chung của các script tính số chương 8 (hồi quy tuyến tính đơn).

Một biến thể cho số liệu theo một trong ba cách:
  x, y (thêm f nếu là bảng tần số) : chuỗi số liệu thô "a; b; c"
  n, sx, sy, sx2, sy2, sxy         : các tổng
  n, xb, yb, sxh, syh, r           : trung bình, độ lệch chuẩn CHƯA hiệu chỉnh (chia n), hệ số tương quan
`bang(bt)` in số liệu của đề từ chính các số đó, nên số trên đề luôn khớp số đem tính.
"""
from math import sqrt

from bang import F, lam_tron, phi, t, t_bang, z  # noqa: F401  (tools/tinh/bang.py)


def so(v):
    s = f'{lam_tron(v):.4f}'.rstrip('0').rstrip('.')
    return '0' if s in ('', '-0') else s


def tach(s):
    return [float(v) for v in str(s).split(';')]


def q_t(alpha, nu):
    """t_α(ν) làm tròn 2 chữ số. Chặn giá trị bảng có chữ số thập phân thứ ba là 5 (dễ làm tròn hai cách)."""
    goc = str(t_bang(alpha, nu))
    if goc.split('.')[1][2:3] == '5':
        raise ValueError(f't_{alpha}({nu}) = {goc}: chọn bậc tự do khác')
    return t(alpha, nu)


class HoiQuy:
    def __init__(self, bt):
        if 'x' in bt:
            xs, ys = tach(bt['x']), tach(bt['y'])
            fs = tach(bt['f']) if 'f' in bt else [1] * len(xs)
            n = sum(fs)
            sx = sum(f * a for f, a in zip(fs, xs))
            sy = sum(f * b for f, b in zip(fs, ys))
            sx2 = sum(f * a * a for f, a in zip(fs, xs))
            sy2 = sum(f * b * b for f, b in zip(fs, ys))
            sxy = sum(f * a * b for f, a, b in zip(fs, xs, ys))
        elif 'sx' in bt:
            n, sx, sy, sx2, sy2, sxy = (bt[k] for k in ('n', 'sx', 'sy', 'sx2', 'sy2', 'sxy'))
        else:
            n, xb, yb, sxh, syh, r = (bt[k] for k in ('n', 'xb', 'yb', 'sxh', 'syh', 'r'))
            sx, sy = n * xb, n * yb
            sx2, sy2 = n * (sxh * sxh + xb * xb), n * (syh * syh + yb * yb)
            sxy = n * (r * sxh * syh + xb * yb)
        self.n = int(n)
        self.sx, self.sy, self.sx2, self.sy2, self.sxy = sx, sy, sx2, sy2, sxy
        self.xb, self.yb = sx / n, sy / n
        self.Sxx = sx2 - sx * sx / n
        self.Syy = sy2 - sy * sy / n
        self.Sxy = sxy - sx * sy / n
        self.b1 = self.Sxy / self.Sxx
        self.b0 = self.yb - self.b1 * self.xb
        self.sst = self.Syy
        self.ssr = self.b1 * self.Sxy
        self.sse = self.sst - self.ssr
        self.r = self.Sxy / sqrt(self.Sxx * self.Syy)
        self.r2 = self.ssr / self.sst
        self.nu = self.n - 2
        self.mse = self.sse / self.nu
        self.sig = sqrt(self.mse)
        self.se1 = self.sig / sqrt(self.Sxx)
        self.se0 = self.sig * sqrt(sx2 / n / self.Sxx)
        self.f = self.ssr / self.mse


def bang(bt):
    if 'f' in bt:
        xs, ys, fs = tach(bt['x']), tach(bt['y']), tach(bt['f'])
        cx, cy = sorted(set(xs)), sorted(set(ys))
        o = {(a, b): f for a, b, f in zip(xs, ys, fs)}
        dong = ['| $x$ \\ $y$ | ' + ' | '.join(map(so, cy)) + ' |', '|---' * (len(cy) + 1) + '|']
        dong += [f'| {so(a)} | ' + ' | '.join(so(o[a, b]) if (a, b) in o else '' for b in cy) + ' |' for a in cx]
        return '\n'.join(dong)
    if 'x' in bt:
        xs, ys = tach(bt['x']), tach(bt['y'])
        dong = ['| $x$ | ' + ' | '.join(map(so, xs)) + ' |', '|---' * (len(xs) + 1) + '|',
                '| $y$ | ' + ' | '.join(map(so, ys)) + ' |']
        return '\n'.join(dong)
    if 'sx' in bt:
        return (f'$$n = {bt["n"]},\\quad \\sum x_i = {so(bt["sx"])},\\quad \\sum y_i = {so(bt["sy"])},$$\n'
                f'$$\\sum x_i^2 = {so(bt["sx2"])},\\quad \\sum y_i^2 = {so(bt["sy2"])},\\quad '
                f'\\sum x_i y_i = {so(bt["sxy"])}.$$')
    return (f'Cỡ mẫu $n = {bt["n"]}$. Trung bình mẫu: $\\bar x = {so(bt["xb"])}$, $\\bar y = {so(bt["yb"])}$. '
            f'Độ lệch chuẩn mẫu chưa hiệu chỉnh (chia $n$): $\\hat s_x = {so(bt["sxh"])}$, '
            f'$\\hat s_y = {so(bt["syh"])}$. Hệ số tương quan mẫu $r = {so(bt["r"])}$.')


def tg(h):
    """Số trung gian ghi trong lời giải."""
    return {'sxx': lam_tron(h.Sxx), 'sxy_c': lam_tron(h.Sxy), 'syy': lam_tron(h.Syy)}


def khoang(tam, e):
    return f'[{so(tam - e)}; {so(tam + e)}]'


def muc_tuong_quan(r):
    a = abs(r)
    if a <= 0.3:
        return 'rất yếu hoặc không có'
    if a <= 0.5:
        return 'yếu'
    if a <= 0.8:
        return 'trung bình'
    return 'mạnh'
