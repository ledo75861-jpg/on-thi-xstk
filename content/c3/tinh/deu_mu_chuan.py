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
    a, b, c = v['a'] / 100, v['b'] / 100, v['c'] / 100
    L, m, mu, t = v['L'], v['m'], v['mu'], v['t']
    sd = round(sqrt(v['vv']), 4)
    pa, pb, k = (L - t) / L, exp(-t / m), (t - mu) / sd
    pc = 1 - Phi(k)
    tong = lambda x, y, w: a * x + b * y + c * w
    ra = dict(k=round(k, 2), pa=so(pa), pc=so(pc), dung=tong(pa, pb, pc), s_deu=(pa + pb + pc) / 3, s_lam=tong(pa, exp(-t * m), pc), s_c=tong(pa, pb, Phi(k)), s_a=tong(t / L, pb, pc))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
