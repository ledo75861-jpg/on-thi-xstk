"""Phần dùng chung của các bài gộp ANOVA một nhân tố.

Một biến thể cho số liệu theo một trong các cách:
  d, ten            : số liệu thô, mỗi nhóm một chuỗi "a; b; c"
  n, xb, s          : cỡ mẫu, trung bình, độ lệch chuẩn đã hiệu chỉnh (chia n − 1)
  n, xb, sh         : cỡ mẫu, trung bình, độ lệch chuẩn CHƯA hiệu chỉnh (chia n)
  n, sx, sx2        : cỡ mẫu, tổng, tổng bình phương của từng nhóm
  n, xb, msb, ssw   : bảng ANOVA khuyết (chỉ cho MSB và SSW)
  n, xb, ssb, e12   : không cho SSW; cho khoảng tin cậy 95% của μ₁ − μ₂ (nửa độ dài e12)

Mỗi hàm trong VIEC trả về đáp án đúng (khóa <tên>) và giá trị của từng lỗi (khóa <tên>_<lỗi>).
"""
from math import sqrt

from bang import F, lam_tron, t, t_bang, z


def so(v):
    s = f'{lam_tron(v):.4f}'.rstrip('0').rstrip('.')
    return '0' if s in ('', '-0') else s


def tach(s):
    return [float(x) for x in str(s).split(';')]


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


class Anova:
    def __init__(self, bt):
        self.bt = bt
        self.s = None
        if 'd' in bt:
            g = []
            for d in map(tach, bt['d']):
                xb = sum(d) / len(d)
                g.append((len(d), xb, sum((x - xb) ** 2 for x in d)))
        elif 'sx' in bt:
            g = [(k, a / k, b - a * a / k) for k, a, b in zip(bt['n'], bt['sx'], bt['sx2'])]
        elif 'sh' in bt:
            g = [(k, x, k * s * s) for k, x, s in zip(bt['n'], bt['xb'], bt['sh'])]
        elif 's' in bt:
            g = [(k, x, (k - 1) * s * s) for k, x, s in zip(bt['n'], bt['xb'], bt['s'])]
        else:
            g = [(k, x, None) for k, x in zip(bt['n'], bt['xb'])]
        self.n = [a for a, _, _ in g]
        self.xb = [b for _, b, _ in g]
        self.ssj = [c for _, _, c in g]
        self.k = len(g)
        self.N = sum(self.n)
        self.d1 = self.k - 1
        self.d2 = self.N - self.k
        self.tb = sum(a * b for a, b in zip(self.n, self.xb)) / self.N
        if 'msb' in bt:
            self.msb, self.ssw = bt['msb'], bt['ssw']
            self.ssb = self.msb * self.d1
            self.msw = self.ssw / self.d2
        elif 'e12' in bt:
            self.ssb = bt['ssb']
            self.msb = self.ssb / self.d1
            self.msw = (bt['e12'] / q_t(0.025, self.d2)) ** 2 / (1 / self.n[0] + 1 / self.n[1])
            self.ssw = self.msw * self.d2
        else:
            self.ssb = sum(a * (b - self.tb) ** 2 for a, b in zip(self.n, self.xb))
            self.ssw = sum(self.ssj)
            self.msb = self.ssb / self.d1
            self.msw = self.ssw / self.d2
        self.sst = self.ssb + self.ssw
        self.f = self.msb / self.msw

    def sj(self, i):
        """Độ lệch chuẩn đã hiệu chỉnh của nhóm i."""
        return sqrt(self.ssj[i] / (self.n[i] - 1))

    def lsd(self, i, j, q=None, msw=None):
        q = q_t(0.025, self.d2) if q is None else q
        return q * sqrt((self.msw if msw is None else msw) * (1 / self.n[i] + 1 / self.n[j]))

    def hai_nhom(self, i, j):
        """(bậc tự do, phương sai gộp) khi chỉ gộp hai nhóm i, j (lỗi hay gặp)."""
        nu = self.n[i] + self.n[j] - 2
        return nu, (self.ssj[i] + self.ssj[j]) / nu

    # Trung bình chung tính sai: trung bình cộng các trung bình nhóm.
    def ssb_tb_cong(self):
        m = sum(self.xb) / self.k
        return sum(a * (b - m) ** 2 for a, b in zip(self.n, self.xb))

    # Quên nhân cỡ mẫu khi tính SSB.
    def ssb_khong_nhan(self):
        return sum((b - self.tb) ** 2 for b in self.xb)


