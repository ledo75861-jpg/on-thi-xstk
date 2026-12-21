# Từ khoảng tin cậy hai phía (a; b) dựng bằng Student, suy ra độ lệch chuẩn mẫu s.
from math import sqrt
from bang import z, t, lam_tron


def tinh(bt):
    n, a, b, c = bt['n'], bt['a'], bt['b'], bt['conf']
    al = round((1 - c) / 2, 4)
    tq, za2, tn = t(al, n - 1), z(al), t(al, n)
    eps = (b - a) / 2
    return {
        'xb': lam_tron((a + b) / 2), 'eps': lam_tron(eps), 'tq': tq,
        's': lam_tron(eps * sqrt(n) / tq),
        'sai_z': lam_tron(eps * sqrt(n) / za2),
        'sai_dai': lam_tron((b - a) * sqrt(n) / tq),
        'sai_can': lam_tron(eps / tq),
        'sai_bac': lam_tron(eps * sqrt(n) / tn),
    }
