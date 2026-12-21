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
    sd, g = v['sd'], v['g'] / 100
    al = round(1 - g, 4)
    za = z(round(al / 2, 4))
    ra = dict(al=al, nua=round(al / 2, 4), za=za, dung=za * sd, s_mot=z(al) * sd, s_var=za * sd**2, s_tl=g * sd, s_hai=2 * za * sd)
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
