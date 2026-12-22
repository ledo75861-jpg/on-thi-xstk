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
    N, M1, M2, n = v['N'], v['M1'], v['M2'], v['n']
    h = lambda M: comb(N - M, n) / comb(N, n)
    a, b = h(M1), h(M2)
    x, y = (1 - M1 / N)**n, (1 - M2 / N)**n
    ra = dict(a1=N - M1, a2=N - M2, dung=a / (a + b), s_a=a, s_nt=x / (x + y), s_nua=0.5, s_ii=b / (a + b))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
