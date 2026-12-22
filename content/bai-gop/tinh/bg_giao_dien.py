# Bài gộp giao diện trang bán hàng: kiểm định hai tỷ lệ, KTC hiệu hai trung bình mẫu lớn.
from math import sqrt
from bang import z, lam_tron
from kd_chung import kl, dau


def tinh(bt):
    nA, mA, xA, sA = bt['nA'], bt['mA'], bt['xbA'], bt['sA']
    nB, mB, xB, sB = bt['nB'], bt['mB'], bt['xbB'], bt['sB']
    al = bt['alpha']
    fA, fB = mA / nA, mB / nB
    fg = (mA + mB) / (nA + nB)
    za, za2 = z(al), z(round(al / 2, 4))
    zq = (fB - fA) / sqrt(fg * (1 - fg) * (1 / nA + 1 / nB))
    se = sqrt(sA ** 2 / nA + sB ** 2 / nB)
    khoang = lambda tam, e: (lam_tron(tam - e), lam_tron(tam + e))
    d = xB - xA
    cd, ct = khoang(d, z(0.025) * se)
    a_cd, a_ct = khoang(d, z(0.05) * se)
    r_cd, r_ct = khoang(-d, z(0.025) * se)
    s_cd, s_ct = khoang(d, z(0.025) * sqrt(sA ** 2 + sB ** 2))
    bac_bo = zq > za
    return {
        'pct_al': round(al * 100),
        'fA': lam_tron(fA), 'fB': lam_tron(fB), 'fg': lam_tron(fg),
        'cd': cd, 'ct': ct, 'a_cd': a_cd, 'a_ct': a_ct, 'r_cd': r_cd, 'r_ct': r_ct, 's_cd': s_cd, 's_ct': s_ct,
        'zqs': lam_tron(zq), 'za': za, 'za2': za2,
        'kq': kl(bac_bo), 'kq_sai': kl(not bac_bo),
        'kq_2': kl(zq > za2), 'kq_trai': kl(zq < -za), 'kq_hp': kl(abs(zq) > za2),
        'dau': dau(zq, za),
    }
