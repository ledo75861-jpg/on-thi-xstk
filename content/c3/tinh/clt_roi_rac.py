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
    p0, p1, p2, n, k = v['p0'], v['p1'], v['p2'], v['n'], v['k']
    E = p1 + 2 * p2
    V = p1 + 4 * p2 - E * E
    mu, sd = n * E, sqrt(n * V)
    S_ = lambda x: 1 - phi(round(x, 2))
    zz = (k - 0.5 - mu) / sd
    ra = dict(E=so(E), V=so(V), mu=so(mu), sd=so(sd), zz=round(zz, 2), dung=1 - Phi(zz), s_khong=S_((k - mu) / sd), s_nguoc=S_((k + 0.5 - mu) / sd), s_var=S_((k - 0.5 - mu) / (n * V)), s_ex2=S_((k - 0.5 - mu) / sqrt(n * (p1 + 4 * p2))))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
