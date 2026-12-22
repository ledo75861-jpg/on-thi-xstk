# Bài gộp hai hộp linh kiện: siêu bội, Bayes, lấy thêm từ hộp đã chọn.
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
    h, N, M1, M2, n = (bt[k] for k in ('h', 'N', 'M1', 'M2', 'n'))
    g = 1 - h
    H = lambda M: comb(M, 1) * comb(N - M, n - 1) / comb(N, n)
    B = lambda M: n * (M / N) * (1 - M / N) ** (n - 1)
    H1, H2 = H(M1), H(M2)
    p = h * H1 + g * H2
    w = h * H1 / p
    kq = dict(
        g=g, H1=H1, H2=H2, w=w, w2=1 - w, con=N - n, pi=M1 / N, tb=n * M1 / N,
        d2=p, s2a=h * B(M1) + g * B(M2), s2b=(H1 + H2) / 2, s2c=H1,
        d3=w, s3a=H1, s3b=h, s3c=h * H1,
        d4=w * (M1 - 1) / (N - n) + (1 - w) * (M2 - 1) / (N - n),
        s4a=h * (M1 - 1) / (N - n) + g * (M2 - 1) / (N - n),
        s4b=w * M1 / N + (1 - w) * M2 / N,
        s4c=w * M1 / (N - n) + (1 - w) * M2 / (N - n),
    )
    return {k: so(v) for k, v in kq.items()}
