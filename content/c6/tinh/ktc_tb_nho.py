# Khoảng tin cậy cho μ1 − μ2 khi mẫu nhỏ, gộp phương sai (slide chương 4, ví dụ 15), và các khoảng tính sai.
from math import sqrt
from bang import z, t, lam_tron


def tinh(bt):
    n1, n2, x1, x2, s1, s2, g = (bt[k] for k in ('n1', 'n2', 'xb1', 'xb2', 's1', 's2', 'conf'))
    assert 0.5 <= s1 / s2 <= 2
    a2 = round((1 - g) / 2, 4)
    bac = n1 + n2 - 2
    tc, zc, tm = t(a2, bac), z(a2), t(a2, min(n1, n2) - 1)
    assert len({tc, zc, tm}) == 3
    d = x1 - x2
    sp2 = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / bac
    se = sqrt(sp2 * (1 / n1 + 1 / n2))
    sek = sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)
    return {
        'bac': bac, 'tc': tc, 'zc': zc, 'se6': lam_tron(se, 6),
        'cd': lam_tron(d - tc * se), 'ct': lam_tron(d + tc * se),
        'z_cd': lam_tron(d - zc * se), 'z_ct': lam_tron(d + zc * se),
        'kg_cd': lam_tron(d - tc * sek), 'kg_ct': lam_tron(d + tc * sek),
        'm_cd': lam_tron(d - tm * se), 'm_ct': lam_tron(d + tm * se),
    }
