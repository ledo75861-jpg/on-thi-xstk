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
    m, n, c = v['m'], v['n'], v['c']
    k = (c - m) / (m / sqrt(n))
    ph = lambda x: phi(round(x, 2))
    ra = dict(se=so(m / sqrt(n)), k=round(k, 2), dung=1 - Phi(k), s_mot=exp(-c / m), s_var=1 - ph((c - m) / (m * m / sqrt(n))), s_can=1 - ph((c - m) / sqrt(m / n)), s_bu=Phi(k))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
