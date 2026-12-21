# Giá trị x̄ nhỏ nhất để bác bỏ H0 khi H1: μ > μ0, đã biết σ.
from math import sqrt
from bang import z, lam_tron


def tinh(bt):
    mu0, sg, n, a = bt['mu0'], bt['sigma'], bt['n'], bt['alpha']
    za, za2, se = z(a), z(round(a / 2, 4)), sg / sqrt(n)
    return {
        'za': za,
        'ng': lam_tron(mu0 + za * se),
        'sai_a2': lam_tron(mu0 + za2 * se),
        'sai_s': lam_tron(mu0 + za * sg),
        'sai_tru': lam_tron(mu0 - za * se),
    }
