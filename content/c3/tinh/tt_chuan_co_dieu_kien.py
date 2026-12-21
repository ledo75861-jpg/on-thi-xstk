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
    mu, sd, a, k = v['mu'], v['sd'], v['a'], v['k']
    S_ = lambda x: 1 - phi(round((x - mu) / sd, 2))
    for x in (a, a + k, k):
        assert abs((x - mu) / sd * 100 - round((x - mu) / sd * 100)) < 1e-9
    pa, pt = so(S_(a)), so(S_(a + k))
    ra = dict(tong=a + k, pa=pa, dung=pt / pa, s_nho=S_(k), s_giao=pt, s_nhan=pt * pa, s_bu=1 - pt / pa)
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
