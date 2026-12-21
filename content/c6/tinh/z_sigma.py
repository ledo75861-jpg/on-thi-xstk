# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import lam_tron


def tinh(bt):
    n1, n2, x1, x2, g1, g2 = (bt[k] for k in ('n1', 'n2', 'xb1', 'xb2', 'sg1', 'sg2'))
    d = x1 - x2
    se = sqrt(g1 * g1 / n1 + g2 * g2 / n2)
    return {
        'zqs': lam_tron(d / se),
        'sai_se': lam_tron(d / sqrt(g1 * g1 + g2 * g2)),       # quên chia cỡ mẫu
        'sai_sd': lam_tron(d / sqrt(g1 / n1 + g2 / n2)),       # dùng σ thay σ²
        'sai_cong': lam_tron(d / (g1 / sqrt(n1) + g2 / sqrt(n2))),  # cộng hai sai số chuẩn
        'sai_dau': lam_tron(-d / se),
    }