def bang(bt):
    ten = bt['ten']
    if 'd' in bt:
        dong = [f'| {bt["cot"]} | Số đo |', '|---|---|']
        dong += [f'| {a} | {b} |' for a, b in zip(ten, bt['d'])]
        return '\n'.join(dong)

    def hang(nhan, ds):
        return f'| {nhan} | ' + ' | '.join(so(x) for x in ds) + ' |'

    dong = ['| ' + bt['cot'] + ' | ' + ' | '.join(ten) + ' |', '|---' * (len(ten) + 1) + '|', hang('Số quan sát', bt['n'])]
    if 'sx' in bt:
        dong += [hang('Tổng các số đo', bt['sx']), hang('Tổng bình phương các số đo', bt['sx2'])]
        return '\n'.join(dong)
    dong.append(hang('Trung bình mẫu', bt['xb']))
    if 'sh' in bt:
        dong.append(hang('Độ lệch chuẩn mẫu chưa hiệu chỉnh (chia số quan sát)', bt['sh']))
    elif 's' in bt:
        dong.append(hang('Độ lệch chuẩn mẫu đã hiệu chỉnh', bt['s']))
    return '\n'.join(dong)


def bang_khuyet(bt):
    n = sum(bt['n'])
    return '\n'.join([
        '| Nguồn biến thiên | Bậc tự do | Tổng bình phương | Trung bình bình phương | $F$ |',
        '|---|---|---|---|---|',
        f'| Giữa các nhóm |  |  | {so(bt["msb"])} |  |',
        f'| Trong nhóm (sai số) |  | {so(bt["ssw"])} |  | |',
        f'| Toàn phần | {n - 1} |  |  | |',
    ])


# ---------------------------------------------------------------- các câu

def v_sst(a):
    return {
        'sst': lam_tron(a.sst),
        'sst_ssb': lam_tron(a.ssb),
        'sst_ssw': lam_tron(a.ssw),
        'sst_ms': lam_tron(a.msb + a.msw),
        'sst_kn': lam_tron(a.ssb_khong_nhan() + a.ssw),
    }


def v_sst_khuyet(a):
    ssb_df = a.msb * a.d2
    return {
        'sst': lam_tron(a.sst),
        'sst_ms': lam_tron(a.msb + a.ssw),
        'sst_msms': lam_tron(a.msb + a.msw),
        'sst_dao': lam_tron(ssb_df + a.ssw),
        'sst_tich': lam_tron(a.msb * a.k + a.ssw),
        'ssb': lam_tron(a.ssb), 'd1': a.d1,
    }


def v_f_khuyet(a):
    return {
        'f': lam_tron(a.f),
        'f_ss': lam_tron(a.msb / a.ssw),
        'f_ssb': lam_tron(a.ssb / a.ssw),
        'f_df': lam_tron(a.msb / (a.ssw / (a.N - 1))),
        'f_dao': lam_tron(a.msb / (a.ssw / a.d1)),
        'msw': lam_tron(a.msw), 'd2': a.d2,
    }


def v_ssb(a):
    return {
        'ssb': lam_tron(a.ssb),
        'ssb_kn': lam_tron(a.ssb_khong_nhan()),
        'ssb_ms': lam_tron(a.msb),
        'ssb_ssw': lam_tron(a.ssw),
        'ssb_sst': lam_tron(a.sst),
    }


def v_ssw(a):
    var = [a.ssj[i] / (a.n[i] - 1) for i in range(a.k)]
    return {
        'ssw': lam_tron(a.ssw),
        'ssw_sst': lam_tron(a.sst),
        'ssw_ssb': lam_tron(a.ssb),
        'ssw_ms': lam_tron(a.msw),
        'ssw_x2': lam_tron(sum(a.ssj[i] + a.n[i] * a.xb[i] ** 2 for i in range(a.k))),
        'ssw_var': lam_tron(sum(var)),
    }


