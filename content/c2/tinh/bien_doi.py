"""Cho E(X), V(X); tính V(aX + b)."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    V, a, b = bt['V'], bt['a'], bt['b']
    return {'dung': so(a * a * V), 'sai_a': so(abs(a) * V), 'sai_cong_b': so(a * a * V + b),
            'sai_tuyen': so(a * V + b), 'sai_bb': so(a * a * V + b * b)}
