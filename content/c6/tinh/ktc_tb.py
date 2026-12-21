# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, lam_tron


def tinh(bt):
    n1, n2, x1, x2, s1, s2, g = (bt[k] for k in ('n1', 'n2', 'xb1', 'xb2', 's1', 's2', 'conf'))
    al = round(1 - g, 4)
    za2, za = z(round(al / 2, 4)), z(al)
    d = x1 - x2
    se = sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)
    tho = sqrt(s1 ** 2 + s2 ** 2)
    return {
        'za2': za2, 'za': za, 'd': lam_tron(d), 'se': lam_tron(se), 'se6': lam_tron(se, 6),
        # hai phía: (cận dưới; cận trên)
        'cd': lam_tron(d - za2 * se),
        'ht': lam_tron(d + za2 * se),
        'tam_cd': lam_tron(-za2 * se),
        'ht_sai_tam': lam_tron(za2 * se),
        'za_cd': lam_tron(d - za * se),
        'ht_sai_za': lam_tron(d + za * se),
        's_cd': lam_tron(d - za2 * tho),
        'ht_sai_s': lam_tron(d + za2 * tho),
        # một phía, cận trên
        'mt': lam_tron(d + za * se),
        'mt_sai_a2': lam_tron(d + za2 * se),
        'mt_sai_duoi': lam_tron(d - za * se),
        'mt_sai_tam': lam_tron(za * se),
        'mt_sai_s': lam_tron(d + za * tho),
    }
