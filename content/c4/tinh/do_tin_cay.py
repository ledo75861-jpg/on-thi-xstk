# Độ tin cậy của khoảng đối xứng khi biết eps, sigma, n: gamma = 2 Phi(eps sqrt(n) / sigma) - 1.
from math import sqrt
from bang import phi, lam_tron


def tinh(bt):
    sg, n, eps = bt['sigma'], bt['n'], bt['eps']
    zq = round(eps * sqrt(n) / sg, 2)
    return {
        'zq': zq,
        'phi': phi(zq),
        'conf': lam_tron(2 * phi(zq) - 1),
        'sai_phi': phi(zq),                                    # quên nhân đôi: lấy Phi(z)
        'sai_nua': lam_tron(phi(zq) - 0.5),                    # lấy phần diện tích từ 0 đến z
        'sai_sg': lam_tron(2 * phi(round(eps / sg, 2)) - 1),   # quên nhân sqrt(n)
    }
