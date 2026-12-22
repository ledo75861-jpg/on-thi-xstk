# Bài gộp bảng đồng thời ngày mưa và số đơn giao trễ.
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
    p00, p01, p02, p10, p11, p12, a, b = (bt[k] for k in ('p00', 'p01', 'p02', 'p10', 'p11', 'p12', 'a', 'b'))
    assert abs(p00 + p01 + p02 + p10 + p11 + p12 - 1) < 1e-9
    px1 = p10 + p11 + p12
    qy = (p00 + p10, p01 + p11, p02 + p12)
    EY = qy[1] + 2 * qy[2]
    VY = qy[1] + 4 * qy[2] - EY ** 2
    VX = px1 * (1 - px1)
    cov = p11 + 2 * p12 - px1 * EY
    E1 = (p11 + 2 * p12) / px1
    kq = dict(
        px1=px1, EY=EY, VY=VY, VX=VX, cov=cov,
        d2=E1, s2a=p11 + 2 * p12, s2b=EY, s2c=px1 / (qy[1] + qy[2]),
        d3=a * a * VY + b * b * VX - 2 * a * b * cov,
        s3a=a * a * VY + b * b * VX, s3b=a * a * VY + b * b * VX + 2 * a * b * cov, s3c=a * a * VY - b * b * VX,
    )
    return {k: so(v) for k, v in kq.items()}
