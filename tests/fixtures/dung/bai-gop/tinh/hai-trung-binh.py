from math import sqrt
from bang import t, lam_tron


def tinh(bt):
    n, xb, s, mu0 = bt['n'], bt['xb'], bt['s'], bt['mu0']
    se = s / sqrt(n)
    tq = (xb - mu0) / se
    tt = t(0.05, n - 1)
    return {
        'tqs': lam_tron(tq),
        'sai_s': lam_tron((xb - mu0) / s),
        'sai_n': lam_tron((xb - mu0) / (s / sqrt(n - 1))),
        'sai_nguoc': lam_tron((mu0 - xb) / se),
        'sai_sq': lam_tron((xb - mu0) / (s * s / n)),
        'ttra': tt,
        'bac': n - 1,
    }
