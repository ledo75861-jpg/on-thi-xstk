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
    a, b, c = v['a'], v['b'], v['c']
    za, zb = (c - 50) / 0.2, (c - 50) / 0.1
    pa, pb = 1 - Phi(za), 1 - Phi(zb)
    ra = dict(za=round(za, 2), zb=round(zb, 2), pa=so(pa), pb=so(pb), t=a + b, dung=(a * pa + b * pb) / (a + b))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
