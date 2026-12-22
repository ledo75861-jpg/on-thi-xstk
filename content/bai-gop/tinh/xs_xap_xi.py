# Bài gộp xấp xỉ nhị thức: Poisson khi hiếm, chuẩn có hiệu chỉnh liên tục.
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
    n1, p1, j, n2, p2, k = (bt[x] for x in ('n1', 'p1', 'j', 'n2', 'p2', 'k'))
    lam = n1 * p1
    P = lambda i: exp(-lam) * lam ** i / factorial(i)
    mu, vv = n2 * p2, n2 * p2 * (1 - p2)
    sd = sqrt(vv)
    z = (k - 0.5 - mu) / sd
    assert abs(z - round(z, 2)) < 1e-9, z
    z = round(z, 2)
    kq = dict(
        lam=lam, mu=mu, sd=sd, vv=vv, z=z, k5=k - 0.5,
        d2=sum(P(i) for i in range(j + 1)), s2a=sum(P(i) for i in range(j)), s2b=P(j), s2c=1 - sum(P(i) for i in range(j + 1)),
        d3=1 - Phi(z), s3a=1 - tra((k - mu) / sd), s3b=1 - tra((k + 0.5 - mu) / sd), s3c=1 - tra((k - 0.5 - mu) / vv),
    )
    return {x: so(v) for x, v in kq.items()}
