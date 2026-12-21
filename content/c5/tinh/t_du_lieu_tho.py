# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, t, lam_tron


def thong_ke(bt):
    """Đọc dữ liệu thô 'a; b; c' rồi tính n, x̄, s (chia n − 1), ŝ (chia n)."""
    xs = [float(v) for v in str(bt['du_lieu']).split(';')]
    n = len(xs)
    xb = sum(xs) / n
    sxx = sum((x - xb) ** 2 for x in xs)
    return n, xb, sqrt(sxx / (n - 1)), sqrt(sxx / n)


def tinh(bt):
    mu0 = bt['mu0']
    n, xb, s, sh = thong_ke(bt)
    d = xb - mu0
    return {
        'n': n,
        'xb': lam_tron(xb),
        's': lam_tron(s),
        'tqs': lam_tron(d / (s / sqrt(n))),
        'sai_s': lam_tron(d / s),                      # lỗi s-thay-se
        'sai_hc': lam_tron(d / (sh / sqrt(n))),        # dùng độ lệch chuẩn chia n
        'sai_n1': lam_tron(d / (s / sqrt(n - 1))),     # dùng √(n−1) thay √n
        'sai_dau': lam_tron(-d / (s / sqrt(n))),       # lỗi sai-chieu-h1
    }
