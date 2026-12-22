# Bài gộp ba kho giao hàng: kiểm định tỷ lệ (α = 1%), KTC hai phía cho trung bình mẫu nhỏ.
from math import sqrt
from bang import z, t, lam_tron
from kd_chung import kl, dau


def tinh(bt):
    nB, mB, p0 = bt['nB'], bt['mB'], bt['p0']
    nC, xbC, sC, c = bt['nC'], bt['xbC'], bt['sC'], bt['conf']
    a = round(1 - c, 4)
    tc2, t1 = t(round(a / 2, 4), nC - 1), t(a, nC - 1)
    za2 = z(round(a / 2, 4))
    se = sC / sqrt(nC)
    khoang = lambda e: (lam_tron(xbC - e), lam_tron(xbC + e))
    cd, ct = khoang(tc2 * se)
    z_cd, z_ct = khoang(za2 * se)
    a_cd, a_ct = khoang(t1 * se)
    s_cd, s_ct = khoang(tc2 * sC)
    fB = mB / nB
    zq = (fB - p0) / sqrt(p0 * (1 - p0) / nB)
    z01 = z(0.01)
    bac_bo = zq > z01
    return {
        'pct': round(c * 100), 'bacC': nC - 1, 'tcC': tc2, 'seC': lam_tron(se),
        'cd': cd, 'ct': ct, 'z_cd': z_cd, 'z_ct': z_ct, 'a_cd': a_cd, 'a_ct': a_ct, 's_cd': s_cd, 's_ct': s_ct,
        'fB': lam_tron(fB),
        'zqs': lam_tron(zq),
        'z_f': lam_tron((fB - p0) / sqrt(fB * (1 - fB) / nB)),
        'z_dau': lam_tron(-zq),
        'z_can': lam_tron((fB - p0) / sqrt(p0 * (1 - p0))),
        'z01': z01, 'z005': z(0.005), 'z05': z(0.05),
        'kq': kl(bac_bo), 'kq_sai': kl(not bac_bo),
        'kq_2': kl(zq > z(0.005)), 'kq_trai': kl(zq < -z01), 'kq_05': kl(zq > z(0.05)),
        'dau': dau(zq, z01),
    }
