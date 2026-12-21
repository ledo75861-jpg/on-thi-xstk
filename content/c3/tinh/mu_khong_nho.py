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
    m, a, k = v['m'], v['a'], v['k']
    S_ = lambda x: exp(-x / m)
    ra = dict(dung=S_(k), s_tong=S_(a + k), s_a=S_(a), s_bu=1 - S_(k), s_nhan=S_(a + k) * S_(a))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
