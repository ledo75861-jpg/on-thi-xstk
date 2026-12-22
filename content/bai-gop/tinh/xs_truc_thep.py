# Bài gộp đường kính trục: tìm độ lệch chuẩn, xác suất có điều kiện, nhị thức.
# Phương án sai tính từ đúng lỗi ghi trong bài; bảng chuẩn tra bằng tools/tinh/bang.py.
from math import comb, exp, factorial, sqrt
from bang import lam_tron, phi


def so(x):
    if isinstance(x, str):
        return x
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def Phi(z):
    """Tra bảng; z phải đúng 2 chữ số để người giải không phải làm tròn giữa chừng."""
    assert abs(z - round(z, 2)) < 1e-9, z
    return phi(round(z, 2))


def tra(z):
    """Tra bảng cho phương án sai: người làm sai làm tròn z 2 chữ số rồi tra."""
    return phi(round(z, 2))

def tinh(bt):
    mu, c, z0, r, e, d, n = (bt[k] for k in ('mu', 'c', 'z0', 'r', 'e', 'd', 'n'))
    assert abs(1 - Phi(z0) - r) < 1e-9, (z0, r)
    sd = (c - mu) / z0
    lo, hi = mu - e, mu + e
    Z = lambda x: (x - mu) / sd
    trong = Phi(Z(hi)) - Phi(Z(lo))
    tren = Phi(Z(hi)) - Phi(Z(d))
    B = lambda p, k: comb(n, k) * p ** k * (1 - p) ** (n - k)
    kq = dict(
        sd=sd, lo=lo, hi=hi, ze=Z(hi), zd=Z(d), trong=trong, tren=tren,
        d1=sd, s1a=(c - mu) * z0, s1b=sd ** 2, s1c=c - mu,
        d2=tren / trong, s2a=1 - Phi(Z(d)), s2b=tren, s2c=(1 - Phi(Z(d))) / trong,
        d3=B(trong, n) + B(trong, n - 1), s3a=trong ** n, s3b=B(trong, n - 1), s3c=trong ** (n - 1),
    )
    return {k: so(v) for k, v in kq.items()}
