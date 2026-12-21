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
    mu, sd, a, b = v['mu'], v['sd'], v['a'], v['b']
    z1, z2 = (a - mu) / sd, (b - mu) / sd
    P = Phi(z2) - Phi(z1)
    V = sd * sd
    p2 = phi(round((b - mu) / V, 2)) - phi(round((a - mu) / V, 2))
    ra = dict(z1=round(z1, 2), z2=round(z2, 2), dung=P, s_var=p2, s_tru=abs(Phi(z2) - Phi(-z1)), s_b=Phi(z2), s_bu=1 - P)
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