def v_msw(a):
    he_n = a.ssw + sum(a.ssj[i] / (a.n[i] - 1) for i in range(a.k))  # coi độ lệch chưa hiệu chỉnh là đã hiệu chỉnh ngược lại
    nham = sum((a.n[i] - 1) * a.ssj[i] / a.n[i] for i in range(a.k)) / a.d2  # nhân (n − 1) với phương sai chưa hiệu chỉnh
    return {
        'msw': lam_tron(a.msw),
        'msw_hc': lam_tron(nham),
        'msw_n': lam_tron(a.ssw / a.N),
        'msw_n1': lam_tron(a.ssw / (a.N - 1)),
        'msw_tb': lam_tron(sum(a.ssj[i] / a.n[i] for i in range(a.k)) / a.k),
        'msw_can': lam_tron(sqrt(a.msw)),
        'msw_thua': lam_tron(he_n / a.d2),
    }


def v_msw_ktc(a):
    """Tìm MSW từ khoảng tin cậy của μ₁ − μ₂."""
    e, q = a.bt['e12'], q_t(0.025, a.d2)
    h = 1 / a.n[0] + 1 / a.n[1]
    return {
        'ktc_cho': khoang(a.xb[0] - a.xb[1], e),
        'hieu': lam_tron(a.xb[0] - a.xb[1]),
        'msw': lam_tron(a.msw),
        'msw_z': lam_tron((e / 1.96) ** 2 / h),
        'msw_1p': lam_tron((e / q_t(0.05, a.d2)) ** 2 / h),
        'msw_dai': lam_tron((2 * e / q) ** 2 / h),
        'msw_can': lam_tron((e / q) / h),
        'msw_tong': lam_tron((e / q) ** 2 / (a.n[0] + a.n[1])),
        'd2': a.d2,
        't': q,
    }


def v_f(a):
    return {
        'f': lam_tron(a.f),
        'f_ss': lam_tron(a.ssb / a.ssw),
        'f_df': lam_tron((a.ssb / a.k) / (a.ssw / a.N)),
        'f_kn': lam_tron((a.ssb_khong_nhan() / a.d1) / a.msw),
        'f_nguoc': lam_tron(1 / a.f),
        'ssb': lam_tron(a.ssb), 'ssw': lam_tron(a.ssw), 'd1': a.d1, 'd2': a.d2,
    }


def v_fkl(a):
    ng = F(0.05, a.d1, a.d2)
    f1, f2 = a.ssb / a.ssw, (a.ssb_khong_nhan() / a.d1) / a.msw
    f3 = (a.ssb / a.k) / (a.ssw / a.N)
    bb = a.f > ng

    def pa(f, k):
        return f'$F \\approx {so(f)}$, {kl(k)}'

    return {
        'fkl': pa(a.f, bb),
        'fkl_nguoc': pa(a.f, not bb),
        'fkl_ss': pa(f1, f1 > ng),
        'fkl_kn': pa(f2, f2 > ng),
        'fkl_df': pa(f3, f3 > ng),
        'f': lam_tron(a.f), 'ng': ng, 'ssb': lam_tron(a.ssb), 'ssw': lam_tron(a.ssw), 'd1': a.d1, 'd2': a.d2,
        'dau': '>' if bb else '<', 'ketluan': kl(bb),
    }


def v_mien(a):
    def pa(v):
        return f'$({so(v)};\\ +\\infty)$'

    q = q_t(0.025, a.d2)
    return {
        'mien': pa(F(0.05, a.d1, a.d2)),
        'mien_dao': pa(F(0.05, a.d2, a.d1)),
        'mien_k': pa(F(0.05, a.k, a.d2)),
        'mien_n': pa(F(0.05, a.d1, a.N)),
        'mien_t': f'$(-\\infty;\\ -{so(q)}) \\cup ({so(q)};\\ +\\infty)$',
        'ng': F(0.05, a.d1, a.d2), 'd1': a.d1, 'd2': a.d2,
    }


def v_lsd(a, i, j):
    q = q_t(0.025, a.d2)
    nu2, sp2 = a.hai_nhom(i, j)
    return {
        'lsd': lam_tron(a.lsd(i, j)),
        'lsd_1p': lam_tron(a.lsd(i, j, q=q_t(0.05, a.d2))),
        'lsd_2n': lam_tron(a.lsd(i, j, q=q_t(0.025, nu2), msw=sp2)),
        'lsd_mot': lam_tron(q * sqrt(a.msw / a.n[i])),
        'lsd_can': lam_tron(q * a.msw * (1 / a.n[i] + 1 / a.n[j])),
        'msw': lam_tron(a.msw), 'd2': a.d2, 't': q,
    }


