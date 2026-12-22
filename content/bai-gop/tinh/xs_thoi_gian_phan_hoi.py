# Bài gộp thời gian phản hồi: hàm phân phối lũy thừa, điều kiện, phương sai, giới hạn trung tâm.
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
    a, b, c, n, d = (bt[k] for k in ('a', 'b', 'c', 'n', 'd'))
    S = lambda x: (a / x) ** 3 if x > a else 1
    EX, EX2 = 1.5 * a, 3 * a * a
    V = EX2 - EX ** 2
    sd = sqrt(V)
    se = sd / sqrt(n)
    z = (d - EX) / se
    assert abs(z - round(z, 2)) < 1e-9, z
    z = round(z, 2)
    kq = dict(
        EX=EX, EX2=EX2, se=se, z=z,
        d1=a * 2 ** (1 / 3), s1a=EX, s1b=2 * a, s1c=a * 2 ** (1 / 4),
        d2=S(c) / S(b), s2a=S(c), s2b=S(b) - S(c), s2c=b / c,
        d3=V, s3a=EX2, s3b=sd, s3c=EX2 - EX,
        d4=1 - Phi(z), s4a=Phi(z), s4b=1 - tra((d - EX) / sd), s4c=S(d),
    )
    return {k: so(v) for k, v in kq.items()}
