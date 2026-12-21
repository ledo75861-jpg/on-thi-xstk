# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, lam_tron


def tinh(bt):
    n1, n2, m1, m2 = (bt[k] for k in ('n1', 'n2', 'm1', 'm2'))
    f1, f2 = m1 / n1, m2 / n2
    fg = (m1 + m2) / (n1 + n2)
    zqs = (f1 - f2) / sqrt(fg * (1 - fg) * (1 / n1 + 1 / n2))
    zr = (f1 - f2) / sqrt(f1 * (1 - f1) / n1 + f2 * (1 - f2) / n2)
    z1, z2 = z(0.05), z(0.025)
    assert z1 < zqs < z2 and zr < z1
    return {'zqs': lam_tron(zqs), 'zr': lam_tron(zr), 'z1': z1, 'z2': z2}
