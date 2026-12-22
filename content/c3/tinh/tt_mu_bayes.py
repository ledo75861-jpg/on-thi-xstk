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
    a = v['pa'] / 100
    b = round(1 - a, 4)
    ma, mb, t, s = v['ma'], v['mb'], v['t'], v['s']
    T = lambda x: a * exp(-x / ma) + b * exp(-x / mb)
    w = a * exp(-t / ma) / T(t)
    ra = dict(a=a, b=b, tong=t + s, dung=T(t + s) / T(t), s_moi=T(s), s_giao=T(t + s), s_tien=(exp(-s / ma) + exp(-s / mb)) / 2, s_a=w)
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
