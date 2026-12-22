# Bài gộp ba xưởng. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, t, lam_tron


def kl(bac_bo):
    return 'bác bỏ' if bac_bo else 'chưa bác bỏ'


def tinh(bt):
    nA, xbA, sA, xA = bt['nA'], bt['xbA'], bt['sA'], bt['xA']
    nB, xbB, sB, xB = bt['nB'], bt['xbB'], bt['sB'], bt['xB']
    nC, xC = bt['nC'], bt['xC']
    mu0, p0 = bt['mu0'], bt['p0']
    d = xbB - mu0
    tq = d / (sB / sqrt(nB))
    tc, zc, tc2 = t(0.05, nB - 1), z(0.05), t(0.025, nB - 1)
    fC, fB = xC / nC, xB / nB
    se0 = sqrt(p0 * (1 - p0) / nC)
    return {
        'fA': lam_tron(xA / nA), 'fB': lam_tron(fB), 'fC': lam_tron(fC), 'bacB': nB - 1,
        'tqs': lam_tron(tq),
        'sai_s': lam_tron(d / sB),
        'sai_var': lam_tron(d / (sB * sB / sqrt(nB))),
        'sai_dau': lam_tron(-tq),
        'sai_A': lam_tron((xbA - mu0) / (sA / sqrt(nA))),
        'zC': lam_tron((fC - p0) / se0),
        'zC_f': lam_tron((fC - p0) / sqrt(fC * (1 - fC) / nC)),
        'zC_can': lam_tron((fC - p0) / sqrt(p0 * (1 - p0))),
        'zC_B': lam_tron((fB - p0) / sqrt(p0 * (1 - p0) / nB)),
        'tc': tc, 'zc': zc, 'tc2': tc2,
        'kq': kl(tq < -tc), 'kq_sai': kl(not tq < -tc), 'kq_z': kl(tq < -zc),
        'kq_2': kl(tq < -tc2), 'kq_phai': kl(tq > tc), 'dau': '<' if tq < -tc else '>',
    }
