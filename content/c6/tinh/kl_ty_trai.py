# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, lam_tron


def tinh(bt):
    n1, n2, m1, m2 = (bt[k] for k in ('n1', 'n2', 'm1', 'm2'))
    f1, f2 = m1 / n1, m2 / n2
    fg = (m1 + m2) / (n1 + n2)
    zqs = (f1 - f2) / sqrt(fg * (1 - fg) * (1 / n1 + 1 / n2))
    assert zqs < -3
    z_tho = (f1 - f2) / sqrt(fg * (1 - fg))                # quên 1/n1 + 1/n2
    assert z_tho > -z(0.05)
    return {'zqs': lam_tron(zqs), 'z1': z(0.05), 'f1': lam_tron(f1), 'f2': lam_tron(f2),
            'z_nguoc': lam_tron(-zqs), 'z_tho': lam_tron(z_tho)}
