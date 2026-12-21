# Số liệu thô: thống kê t, miền bác bỏ một phía và kết luận (đúng và theo từng lỗi).
from math import sqrt
from bang import z, t, lam_tron


def kl(bac_bo):
    return 'bác bỏ' if bac_bo else 'chưa bác bỏ'


def tinh(bt):
    xs = [float(v) for v in str(bt['du_lieu']).split(';')]
    mu0, a, phia = bt['mu0'], bt['alpha'], bt['phia']  # phia: 1 (H1: μ > μ0) hoặc -1
    n = len(xs)
    xb = sum(xs) / n
    s = sqrt(sum((x - xb) ** 2 for x in xs) / (n - 1))
    tq = (xb - mu0) / (s / sqrt(n))
    tc, zc, tc2 = t(a, n - 1), z(a), t(round(a / 2, 4), n - 1)
    k = phia * tq
    return {
        'n': n, 'bac': n - 1, 'xb': lam_tron(xb), 's': lam_tron(s), 'tqs': lam_tron(tq),
        'tc': tc, 'zc': zc, 'tc2': tc2,
        'kq': kl(k > tc), 'kq_sai': kl(not k > tc), 'kq_z': kl(k > zc), 'kq_2': kl(k > tc2), 'kq_nguoc': kl(-k > tc),
    }
