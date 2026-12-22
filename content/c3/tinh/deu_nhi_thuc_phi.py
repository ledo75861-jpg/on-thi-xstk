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
    p = (v['T'] - v['t']) / v['T']
    n, c = v['n'], v['c']
    V = n * p * (1 - p)
    ra = dict(p=so(p), dung=c * c * V, s_c=c * V, s_e=c * n * p, s_v=V, s_sd=c * sqrt(V))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
