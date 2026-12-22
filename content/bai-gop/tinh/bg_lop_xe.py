# Bài gộp hai loại lốp: gộp phương sai (một mẫu cho dữ liệu thô), độ dài KTC hiệu hai tỷ lệ.
from math import sqrt
from bang import z, t, lam_tron
from kd_chung import kl, dau, dac_trung, liet_ke


def tinh(bt):
    ds = bt['a']
    n1 = len(ds)
    x1, s1, s1h = dac_trung(ds)
    n2, x2, s2 = bt['n2'], bt['x2'], bt['s2']
    bac = n1 + n2 - 2
    gop = lambda a: sqrt(((n1 - 1) * a * a + (n2 - 1) * s2 * s2) / bac)
    sp = gop(s1)
    can = sqrt(1 / n1 + 1 / n2)
    se = sp * can
    NA, mA, NB, mB = bt['NA'], bt['mA'], bt['NB'], bt['mB']
    fA, fB = mA / NA, mB / NB
    za2, za = z(0.025), z(0.05)
    se_p = sqrt(fA * (1 - fA) / NA + fB * (1 - fB) / NB)
    se_cong = sqrt(fA * (1 - fA) / NA) + sqrt(fB * (1 - fB) / NB)
    tq = (x1 - x2) / se
    tc, tc2 = t(0.05, bac), t(0.025, bac)
    bac_bo = tq < -tc
    return {
        'ds': liet_ke(ds), 'n1': n1, 'x1': lam_tron(x1), 's1': lam_tron(s1), 'sp': lam_tron(sp), 'bac': bac,
        'ti_so': lam_tron(s1 / s2),
        'se': lam_tron(se),
        'se_kg': lam_tron(sqrt(s1 * s1 / n1 + s2 * s2 / n2)),
        'se_sp': lam_tron(sp),
        'se_var': lam_tron(sp * sp * can),
        'se_hc': lam_tron(gop(s1h) * can),
        'dai': lam_tron(2 * za2 * se_p),
        'dai_nua': lam_tron(za2 * se_p),
        'dai_w': lam_tron(2 * za2 * se_cong),
        'dai_a': lam_tron(2 * za * se_p),
        'tqs': lam_tron(tq), 'tc': tc, 'tc2': tc2, 'zc': za,
        'kq': kl(bac_bo), 'kq_sai': kl(not bac_bo),
        'kq_z': kl(tq < -za), 'kq_2': kl(tq < -tc2), 'kq_phai': kl(tq > tc),
        'dau': dau(tq, -tc),
    }
