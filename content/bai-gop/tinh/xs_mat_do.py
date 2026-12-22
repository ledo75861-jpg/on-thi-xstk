# Bài gộp hàm mật độ đa thức: hằng số, phương sai, xác suất có điều kiện, Bernoulli.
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
    a, b, c, n, j = (bt[k] for k in ('a', 'b', 'c', 'n', 'j'))
    F = lambda x: 0 if x <= 0 else 4 * x ** 3 / a ** 3 - 3 * x ** 4 / a ** 4
    S = lambda x: 1 - F(x)
    EX = 3 * a / 5
    V = a ** 2 / 25
    p = S(b)
    B = lambda p, k: comb(n, k) * p ** k * (1 - p) ** (n - k)
    kq = dict(
        a4=a ** 4, EX=EX, EX2=V + EX ** 2, Sb=p, Sc=S(c),
        d1=12 / a ** 4, s1a=3 / a ** 4, s1b=4 / a ** 4, s1c=20 / a ** 5,
        d2=V, s2a=V + EX ** 2, s2b=EX, s2c=a / 5,
        d3=S(c) / S(b), s3a=S(c), s3b=(S(b) - S(c)) / S(b), s3c=S(c - b),
        d4=B(p, j), s4a=B(1 - p, j), s4b=p ** j * (1 - p) ** (n - j), s4c=sum(B(p, k) for k in range(j, n + 1)),
    )
    return {k: so(v) for k, v in kq.items()}
