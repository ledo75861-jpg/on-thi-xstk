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
    k = v['e'] / v['sd']
    n = v['n']
    p = 2 * (1 - Phi(k))
    f = lambda p: 1 - (1 - p)**n - n * p * (1 - p)**(n - 1)
    ra = dict(k=round(k, 2), p=so(p), m=n - 1, dung=f(p), s_1ph=f(1 - Phi(k)), s_1=1 - (1 - p)**n, s_2=B(n, p, 2), s_dat=f(1 - p))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
