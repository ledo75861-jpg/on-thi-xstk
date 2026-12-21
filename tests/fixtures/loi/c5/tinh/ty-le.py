from math import sqrt
from bang import z, lam_tron


def tinh(bt):
    n, x, p0 = bt['n'], bt['x'], bt['p0']
    f = x / n
    se0 = sqrt(p0 * (1 - p0) / n)
    sef = sqrt(f * (1 - f) / n)
    return {
        'f': lam_tron(f),
        'zqs': lam_tron((f - p0) / se0),
        'sai_f': lam_tron((f - p0) / sef),
        'sai_khong_can': lam_tron((f - p0) / sqrt(p0 * (1 - p0))),
        'sai_dau': lam_tron((p0 - f) / se0),
        'sai_hieu': lam_tron(f - p0),
        'z_tra': z(0.05),
    }
