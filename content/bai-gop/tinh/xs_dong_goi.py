# Bài gộp hai dây đóng gói: phân phối chuẩn, Bayes, hiệu và tổng biến chuẩn.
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
    h, m1, s1, m2, s2, lo, hi, k, T = (bt[x] for x in ('h', 'm1', 's1', 'm2', 's2', 'lo', 'hi', 'k', 'T'))
    g = 1 - h
    ngoai = lambda m, s: Phi((lo - m) / s) + 1 - Phi((hi - m) / s)
    p1, p2 = ngoai(m1, s1), ngoai(m2, s2)
    p = h * p1 + g * p2
    ph = lambda m, s: tra((lo - m) / s ** 2) + 1 - tra((hi - m) / s ** 2)
    zh = (m1 - m2) / sqrt(s1 ** 2 + s2 ** 2)
    assert abs(zh - round(zh, 2)) < 1e-9, zh
    zh = round(zh, 2)
    zt = (T - k * m1) / (s1 * sqrt(k))
    assert abs(zt - round(zt, 2)) < 1e-9, zt
    zt = round(zt, 2)
    kq = dict(
        g=g, p1=p1, p2=p2, zh=zh, zt=zt, hieu=m1 - m2, sh=sqrt(s1 ** 2 + s2 ** 2), ET=k * m1, sT=s1 * sqrt(k),
        d1=p, s1a=(p1 + p2) / 2, s1b=h * Phi((lo - m1) / s1) + g * Phi((lo - m2) / s2), s1c=h * ph(m1, s1) + g * ph(m2, s2),
        d2=g * p2 / p, s2a=p2, s2b=g, s2c=g * p2, s2d=h * p1 / p,
        d3=Phi(zh), s3a=tra((m1 - m2) / (s1 + s2)), s3b=1 - Phi(zh), s3c=tra((m1 - m2) / (s1 ** 2 + s2 ** 2)),
        d4=1 - Phi(zt), s4a=Phi(zt), s4b=1 - tra((T - k * m1) / (k * s1)), s4c=1 - tra((T - k * m1) / (k * s1 ** 2)),
    )
    return {x: so(v) for x, v in kq.items()}
