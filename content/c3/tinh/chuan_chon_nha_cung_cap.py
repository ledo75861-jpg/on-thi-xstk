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
    d = (v['hi'] - v['lo']) / 2
    ka, kb = d / v['sa'], d / v['sb']
    pa, pb = 2 * Phi(ka) - 1, 2 * Phi(kb) - 1
    ca, cb = so(v['ga'] / pa), so(v['gb'] / pb)
    re, dat = ('A', 'B') if ca < cb else ('B', 'A')
    c = {'A': ca, 'B': cb}
    gia = {'A': v['ga'], 'B': v['gb']}
    re_gia = min(gia, key=gia.get)
    khac_gia = 'A' if re_gia == 'A' else 'B'
    nhan = so(gia[dat] * {'A': pa, 'B': pb}[dat])
    f = lambda x, val: f'Công ty {x}, khoảng {val} USD cho 1000 cái dùng được'
    ra = dict(ka=round(ka, 2), kb=round(kb, 2), pa=pa, pb=pb, ca=ca, cb=cb, d=f(re, c[re]), s1=f(dat, c[dat]),
              s2=f(khac_gia, gia[re_gia]), s3=f(dat, nhan), s4='Như nhau, vì hai công ty có cùng độ dày trung bình')
    return {k: (so(x) if isinstance(x, float) else x) for k, x in ra.items() if k in bt}
