"""Phần dùng chung của các bài gộp hồi quy tuyến tính đơn.

Một biến thể cho số liệu theo một trong các cách:
  x, y                        : số liệu thô "a; b; c"
  n, sx, sy, sx2, sy2, sxy    : các tổng
  n, xb, yb, sxh, syh, r      : trung bình, độ lệch chuẩn CHƯA hiệu chỉnh (chia n), hệ số tương quan
  n, r2, sse, chieu           : hệ số xác định, SSE và chiều của quan hệ (không cho số liệu gốc)

Mỗi hàm trong VIEC trả về đáp án đúng (khóa <tên>) và giá trị của từng lỗi (khóa <tên>_<lỗi>).
"""
from math import sqrt

from bang import F, lam_tron, phi, t, t_bang


def so(v):
    s = f'{lam_tron(v):.4f}'.rstrip('0').rstrip('.')
    return '0' if s in ('', '-0') else s


def tach(s):
    return [float(v) for v in str(s).split(';')]


def q_t(alpha, nu):
    """t_α(ν) làm tròn 2 chữ số; chặn giá trị bảng có chữ số thập phân thứ ba là 5 (dễ làm tròn hai cách)."""
    goc = str(t_bang(alpha, nu))
    if goc.split('.')[1][2:3] == '5':
        raise ValueError(f't_{alpha}({nu}) = {goc}: chọn bậc tự do khác')
    return t(alpha, nu)


def kl(bac_bo):
    return 'bác bỏ $H_0$' if bac_bo else 'chưa bác bỏ $H_0$'


def khoang(tam, e):
    return f'({so(tam - e)}; {so(tam + e)})'


class HoiQuy:
    def __init__(self, bt):
        self.bt = bt
        if 'r2' in bt:
            self.n, self.r2, self.sse = bt['n'], bt['r2'], bt['sse']
            self.sst = self.sse / (1 - self.r2)
            self.ssr = self.sst - self.sse
            self.r = sqrt(self.r2) * (1 if bt['chieu'] > 0 else -1)
        else:
            if 'x' in bt:
                xs, ys = tach(bt['x']), tach(bt['y'])
                assert len(xs) == len(ys)
                n = len(xs)
                sx, sy = sum(xs), sum(ys)
                sx2 = sum(a * a for a in xs)
                sy2 = sum(b * b for b in ys)
                sxy = sum(a * b for a, b in zip(xs, ys))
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
        self.f = self.ssr / self.mse
        if hasattr(self, 'Sxx'):
            self.se1 = self.sig / sqrt(self.Sxx)
            self.se0 = self.sig * sqrt(self.sx2 / self.n / self.Sxx)

    def nen(self):
        """Các số trung gian ghi trong lời giải."""
        out = {'nu': self.nu, 'sse': lam_tron(self.sse), 'mse': lam_tron(self.mse), 'sig': lam_tron(self.sig)}
        if hasattr(self, 'Sxx'):
            out.update({'sxx': lam_tron(self.Sxx), 'syy': lam_tron(self.Syy), 'sxy_c': lam_tron(self.Sxy),
                        'xtb': lam_tron(self.xb), 'ytb': lam_tron(self.yb), 'b1c': lam_tron(self.b1),
                        'b0c': lam_tron(self.b0), 'se1': lam_tron(self.se1), 'se0': lam_tron(self.se0),
                        'ssr': lam_tron(self.ssr)})
        return out


def bang(bt):
    if 'r2' in bt:
        return ''
    if 'x' in bt:
        xs, ys = tach(bt['x']), tach(bt['y'])
        return '\n'.join(['| $x$ | ' + ' | '.join(map(so, xs)) + ' |', '|---' * (len(xs) + 1) + '|',
                          '| $y$ | ' + ' | '.join(map(so, ys)) + ' |'])
    if 'sx' in bt:
        return (f'$$n = {bt["n"]},\\quad \\sum x_i = {so(bt["sx"])},\\quad \\sum y_i = {so(bt["sy"])},$$\n'
                f'$$\\sum x_i^2 = {so(bt["sx2"])},\\quad \\sum y_i^2 = {so(bt["sy2"])},\\quad '
                f'\\sum x_i y_i = {so(bt["sxy"])}.$$')
    return (f'Cỡ mẫu $n = {bt["n"]}$. Trung bình mẫu: $\\bar x = {so(bt["xb"])}$, $\\bar y = {so(bt["yb"])}$. '
            f'Độ lệch chuẩn mẫu chưa hiệu chỉnh (chia $n$): $\\hat s_x = {so(bt["sxh"])}$, '
            f'$\\hat s_y = {so(bt["syh"])}$. Hệ số tương quan mẫu $r = {so(bt["r"])}$.')


