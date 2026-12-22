from math import comb, exp, factorial, log, sqrt
from bang import lam_tron, phi, z


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def Phi(x):
    """Tra bảng; chỉ nhận z đúng 2 chữ số để người giải không phải làm tròn giữa chừng."""
    assert abs(x - round(x, 2)) < 1e-9, x
    return phi(round(x, 2))


def B(n, p, k):
    return comb(n, k) * p**k * (1 - p)**(n - k)


def Pois(lam, k):
    return exp(-lam) * lam**k / factorial(k)


def tinh(bt):
    v = dict(bt)
    ra = {}
    n, b, lo, hi = v['n'], v['b'], v['lo'], v['hi']
    mu = b / 2
    se = sqrt(b * b / 12 / n)
    z1, z2 = (lo - mu) / se, (hi - mu) / se
    ra = dict(mu=mu, se=se, z1=round(z1, 2), z2=round(z2, 2), dung=Phi(z2) - Phi(z1))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
