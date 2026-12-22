# Bài gộp hệ thống: một khối nối tiếp với hai khối song song, tuổi thọ mũ.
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
    ma, mb, t = (bt[k] for k in ('ma', 'mb', 't'))
    a, b = exp(-t / ma), exp(-t / mb)
    ss = 1 - (1 - b) ** 2
    R = a * ss
    kq = dict(
        a=a, b=b, ss=ss, R=R,
        d1=R, s1a=1 - (1 - a) * (1 - b) ** 2, s1b=a * b * b, s1c=a * b,
        d2=b / ss, s2a=b, s2b=a * b, s2c=b * b / ss,
        d3=(1 - a) / (1 - R), s3a=1 - a, s3b=(1 - a) / ((1 - a) + (1 - b) ** 2), s3c=(1 - b) ** 2 / (1 - R), s3d=(1 - a) * (1 - R),
    )
    return {k: so(v) for k, v in kq.items()}