# ---------------------------------------------------------------- các câu

def v_b1(h):
    return {'b1': lam_tron(h.b1), 'b1_xy': lam_tron(h.Sxy / h.Syy), 'b1_goc': lam_tron(h.sxy / h.sx2), 'b1_r': lam_tron(h.r)}


def v_b0(h):
    b1g = h.sxy / h.sx2
    return {'b0': lam_tron(h.b0), 'b0_dau': lam_tron(h.yb + h.b1 * h.xb), 'b0_goc': lam_tron(h.yb - b1g * h.xb),
            'b0_nguoc': lam_tron(h.xb - h.b1 * h.yb)}


def v_sse(h):
    return {'sse_d': lam_tron(h.sse), 'sse_d_sst': lam_tron(h.sst), 'sse_d_ssr': lam_tron(h.ssr), 'sse_d_mse': lam_tron(h.mse),
            'sse_d_b1': lam_tron(h.sst - h.b1 * h.Sxx)}


def v_ssr(h):
    out = {'ssr_d': lam_tron(h.ssr), 'ssr_d_sst': lam_tron(h.sst), 'ssr_d_sse': lam_tron(h.sse)}
    if hasattr(h, 'Sxy'):
        out['ssr_d_sxy'] = lam_tron(h.Sxy)
        out['ssr_d_r'] = lam_tron(h.r * h.sst)
    else:
        out['ssr_d_tich'] = lam_tron(h.r2 * h.sse)
        out['ssr_d_r'] = lam_tron(abs(h.r) * h.sse / (1 - abs(h.r)))
    return out


def v_r2(h):
    return {'r2_d': lam_tron(h.r2), 'r2_d_r': lam_tron(h.r), 'r2_d_bu': lam_tron(1 - h.r2), 'r2_d_tl': lam_tron(h.ssr / h.sse)}


def v_sig(h):
    return {'sigd': lam_tron(h.sig), 'sigd_n1': lam_tron(sqrt(h.sse / (h.n - 1))), 'sigd_n': lam_tron(sqrt(h.sse / h.n)),
            'sigd_var': lam_tron(h.mse), 'sigd_sst': lam_tron(sqrt(h.sst / h.nu))}


def v_r(h):
    return {'rd': lam_tron(h.r), 'rd_dau': lam_tron(-h.r), 'rd_r2': lam_tron(h.r2), 'rd_bu': lam_tron((1 if h.r > 0 else -1) * sqrt(1 - h.r2))}


def v_ktc1(h):
    q = q_t(0.025, h.nu)
    return {
        'k1': khoang(h.b1, q * h.se1),
        'k1_1p': khoang(h.b1, q_t(0.05, h.nu) * h.se1),
        'k1_sxx': khoang(h.b1, q * h.sig / h.Sxx),
        'k1_var': khoang(h.b1, q * h.mse / sqrt(h.Sxx)),
        'k1_n': khoang(h.b1, q * h.sig / sqrt(h.n)),
        't': q, 'e1': lam_tron(q * h.se1),
    }


def v_ktc0(h, conf):
    a = round(1 - conf, 4)
    q, q1 = q_t(round(a / 2, 4), h.nu), q_t(a, h.nu)
    return {
        'k0': khoang(h.b0, q * h.se0),
        'k0_1p': khoang(h.b0, q1 * h.se0),
        'k0_tb2': khoang(h.b0, q * h.sig * sqrt(h.xb * h.xb / h.Sxx)),
        'k0_se1': khoang(h.b0, q * h.se1),
        'k0_n': khoang(h.b0, q * h.sig / sqrt(h.n)),
        't0': q, 'e0': lam_tron(q * h.se0), 'x2tb': lam_tron(h.sx2 / h.n),
    }


def v_du(h):
    x0, y0 = h.bt['x0'], h.bt['y0']
    yh = h.b0 + h.b1 * x0
    return {'du': lam_tron(y0 - yh), 'du_dau': lam_tron(yh - y0), 'du_tb': lam_tron(y0 - h.yb),
            'du_chan': lam_tron(y0 - h.b1 * x0), 'du_dd': lam_tron(yh), 'yh0': lam_tron(yh)}


