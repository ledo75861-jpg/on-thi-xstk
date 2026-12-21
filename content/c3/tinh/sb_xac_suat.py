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
    N, M, n, k = v['N'], v['M'], v['n'], v['k']
    H = lambda i: comb(M, i) * comb(N - M, n - i) / comb(N, n)
    ra = dict(t=N - M, m=n - k, dung=H(k), s_nt=B(n, M / N, k), s_thieu=comb(M, k) / comb(N, n), s_0=H(0), s_tl=sum(H(i) for i in range(k + 1)))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
