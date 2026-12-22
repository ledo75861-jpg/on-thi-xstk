# Bài gộp ứng dụng gọi xe: hai trung bình mẫu lớn (một phía trái), cận dưới một phía cho hiệu tỷ lệ.
from math import sqrt
from bang import z, lam_tron
from kd_luyen import kl


def tinh(bt):
    nA, xA, sA, mA = bt['nA'], bt['xbA'], bt['sA'], bt['mA']
    nB, xB, sB = bt['nB'], bt['xbB'], bt['sB']
    nC, mC = bt['nC'], bt['mC']
    za, za2 = z(0.05), z(0.025)
    fA, fC = mA / nA, mC / nC
    se_p = sqrt(fA * (1 - fA) / nA + fC * (1 - fC) / nC)
    se_cong = sqrt(fA * (1 - fA) / nA) + sqrt(fC * (1 - fC) / nC)
    d = xB - xA
    se = sqrt(sA ** 2 / nA + sB ** 2 / nB)
    zq = d / se
    z_s = d / sqrt(sA ** 2 + sB ** 2)
    z_w = d / (sA / sqrt(nA) + sB / sqrt(nB))
    bac_bo = zq < -za
    return {
        'lb': lam_tron(fA - fC - za * se_p),
        'lb_a2': lam_tron(fA - fC - za2 * se_p),
        'lb_w': lam_tron(fA - fC - za * se_cong),
        'ub': lam_tron(fA - fC + za * se_p),
        'zqs': lam_tron(zq), 'z_s': lam_tron(z_s), 'z_w': lam_tron(z_w), 'z_dau': lam_tron(-zq),
        'za': za,
        'kq': kl(bac_bo), 'kq_sai': kl(not bac_bo),
        'kq_s': kl(z_s < -za), 'kq_w': kl(z_w < -za), 'kq_dau': kl(-zq < -za),
    }
