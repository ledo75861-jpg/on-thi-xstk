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
    n, p, k = v['n'], v['p'], v['k']
    ra = dict(q=1 - p, m=n - k, dung=B(n, p, k), s_khong_c=p**k * (1 - p)**(n - k), s_dao=B(n, 1 - p, k),
              s_tich_luy=sum(B(n, p, i) for i in range(k + 1)), s_khong_q=comb(n, k) * p**k)
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
