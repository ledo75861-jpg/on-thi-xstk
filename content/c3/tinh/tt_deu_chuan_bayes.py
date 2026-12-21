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
    a, sd, c = v['a'], v['sd'], v['c']
    w = v['pa'] / 100
    u = round(1 - w, 4)
    k = c / sd
    A = (a - c) / a
    Bx = 2 * (1 - Phi(k))
    d = w * A + u * Bx
    ra = dict(w=w, u=u, k=round(k, 2), A=so(A), Bx=so(Bx), dung=w * A / d, s_tien=w, s_1=w * A / (w * A + u * (1 - Phi(k))), s_b=u * Bx / d, s_giao=w * A)
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
