# Bài gộp tổng đài: Poisson và thời gian chờ mũ.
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
    lam, u, w = (bt[k] for k in ('lam', 'u', 'w'))
    tb = 60 / lam
    mu = lam * w / 60
    e = exp(-mu)
    kq = dict(
        tb=tb, mu=mu, e=e,
        d2=exp(-lam * u / 60), s2a=1 - exp(-lam * u / 60), s2b=exp(-u / lam), s2c=exp(-u / tb) / tb,
        d3=(1 - e * (1 + mu)) / (1 - e), s3a=1 - e * (1 + mu), s3b=1 - e, s3c=e * mu ** 2 / 2 / (1 - e),
    )
    return {k: so(v) for k, v in kq.items()}
