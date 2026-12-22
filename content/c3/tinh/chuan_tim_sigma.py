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
    mu, c, d, al = v['mu'], v['c'], v['d'], v['pt'] / 100
    za = z(al)
    sd = (c - mu) / za
    ph = lambda x: phi(round(x, 2))
    k = (d - mu) / sd
    ra = dict(al=al, za=za, sd=so(sd), zd=round(k, 2), dung=Phi(k), s_bu=1 - Phi(k), s_var=ph((d - mu) / sd**2), s_hai=ph((d - mu) / ((c - mu) / z(al / 2))), s_c=ph((d - mu) / (c - mu)))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
