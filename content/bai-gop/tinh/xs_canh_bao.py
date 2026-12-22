# Bài gộp bảng đồng thời: hiệp phương sai, phương sai có điều kiện, nhị thức có điều kiện, giới hạn trung tâm.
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
    p00, p01, p02, p10, p11, n, m, d = (bt[k] for k in ('p00', 'p01', 'p02', 'p10', 'p11', 'n', 'm', 'd'))
    p12 = 1 - (p00 + p01 + p02 + p10 + p11)
    px1 = p10 + p11 + p12
    qy = (p00 + p10, p01 + p11, p02 + p12)
    EY = qy[1] + 2 * qy[2]
    EY2 = qy[1] + 4 * qy[2]
    VY = EY2 - EY ** 2
    sdy = sqrt(VY)
    EXY = p11 + 2 * p12
    cov = EXY - px1 * EY
    R = cov / sqrt(px1 * (1 - px1) * VY)
    khuyet = p11 - (p10 + p11) * (p01 + p11 + 2 * p02)
    E1 = (p11 + 2 * p12) / px1
    E12 = (p11 + 4 * p12) / px1
    q = 1 - px1
    co1 = 1 - q ** m
    it2 = co1 - m * px1 * q ** (m - 1)
    z = (d - EY) / (sdy / sqrt(100))
    assert abs(z - round(z, 2)) < 1e-9, z
    z = round(z, 2)
    kq = dict(
        c=p12, px1=px1, EY=EY, VY=VY, sdy=sdy, EXY=EXY, E1=E1, E12=E12, z=z,
        d1=cov, s1a=EXY, s1b=khuyet, s1c=R,
        d2=E12 - E1 ** 2, s2a=E12, s2b=VY, s2c=(p11 + 4 * p12) - (p11 + 2 * p12) ** 2,
        d3=it2 / co1, s3a=it2, s3b=comb(m, 2) * px1 ** 2 * q ** (m - 2) / co1, s3c=1 - q ** (m - 1),
        d4=1 - Phi(z), s4a=Phi(z), s4b=1 - tra((d - EY) / sdy), s4c=1 - tra((d - EY) / (VY / sqrt(100))),
        s4d=sum(qy[i] for i in (1, 2) if i > d),
    )
    return {k: so(v) for k, v in kq.items()}
