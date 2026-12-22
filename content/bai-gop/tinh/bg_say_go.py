# Bài gộp hai quy trình sấy gỗ: khoảng t gộp phương sai từ dữ liệu thô, kiểm định hai tỷ lệ.
from math import sqrt
from bang import z, t, lam_tron
from kd_luyen import kl, so_sanh, mau_tho


def tinh(bt):
    a, b = bt['a'], bt['b']
    n1, n2 = len(a), len(b)
    x1, s1 = mau_tho(a)
    x2, s2 = mau_tho(b)
    bac = n1 + n2 - 2
    sp = sqrt(((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / bac)
    se = sp * sqrt(1 / n1 + 1 / n2)
    d = x1 - x2
    tc, tc1, zc = t(0.025, bac), t(0.05, bac), z(0.025)
    khoang = lambda e: (lam_tron(d - e), lam_tron(d + e))
    cd, ct = khoang(tc * se)
    z_cd, z_ct = khoang(zc * se)
    a_cd, a_ct = khoang(tc1 * se)
    k_cd, k_ct = khoang(tc * sp)
    NA, mA, NB, mB = bt['NA'], bt['mA'], bt['NB'], bt['mB']
    fA, fB = mA / NA, mB / NB
    fg = (mA + mB) / (NA + NB)
    zq = (fA - fB) / sqrt(fg * (1 - fg) * (1 / NA + 1 / NB))
    za, za2 = z(0.05), z(0.025)
    bac_bo = zq < -za
    ke = lambda ds: '; '.join(f'{x:g}' for x in ds)
    return {
        'dsA': ke(a), 'dsB': ke(b), 'n1': n1, 'n2': n2, 'bac': bac, 'bac_cap': min(n1, n2) - 1, 'bac_n': n1 + n2,
        'x1': lam_tron(x1), 'x2': lam_tron(x2), 'sp': lam_tron(sp),
        'cd': cd, 'ct': ct, 'z_cd': z_cd, 'z_ct': z_ct, 'a_cd': a_cd, 'a_ct': a_ct, 'k_cd': k_cd, 'k_ct': k_ct,
        'fA': lam_tron(fA), 'fB': lam_tron(fB), 'fg': lam_tron(fg), 'zqs': lam_tron(zq),
        'za': za, 'za2': za2,
        'kq': kl(bac_bo), 'kq_sai': kl(not bac_bo),
        'kq_2': kl(zq < -za2), 'kq_phai': kl(zq > za), 'kq_hp': kl(abs(zq) > za2),
        'dau': so_sanh(zq, -za),
    }
