# Thống kê t gộp phương sai tính từ số liệu thô của hai mẫu, và các giá trị tính sai.
from math import sqrt
from statistics import mean, stdev, pstdev
from bang import lam_tron


def tinh(bt):
    a = [float(v) for v in str(bt['d1']).split(';')]
    b = [float(v) for v in str(bt['d2']).split(';')]
    n1, n2 = len(a), len(b)
    x1, x2, s1, s2 = mean(a), mean(b), stdev(a), stdev(b)
    assert 0.5 <= s1 / s2 <= 2
    d = x1 - x2
    sp2 = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2)
    he = sqrt(1 / n1 + 1 / n2)
    sp2_n = (n1 * pstdev(a) ** 2 + n2 * pstdev(b) ** 2) / (n1 + n2)  # chia n ở mọi bước
    return {
        'n1': n1, 'n2': n2,
        'xb1': lam_tron(x1), 'xb2': lam_tron(x2), 's1': lam_tron(s1), 's2': lam_tron(s2),
        'sp26': lam_tron(sp2, 6),
        'tqs': lam_tron(d / (sqrt(sp2) * he)),
        'sai_kg': lam_tron(d / sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)),  # không gộp
        'sai_chia_n': lam_tron(d / (sqrt(sp2_n) * he)),
        'sai_se': lam_tron(d / sqrt(sp2)),                          # quên 1/n1 + 1/n2
    }