def v_psx(h):
    """P(Y > c) tại x = x1, lấy các ước lượng làm giá trị thật; z làm tròn 2 chữ số rồi tra bảng."""
    x1, c = h.bt['x1'], h.bt['c']
    m = h.b0 + h.b1 * x1
    zz = lam_tron((c - m) / h.sig, 2)
    assert 0.2 < abs(zz) < 1.9, 'z cần vừa phải'
    z_var = lam_tron((c - m) / h.mse, 2)
    z_tb = lam_tron((c - h.yb) / h.sig, 2)
    assert abs(z_var) < 3.9 and abs(z_tb) < 3.9, 'ngoài bảng'
    return {'ps': lam_tron(1 - phi(zz)), 'ps_bu': lam_tron(phi(zz)), 'ps_var': lam_tron(1 - phi(z_var)),
            'ps_tb': lam_tron(1 - phi(z_tb)), 'ps_dx': lam_tron(abs(phi(zz) - 0.5)), 'm1': lam_tron(m), 'zz': zz, 'phz': phi(zz)}


def _pa_f(v, k, chu='F'):
    return f'${chu} \\approx {so(v)}$, {kl(k)}'


def v_fkl(h):
    ng = F(0.05, 1, h.nu)
    f1 = h.ssr / (h.sse / (h.n - 1))
    f2 = h.ssr / h.sse
    f3 = h.sst / h.mse
    bb = h.f > ng
    return {
        'fk': _pa_f(h.f, bb), 'fk_nguoc': _pa_f(h.f, not bb), 'fk_df': _pa_f(f1, f1 > ng), 'fk_ms': _pa_f(f2, f2 > ng),
        'fk_sst': _pa_f(f3, f3 > ng), 'f': lam_tron(h.f), 'ng': ng, 'dau': '>' if bb else '<', 'ketluan': kl(bb),
    }


def v_t1kl(h):
    q = q_t(0.025, h.nu)
    tq = h.b1 / h.se1
    bb = abs(tq) > q
    t2 = h.b1 / h.sig
    t3 = h.b1 / (h.mse / sqrt(h.Sxx))
    return {
        'tk': _pa_f(tq, bb, 'T'), 'tk_nguoc': _pa_f(tq, not bb, 'T'), 'tk_sxx': _pa_f(t2, abs(t2) > q, 'T'),
        'tk_var': _pa_f(t3, abs(t3) > q, 'T'), 'tk_n': _pa_f(h.b1 / (h.sig / sqrt(h.n)), abs(h.b1 / (h.sig / sqrt(h.n))) > q, 'T'),
        'tq': lam_tron(tq), 't': q, 'dau': '>' if bb else '<', 'ketluan': kl(bb),
    }


def v_t0kl(h):
    q = q_t(0.025, h.nu)
    tq = h.b0 / h.se0
    bb = abs(tq) > q
    t2 = h.b0 / h.se1
    t3 = h.b0 / (h.sig * sqrt(h.xb * h.xb / h.Sxx))
    t4 = h.b0 / (h.sig / sqrt(h.n))
    return {
        'tk': _pa_f(tq, bb, 'T'), 'tk_nguoc': _pa_f(tq, not bb, 'T'), 'tk_se1': _pa_f(t2, abs(t2) > q, 'T'),
        'tk_tb2': _pa_f(t3, abs(t3) > q, 'T'), 'tk_n': _pa_f(t4, abs(t4) > q, 'T'),
        'tq': lam_tron(tq), 't': q, 'dau': '>' if bb else '<', 'ketluan': kl(bb),
    }


VIEC = {
    'b1': v_b1, 'b0': v_b0, 'sse': v_sse, 'ssr': v_ssr, 'r2': v_r2, 'sig': v_sig, 'r': v_r, 'ktc1': v_ktc1,
    'ktc0': v_ktc0, 'du': v_du, 'psx': v_psx, 'fkl': v_fkl, 't1kl': v_t1kl, 't0kl': v_t0kl,
}


def tinh_bai(bt, viec):
    """viec: danh sách (tên việc, tham số, [khóa cần dùng]). Khóa trong h.nen() lấy được ở mọi việc."""
    h = HoiQuy(bt)
    out = {}
    if 'r2' not in bt:
        out['bang'] = bang(bt)
    for ten, args, khoa in viec:
        kq = {**h.nen(), **VIEC[ten](h, *args)}
        for k in khoa:
            assert k not in out or out[k] == kq[k], f'hai việc cho hai giá trị khác nhau ở khóa {k}'
            out[k] = kq[k]
    return out
