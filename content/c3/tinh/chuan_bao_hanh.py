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
    mu, sd, al = v['mu'], v['sd'], v['pt'] / 100
    za = z(al)
    ra = dict(al=al, za=za, dung=mu - za * sd, s_cong=mu + za * sd, s_var=mu - za * sd**2, s_hai=mu - z(al / 2) * sd, s_tl=mu * (1 - al))
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