def v_lsd_khuyet(a, i, j):
    q = q_t(0.025, a.d2)
    return {
        'lsd': lam_tron(a.lsd(i, j)),
        'lsd_1p': lam_tron(a.lsd(i, j, q=q_t(0.05, a.d2))),
        'lsd_ssw': lam_tron(q * sqrt(a.ssw * (1 / a.n[i] + 1 / a.n[j]))),
        'lsd_mot': lam_tron(q * sqrt(a.msw / a.n[i])),
        'lsd_can': lam_tron(q * a.msw * (1 / a.n[i] + 1 / a.n[j])),
        'msw': lam_tron(a.msw), 'd2': a.d2, 't': q,
    }


def v_ktc(a, i, j):
    q = q_t(0.025, a.d2)
    d = a.xb[i] - a.xb[j]
    out = {
        'ktc': khoang(d, a.lsd(i, j)),
        'ktc_1p': khoang(d, a.lsd(i, j, q=q_t(0.05, a.d2))),
        'ktc_z': khoang(d, a.lsd(i, j, q=z(0.025))),
        'ktc_mot': khoang(d, q * sqrt(a.msw / a.n[i])),
        'ktc_can': khoang(d, q * a.msw * (1 / a.n[i] + 1 / a.n[j])),
        'msw': lam_tron(a.msw), 'd2': a.d2, 't': q, 'hieu': lam_tron(d), 'e': lam_tron(a.lsd(i, j)),
    }
    if a.ssj[i] is not None:
        nu2, sp2 = a.hai_nhom(i, j)
        out['ktc_2n'] = khoang(d, a.lsd(i, j, q=q_t(0.025, nu2), msw=sp2))
    else:
        out['ktc_ssw'] = khoang(d, q * sqrt(a.ssw * (1 / a.n[i] + 1 / a.n[j])))
    return out


def v_ktc1(a, i):
    q = q_t(0.025, a.d2)
    n, x = a.n[i], a.xb[i]
    out = {
        'kmot': khoang(x, q * sqrt(a.msw / n)),
        'kmot_can': khoang(x, q * sqrt(a.msw)),
        'kmot_n': khoang(x, q * sqrt(a.msw / a.N)),
        'kmot_1p': khoang(x, q_t(0.05, a.d2) * sqrt(a.msw / n)),
        'msw': lam_tron(a.msw), 'd2': a.d2, 't': q, 'xi': lam_tron(x), 'ni': n, 'e': lam_tron(q * sqrt(a.msw / n)),
    }
    if a.ssj[i] is not None:
        out['kmot_rieng'] = khoang(x, q_t(0.025, n - 1) * a.sj(i) / sqrt(n))
    return out


def v_r2(a):
    return {
        'r2': lam_tron(a.ssb / a.sst),
        'r2_ssw': lam_tron(a.ssb / a.ssw),
        'r2_bu': lam_tron(a.ssw / a.sst),
        'r2_ms': lam_tron(a.msb / (a.msb + a.msw)),
        'r2_f': lam_tron(a.f / (a.f + a.d2)),
        'ssb': lam_tron(a.ssb), 'sst': lam_tron(a.sst),
    }


CAP = [(0, 1), (0, 2), (1, 2)]


def ten_tap(tap, ten):
    if not tap:
        return 'Không cặp nào khác nhau'
    if len(tap) == 3:
        return 'Cả ba cặp đều khác nhau'
    ds = [f'{ten[i]}–{ten[j]}' for i, j in CAP if (i, j) in tap]
    return 'Chỉ cặp ' + ds[0] + ' khác nhau' if len(ds) == 1 else 'Cặp ' + ' và cặp '.join(ds) + ' khác nhau'


