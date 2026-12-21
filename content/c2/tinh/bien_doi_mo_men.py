"""Cho E(X), E(X^2); tính V(aX + b)."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    e, e2, a, b = (bt[k] for k in ('e', 'e2', 'a', 'b'))
    v = e2 - e * e
    assert v > 0
    return {'v': so(v), 'dung': so(a * a * v), 'sai_e2': so(a * a * e2), 'sai_a': so(abs(a) * v),
            'sai_b': so(a * a * v + b), 'sai_tru_e': so(a * a * (e2 - e))}
