# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, t, lam_tron


def tinh(bt):
    n1, n2, x1, x2, s1, s2 = (bt[k] for k in ('n1', 'n2', 'xb1', 'xb2', 's1', 's2'))
    assert 0.5 <= s1 / s2 <= 2
    bac = n1 + n2 - 2
    sp2 = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2)
    tqs = (x1 - x2) / sqrt(sp2 * (1 / n1 + 1 / n2))
    tc, zc = t(0.05, bac), z(0.05)
    assert tqs > zc
    assert (tqs > tc + 1) if bt['ca'] == 'ro' else (tqs < tc)
    return {'bac': bac, 'tqs': lam_tron(tqs), 'tc': tc, 'zc': zc, 'tc_a2': t(0.025, bac)}
