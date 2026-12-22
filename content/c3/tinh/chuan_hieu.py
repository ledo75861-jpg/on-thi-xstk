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
    m1, m2, v1, v2 = v['m1'], v['m2'], v['v1'], v['v2']
    d, V = m1 - m2, v1 + v2
    sd = sqrt(V)
    ph = lambda x: phi(round(x, 2))
    ra = dict(d=d, v=V, sd=sd, dung=Phi(d / sd), s_cong=ph(d / (sqrt(v1) + sqrt(v2))), s_tru=ph(d / sqrt(abs(v2 - v1))), s_var=ph(d / V), s_bu=1 - Phi(d / sd))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
