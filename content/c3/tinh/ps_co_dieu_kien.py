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
    l, k = v['lam'], v['k']
    P, P0 = Pois(l, k), Pois(l, 0)
    ge = 1 - sum(Pois(l, i) for i in range(k))
    ra = dict(dung=P / (1 - P0), s_p=P, s_nhan=P * (1 - P0), s_ge=ge / (1 - P0), s_dk=1 - P0)
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
