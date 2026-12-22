# Bài gộp lỗi máy chủ: Poisson, thời gian chờ mũ, Bayes, xác suất toàn phần với trọng số đã cập nhật.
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
    h, l1, l2, t, s, u, v = (bt[k] for k in ('h', 'l1', 'l2', 't', 's', 'u', 'v'))
    g = 1 - h
    mu = l1 * t
    hai = 1 - exp(-mu) * (1 + mu)
    a, b = h * exp(-l1 * t), g * exp(-l2 * t)
    w = a / (a + b)
    E = lambda x, p, q: p * exp(-l1 * x) + q * exp(-l2 * x)
    kq = dict(
        g=g, mu=mu, w=w, w2=1 - w,
        d1=hai, s1a=1 - exp(-l1) * (1 + l1), s1b=1 - exp(-mu), s1c=exp(-mu) * mu ** 2 / 2,
        d2=exp(-l1 * u / 60), s2a=exp(-l1 * (s + u) / 60), s2b=1 - exp(-l1 * u / 60), s2c=exp(-u / (60 * l1)),
        d3=w, s3a=exp(-l1 * t), s3b=a, s3c=h * exp(-l1) / (h * exp(-l1) + g * exp(-l2)),
        d4=E(v, w, 1 - w), s4a=E(v, h, g), s4b=exp(-(h * l1 + g * l2) * v), s4c=E(t + v, h, g), s4d=exp(-l1 * v),
    )
    return {k: so(x) for k, x in kq.items()}
