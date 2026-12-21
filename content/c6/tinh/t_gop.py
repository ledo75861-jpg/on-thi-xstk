# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import lam_tron


def tinh(bt):
    n1, n2, x1, x2, s1, s2 = (bt[k] for k in ('n1', 'n2', 'xb1', 'xb2', 's1', 's2'))
    assert 0.5 <= s1 / s2 <= 2
    d = x1 - x2
    sp2 = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2)
    he = sqrt(1 / n1 + 1 / n2)
    return {
        'sp2': lam_tron(sp2),
        'sp26': lam_tron(sp2, 6),
        'tqs': lam_tron(d / (sqrt(sp2) * he)),
        'sai_kg': lam_tron(d / sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)),  # không gộp
        'sai_var': lam_tron(d / (sp2 * he)),                        # dùng s_p² thay s_p
        'sai_se': lam_tron(d / sqrt(sp2)),                          # quên 1/n1 + 1/n2
        'sai_dau': lam_tron(-d / (sqrt(sp2) * he)),
    }
