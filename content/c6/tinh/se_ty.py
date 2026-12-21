# Sai số chuẩn của f1 − f2 khi H0: p1 = p2 đúng (dùng tỷ lệ gộp), và các giá trị tính sai.
from math import sqrt
from bang import lam_tron


def tinh(bt):
    n1, n2, m1, m2 = (bt[k] for k in ('n1', 'n2', 'm1', 'm2'))
    f1, f2 = m1 / n1, m2 / n2
    fg = (m1 + m2) / (n1 + n2)
    ftb = (f1 + f2) / 2
    he = 1 / n1 + 1 / n2
    return {
        'fg6': lam_tron(fg, 6),
        'se': lam_tron(sqrt(fg * (1 - fg) * he)),
        'sai_rieng': lam_tron(sqrt(f1 * (1 - f1) / n1 + f2 * (1 - f2) / n2)),
        'sai_tb': lam_tron(sqrt(ftb * (1 - ftb) * he)),
        'sai_n': lam_tron(sqrt(fg * (1 - fg))),
        'sai_cong': lam_tron(sqrt(fg * (1 - fg) / (n1 + n2))),
    }
