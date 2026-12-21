"""X thuộc {-1, 0, 1, 2}, Y = X^2; P(Y = 1) và E(Y)."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    a, b, c, d = bt['a'], bt['b'], bt['c'], bt['d']
    EX = -a + c + 2 * d
    return {'dung': so(a + c), 'sai_mot': so(c), 'sai_am': so(a), 'sai_hieu': so(abs(c - a)),
            'sai_bu': so(1 - a - c)}
