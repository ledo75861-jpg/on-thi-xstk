# Sai số chuẩn của hiệu hai trung bình khi hai phương sai bằng nhau, và các giá trị tính sai.
from math import sqrt
from bang import lam_tron


def tinh(bt):
    n1, n2, s1, s2 = (bt[k] for k in ('n1', 'n2', 's1', 's2'))
    sp2 = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2)
    he = sqrt(1 / n1 + 1 / n2)
    return {
        'sp6': lam_tron(sqrt(sp2), 6),
        'se': lam_tron(sqrt(sp2) * he),
        'sai_kg': lam_tron(sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)),  # không gộp
        'sai_sp': lam_tron(sqrt(sp2)),                          # quên 1/n1 + 1/n2
        'sai_var': lam_tron(sp2 * he),                          # dùng s_p² thay s_p
        'sai_tho': lam_tron(sqrt(s1 ** 2 + s2 ** 2)),           # không chia cỡ mẫu
    }
