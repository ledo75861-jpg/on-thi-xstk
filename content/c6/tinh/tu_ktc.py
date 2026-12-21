# Từ khoảng tin cậy hai phía (a; b) cho μ1 − μ2 (mẫu lớn) suy ra thống kê z của H0: μ1 = μ2.
from bang import z, lam_tron


def tinh(bt):
    a, b, g = bt['a'], bt['b'], bt['conf']
    al = round(1 - g, 4)
    za2, za = z(round(al / 2, 4)), z(al)
    d, eps = (a + b) / 2, (b - a) / 2
    return {
        'za2': za2, 'd': lam_tron(d), 'eps': lam_tron(eps), 'se6': lam_tron(eps / za2, 6),
        'zqs': lam_tron(d / (eps / za2)),
        'sai_eps': lam_tron(d / eps),
        'sai_za': lam_tron(d / (eps / za)),
        'sai_dai': lam_tron(d / (2 * eps / za2)),
        'sai_can': lam_tron(a / (eps / za2)),
    }
