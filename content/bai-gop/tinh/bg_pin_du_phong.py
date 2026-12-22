# Bài gộp pin sạc dự phòng: KTC một phía cho tỷ lệ, kiểm định trung bình mẫu nhỏ với ŝ chưa hiệu chỉnh.
from math import sqrt
from bang import z, t, lam_tron
from kd_chung import kl, dau


def tinh(bt):
    nB, xbB, shB = bt['nB'], bt['xbB'], bt['shB']
    nC, mC, mu0 = bt['nC'], bt['mC'], bt['mu0']
    fC = mC / nC
    seC = sqrt(fC * (1 - fC) / nC)
    za, za2 = z(0.05), z(0.025)
    sB = shB * sqrt(nB / (nB - 1))
    se = sB / sqrt(nB)
    tq = (xbB - mu0) / se
    tc, tc2 = t(0.05, nB - 1), t(0.025, nB - 1)
    bac_bo = tq < -tc
    return {
        'fA': lam_tron(bt['mA'] / bt['nA']), 'fB': lam_tron(bt['mB'] / nB), 'fC': lam_tron(fC),
        'za': za, 'seC': lam_tron(seC),
        'ub': lam_tron(fC + za * seC),
        'ub_a2': lam_tron(fC + za2 * seC),
        'ub_lb': lam_tron(fC - za * seC),
        'ub_can': lam_tron(fC + za * sqrt(fC * (1 - fC)) / nC),
        'sB': lam_tron(sB), 'se': lam_tron(se), 'bac': nB - 1,
        'tqs': lam_tron(tq),
        't_hc': lam_tron((xbB - mu0) / (shB / sqrt(nB))),
        't_s': lam_tron((xbB - mu0) / sB),
        't_dau': lam_tron(-tq),
        't_var': lam_tron((xbB - mu0) / (sB * sB / sqrt(nB))),
        'tc': tc, 'tc2': tc2, 'zc': za,
        'kq': kl(bac_bo), 'kq_sai': kl(not bac_bo),
        'kq_z': kl(tq < -za), 'kq_2': kl(tq < -tc2), 'kq_phai': kl(tq > tc),
        'dau': dau(tq, -tc),
    }
