# Bài gộp hai trung bình, phương sai bằng nhau. Phương án sai tính từ đúng lỗi; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, t, lam_tron


def kl(bac_bo):
    return 'bác bỏ' if bac_bo else 'chưa bác bỏ'


def tinh(bt):
    n1, x1, s1, n2, x2, s2 = (bt[k] for k in ('n1', 'x1', 's1', 'n2', 'x2', 's2'))
    assert 0.5 <= s1 / s2 <= 2
    bac = n1 + n2 - 2
    sp2 = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / bac
    se = sqrt(sp2 * (1 / n1 + 1 / n2))
    tq = (x1 - x2) / se
    tc, zc, tc2 = t(0.05, bac), z(0.05), t(0.025, bac)
    return {
        'bac': bac, 'sp2': lam_tron(sp2),
        'se': lam_tron(se),
        'se_kg': lam_tron(sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)),
        'se_sp': lam_tron(sqrt(sp2)),
        'se_var': lam_tron(sp2 * (1 / n1 + 1 / n2)),
        'se_tho': lam_tron(sqrt(s1 ** 2 + s2 ** 2)),
        'tqs': lam_tron(tq),
        't_kg': lam_tron((x1 - x2) / sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)),
        't_sp': lam_tron((x1 - x2) / sqrt(sp2)),
        't_dau': lam_tron(-tq),
        'tc': tc, 'zc': zc, 'tc2': tc2,
        'kq': kl(tq > tc), 'kq_sai': kl(not tq > tc), 'kq_z': kl(tq > zc), 'kq_2': kl(tq > tc2), 'kq_trai': kl(tq < -tc),
        'dau': '>' if tq > tc else '<',
    }
