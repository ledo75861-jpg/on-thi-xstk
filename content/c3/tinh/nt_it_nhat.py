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
    n, p = v['n'], v['p']
    P = [B(n, p, i) for i in range(n + 1)]
    ra = dict(q=1 - p, m=n - 1, dung=1 - P[0] - P[1], s_bu3=1 - sum(P[:3]), s_dung2=P[2], s_bu1=1 - P[0], s_nho=P[0] + P[1])
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
