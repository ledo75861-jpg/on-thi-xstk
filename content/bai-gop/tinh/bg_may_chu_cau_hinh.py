# Bài gộp ba cấu hình máy chủ: cận trên một phía cho hiệu tỷ lệ, kiểm định trung bình không gộp phương sai.
from math import sqrt
from bang import z, t, lam_tron
from kd_chung import kl


def tinh(bt):
    nA, xA, sA, nC, xC, sC = bt['nA'], bt['xbA'], bt['sA'], bt['nC'], bt['xbC'], bt['sC']
    NA, mA, NC, mC = bt['NA'], bt['mA'], bt['NC'], bt['mC']
    fA, fC = mA / NA, mC / NC
    za, za2 = z(0.05), z(0.025)
    se_p = sqrt(fA * (1 - fA) / NA + fC * (1 - fC) / NC)
    se_cong = sqrt(fA * (1 - fA) / NA) + sqrt(fC * (1 - fC) / NC)
    a, c = sA ** 2 / nA, sC ** 2 / nC
    se = sqrt(a + c)
    nu_le = (a + c) ** 2 / (a ** 2 / (nA - 1) + c ** 2 / (nC - 1))
    nu = int(nu_le + 0.5)
    sp2 = ((nA - 1) * sA ** 2 + (nC - 1) * sC ** 2) / (nA + nC - 2)
    tq = (xA - xC) / se
    tc, tc1, tg = t(0.025, nu), t(0.05, nu), t(0.025, nA + nC - 2)
    bac_bo = abs(tq) > tc
    return {
        'ti_so': lam_tron(sA / sC),
        'ub': lam_tron(fA - fC + za * se_p),
        'ub_a2': lam_tron(fA - fC + za2 * se_p),
        'ub_w': lam_tron(fA - fC + za * se_cong),
        'ub_lb': lam_tron(fA - fC - za * se_p),
        'se': lam_tron(se), 'nu_le': lam_tron(nu_le), 'nu': nu, 'gop': nA + nC - 2,
        'tqs': lam_tron(tq),
        't_g': lam_tron((xA - xC) / sqrt(sp2 * (1 / nA + 1 / nC))),
        't_s': lam_tron((xA - xC) / sqrt(sA ** 2 + sC ** 2)),
        't_dau': lam_tron(-tq),
        't_var': lam_tron((xA - xC) / (a + c)),
        'tc': tc, 'tc1': tc1, 'tg': tg, 'zc': za2,
        'kq': kl(bac_bo), 'kq_sai': kl(not bac_bo),
        'kq_g': kl(abs(tq) > tg), 'kq_1': kl(tq > tc1), 'kq_z': kl(abs(tq) > za2),
    }
