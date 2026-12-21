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
    n, k = v['n'], v['k']
    p = (v['T'] - v['t']) / v['T']
    mu, sd = n * p, sqrt(n * p * (1 - p))
    S_ = lambda x: 1 - phi(round(x, 2))
    zz = (k - 0.5 - mu) / sd
    ra = dict(p=so(p), mu=so(mu), sd=so(sd), zz=round(zz, 2), dung=1 - Phi(zz), s_khong=S_((k - mu) / sd), s_nguoc=S_((k + 0.5 - mu) / sd), s_bu=Phi(zz), s_var=S_((k - 0.5 - mu) / sd**2))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
