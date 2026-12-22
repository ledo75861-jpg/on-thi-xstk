# Bài gộp hai tỷ lệ. Phương án sai tính từ đúng lỗi; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, lam_tron


def kl(bac_bo):
    return 'bác bỏ' if bac_bo else 'chưa bác bỏ'


def tinh(bt):
    n1, m1, n2, m2 = (bt[k] for k in ('n1', 'm1', 'n2', 'm2'))
    f1, f2 = m1 / n1, m2 / n2
    fg = (m1 + m2) / (n1 + n2)
    se = sqrt(fg * (1 - fg) * (1 / n1 + 1 / n2))
    zq = (f1 - f2) / se
    z1, z2 = z(0.05), z(0.025)
    zr = (f1 - f2) / sqrt(f1 * (1 - f1) / n1 + f2 * (1 - f2) / n2)
    return {
        'f1': lam_tron(f1), 'f2': lam_tron(f2),
        'fg': lam_tron(fg),
        'fg_tb': lam_tron((f1 + f2) / 2),
        'fg_tong': lam_tron(f1 + f2),
        'fg_tru': lam_tron((m1 - m2) / (n1 - n2)),
        'zqs': lam_tron(zq),
        'z_rieng': lam_tron(zr),
        'z_tong': lam_tron((f1 - f2) / sqrt(fg * (1 - fg) / (n1 + n2))),
        'z_tho': lam_tron((f1 - f2) / sqrt(fg * (1 - fg))),
        'z1': z1, 'z2': z2,
        'kq': kl(zq > z1), 'kq_sai': kl(not zq > z1), 'kq_2': kl(zq > z2), 'kq_trai': kl(zq < -z1),
    }
