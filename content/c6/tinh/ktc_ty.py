# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, lam_tron


def tinh(bt):
    n1, n2, m1, m2, g = (bt[k] for k in ('n1', 'n2', 'm1', 'm2', 'conf'))
    al = round(1 - g, 4)
    za2, za = z(round(al / 2, 4)), z(al)
    f1, f2 = m1 / n1, m2 / n2
    d = f1 - f2
    se = sqrt(f1 * (1 - f1) / n1 + f2 * (1 - f2) / n2)
    fg = (m1 + m2) / (n1 + n2)
    seg = sqrt(fg * (1 - fg) * (1 / n1 + 1 / n2))
    return {
        'za2': za2, 'za': za,
        'f1': lam_tron(f1), 'f2': lam_tron(f2), 'd': lam_tron(d), 'se': lam_tron(se),
        'eps': lam_tron(za2 * se),
        'f16': lam_tron(f1, 6), 'f26': lam_tron(f2, 6), 'se6': lam_tron(se, 6), 'eps6': lam_tron(za2 * se, 6),
        'd6': lam_tron(d, 6),
        'cd': lam_tron(d - za2 * se),
        'sai_gop': lam_tron(d - za2 * seg),
        'sai_za': lam_tron(d - za * se),
        'sai_tam': lam_tron(-za2 * se),
        'sai_tren': lam_tron(d + za2 * se),
    }
