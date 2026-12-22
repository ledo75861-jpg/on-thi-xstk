# Bài gộp tốc độ tải: kiểm định trung bình hai phía mẫu lớn, cỡ mẫu đo thêm cho khoảng tin cậy tỷ lệ.
from math import sqrt, ceil
from bang import z, lam_tron
from kd_chung import kl


def tinh(bt):
    nB, xbB, sB, mu0 = bt['nB'], bt['xbB'], bt['sB'], bt['mu0']
    nC, mC, c, e = bt['nC'], bt['mC'], bt['conf'], bt['e']
    a = round(1 - c, 4)
    za2, za = z(round(a / 2, 4)), z(a)
    fC = mC / nC
    can = lambda zz, pq, ee: ceil(zz * zz * pq / ee ** 2)
    se = sB / sqrt(nB)
    zq = (xbB - mu0) / se
    z025 = z(0.025)
    z_s = (xbB - mu0) / sB
    z_can = (xbB - mu0) / (sB / nB)
    return {
        'fA': lam_tron(bt['mA'] / bt['nA']), 'fB': lam_tron(bt['mB'] / nB), 'fC': lam_tron(fC),
        'pct': round(c * 100), 'za2': za2,
        'n_tong': can(za2, fC * (1 - fC), e),
        'them': can(za2, fC * (1 - fC), e) - nC,
        'them_14': can(za2, 0.25, e) - nC,
        'them_za': can(za, fC * (1 - fC), e) - nC,
        'them_dai': can(za2, fC * (1 - fC), e / 2) - nC,
        'se': lam_tron(se),
        'zqs': lam_tron(zq), 'z_s': lam_tron(z_s), 'z_can': lam_tron(z_can), 'z_dau': lam_tron(-zq),
        'z025': z025,
        'kq': kl(abs(zq) > z025), 'kq_sai': kl(not abs(zq) > z025),
        'kq_s': kl(abs(z_s) > z025), 'kq_can': kl(abs(z_can) > z025),
    }
