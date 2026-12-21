# Chênh lệch trung bình mẫu nhỏ nhất để bác bỏ H0: μ1 = μ2 khi H1: μ1 > μ2 (mẫu lớn).
from math import sqrt
from bang import z, lam_tron


def tinh(bt):
    n1, n2, s1, s2, a = (bt[k] for k in ('n1', 'n2', 's1', 's2', 'alpha'))
    se = sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)
    za = z(a)
    return {
        'za': za, 'se6': lam_tron(se, 6),
        'ng': lam_tron(za * se),
        'sai_a2': lam_tron(z(round(a / 2, 4)) * se),
        'sai_tho': lam_tron(za * sqrt(s1 ** 2 + s2 ** 2)),
        'sai_cong': lam_tron(za * (s1 / sqrt(n1) + s2 / sqrt(n2))),
        'sai_se': lam_tron(se),
    }
