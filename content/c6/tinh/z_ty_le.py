# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import lam_tron


def tinh(bt):
    n1, n2, m1, m2 = (bt[k] for k in ('n1', 'n2', 'm1', 'm2'))
    f1, f2 = m1 / n1, m2 / n2
    d = f1 - f2
    fg = (m1 + m2) / (n1 + n2)
    he = 1 / n1 + 1 / n2
    tb = (f1 + f2) / 2
    se = sqrt(fg * (1 - fg) * he)
    return {
        'f1': lam_tron(f1),
        'f2': lam_tron(f2),
        'fg': lam_tron(fg),
        'f16': lam_tron(f1, 6), 'f26': lam_tron(f2, 6), 'fg6': lam_tron(fg, 6),
        'zqs': lam_tron(d / se),
        'sai_kg': lam_tron(d / sqrt(f1 * (1 - f1) / n1 + f2 * (1 - f2) / n2)),  # không gộp
        'sai_tb': lam_tron(d / sqrt(tb * (1 - tb) * he)),                       # gộp bằng trung bình cộng
        'sai_se': lam_tron(d / sqrt(fg * (1 - fg))),                            # quên 1/n1 + 1/n2
        'sai_dau': lam_tron(-d / se),
    }