def v_cap(a):
    """Cặp nào khác nhau theo Fisher LSD (ba nhóm, mỗi cặp một LSD)."""
    assert a.k == 3
    assert a.f > F(0.05, a.d1, a.d2) * 1.05, 'đề cho F đã bác bỏ'
    q = q_t(0.025, a.d2)
    ten = a.bt['ten_ngan']
    hieu = {c: abs(a.xb[c[0]] - a.xb[c[1]]) for c in CAP}
    lsd = {c: a.lsd(*c) for c in CAP}
    for c in CAP:
        assert abs(hieu[c] - lsd[c]) > 0.03 * lsd[c], 'cặp quá sát LSD'
    dung = frozenset(c for c in CAP if hieu[c] > lsd[c])
    mot = frozenset(c for c in CAP if hieu[c] > lsd[(0, 1)])
    can = frozenset(c for c in CAP if hieu[c] > q * a.msw * (1 / a.n[c[0]] + 1 / a.n[c[1]]))
    du = [frozenset(x) for x in ([], CAP, [CAP[0]], [CAP[1]], [CAP[2]], CAP[:2], CAP[1:], [CAP[0], CAP[2]])]
    du.sort(key=lambda s: len(s ^ dung))
    khac = []
    for s in [mot, can] + du:
        if s != dung and s not in khac:
            khac.append(s)
    out = {'cap': ten_tap(dung, ten), 'msw': lam_tron(a.msw), 'd2': a.d2, 't': q}
    for m, s in enumerate(khac[:4], 1):
        out[f'cap_{m}'] = ten_tap(s, ten)
    for i, j in CAP:
        out[f'h{i + 1}{j + 1}'] = lam_tron(hieu[(i, j)])
        out[f'l{i + 1}{j + 1}'] = lam_tron(lsd[(i, j)])
    return out


def v_capkl(a, i, j):
    """Một cặp: LSD và kết luận."""
    q = q_t(0.025, a.d2)
    d = abs(a.xb[i] - a.xb[j])
    lsd = a.lsd(i, j)
    assert abs(d - lsd) > 0.03 * lsd, 'cặp quá sát LSD'
    khac = d > lsd

    def pa(v, k):
        return f'LSD $\\approx {so(v)}$, {"hai nhóm khác nhau" if k else "chưa đủ bằng chứng là khác"}'

    out = {'ck': pa(lsd, khac), 'ck_nguoc': pa(lsd, not khac), 'msw': lam_tron(a.msw), 'd2': a.d2, 't': q,
           'lsd_c': lam_tron(lsd), 'hieu_c': lam_tron(d), 'dau': '>' if khac else '<',
           'ketluan': 'hai nhóm khác nhau' if khac else 'chưa đủ bằng chứng là hai nhóm khác nhau'}
    l1 = a.lsd(i, j, q=q_t(0.05, a.d2))
    l2 = q * sqrt(a.msw / a.n[i])
    l3 = q * a.msw * (1 / a.n[i] + 1 / a.n[j])
    out['ck_1p'] = pa(l1, d > l1)
    out['ck_mot'] = pa(l2, d > l2)
    out['ck_can'] = pa(l3, d > l3)
    return out


def v_dich(a, j, c):
    """SSB mới khi cộng c vào mọi số đo của nhóm j."""
    xb = list(a.xb)
    xb[j] += c
    m = sum(n * x for n, x in zip(a.n, xb)) / a.N
    moi = sum(n * (x - m) ** 2 for n, x in zip(a.n, xb))
    return {
        'dich': lam_tron(moi),
        'dich_cu': lam_tron(a.ssb),
        'dich_cong': lam_tron(a.ssb + a.n[j] * c * c),
        'dich_c2': lam_tron(a.ssb + c * c),
        'dich_m': lam_tron(sum(n * (x - a.tb) ** 2 for n, x in zip(a.n, xb))),
        'tb_cu': lam_tron(a.tb), 'tb_moi': lam_tron(m),
    }


VIEC = {
    'sst': v_sst, 'ssb': v_ssb, 'ssw': v_ssw, 'msw': v_msw, 'msw_ktc': v_msw_ktc, 'f': v_f, 'fkl': v_fkl,
    'mien': v_mien, 'lsd': v_lsd, 'lsd_khuyet': v_lsd_khuyet, 'ktc': v_ktc, 'ktc1': v_ktc1, 'r2': v_r2,
    'sst_khuyet': v_sst_khuyet, 'f_khuyet': v_f_khuyet, 'cap': v_cap, 'capkl': v_capkl, 'dich': v_dich,
}


def tinh_bai(bt, viec, ve=bang):
    """viec: danh sách (tên việc, tham số..., [khóa cần dùng])."""
    a = Anova(bt)
    out = {'bang': ve(bt)}
    for ten, args, khoa in viec:
        kq = VIEC[ten](a, *args)
        for k in khoa:
            assert k not in out or out[k] == kq[k], f'hai việc cho hai giá trị khác nhau ở khóa {k}'
            out[k] = kq[k]
    return out
