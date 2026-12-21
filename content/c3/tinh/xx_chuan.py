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
    n, p, k = v['n'], v['p'], v['k']
    mu, V = n * p, n * p * (1 - p)
    sd = sqrt(V)
    S_ = lambda x: 1 - phi(round(x, 2))
    zz = (k - 0.5 - mu) / sd
    Phi(zz)
    ra = dict(mu=mu, sd=sd, zz=round(zz, 2), dung=S_(zz), s_khong=S_((k - mu) / sd), s_nguoc=S_((k + 0.5 - mu) / sd), s_bu=phi(round(zz, 2)), s_var=S_((k - 0.5 - mu) / V))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
