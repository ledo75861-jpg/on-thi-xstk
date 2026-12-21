"""f(x) = m/x^(m+1) với x >= 1: p = P(X > t) = t^-m; ít nhất 2 trong n vật vượt t."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    m, t, n = bt['m'], bt['t'], bt['n']
    p = t ** -m
    q = 1 - p
    P0, P1 = q ** n, n * p * q ** (n - 1)
    return {'p': so(p), 'm1': m + 1, 'dung': so(1 - P0 - P1), 'sai_it_nhat_1': so(1 - P0), 'sai_dung_2': so(n * (n - 1) / 2 * p * p * q ** (n - 2)),
            'sai_p2': so(p * p), 'sai_dao_p': so(1 - p ** n - n * q * p ** (n - 1))}
