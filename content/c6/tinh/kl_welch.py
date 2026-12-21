# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import t, lam_tron


def tinh(bt):
    n1, n2, x1, x2, s1, s2 = (bt[k] for k in ('n1', 'n2', 'xb1', 'xb2', 's1', 's2'))
    assert not 0.5 <= s1 / s2 <= 2
    a, b = s1 ** 2 / n1, s2 ** 2 / n2
    v = (a + b) ** 2 / (a * a / (n1 - 1) + b * b / (n2 - 1))
    assert 0.02 < v % 1 < 0.45
    nu = int(round(v))
    d = x1 - x2
    tqs = d / sqrt(a + b)
    bac = n1 + n2 - 2
    sp2 = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / bac
    tg = d / sqrt(sp2 * (1 / n1 + 1 / n2))
    tc, tcg = t(0.025, nu), t(0.025, bac)
    assert tqs > tc and tg < tcg
    return {'nu': nu, 'tqs': lam_tron(tqs), 'tc': tc, 'bac': bac, 'tg': lam_tron(tg), 'tcg': tcg,
            'ty': lam_tron(s1 / s2)}
