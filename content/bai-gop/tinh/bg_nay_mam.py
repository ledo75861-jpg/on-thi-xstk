# Bài gộp hạt giống: cận dưới một phía cho trung bình từ dữ liệu thô, kiểm định tỷ lệ phía trái.
from math import sqrt
from bang import z, t, lam_tron
from kd_chung import kl, dau, dac_trung, liet_ke


def tinh(bt):
    ds, p0, nB, mB = bt['cao'], bt['p0'], bt['nB'], bt['mB']
    n = len(ds)
    xb, s, _ = dac_trung(ds)
    za, za2 = z(0.05), z(0.025)
    tc, tc2 = t(0.05, n - 1), t(0.025, n - 1)
    fB = mB / nB
    zq = (fB - p0) / sqrt(p0 * (1 - p0) / nB)
    bac_bo = zq < -za
    return {
        'ds': liet_ke(ds), 'so_cay': n, 'bac': n - 1,
        'xb': lam_tron(xb), 's': lam_tron(s), 'tc': tc,
        'lb': lam_tron(xb - tc * s / sqrt(n)),
        'lb_z': lam_tron(xb - za * s / sqrt(n)),
        'lb_a2': lam_tron(xb - tc2 * s / sqrt(n)),
        'ub': lam_tron(xb + tc * s / sqrt(n)),
        'lb_s': lam_tron(xb - tc * s),
        'fB': lam_tron(fB),
        'zqs': lam_tron(zq),
        'z_f': lam_tron((fB - p0) / sqrt(fB * (1 - fB) / nB)),
        'z_dau': lam_tron(-zq),
        'z_can': lam_tron((fB - p0) / sqrt(p0 * (1 - p0))),
        'za': za, 'za2': za2,
        'kq': kl(bac_bo), 'kq_sai': kl(not bac_bo),
        'kq_2': kl(zq < -za2), 'kq_phai': kl(zq > za), 'kq_hp': kl(abs(zq) > za),
        'dau': dau(zq, -za),
    }
