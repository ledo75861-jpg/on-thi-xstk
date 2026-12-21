# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from decimal import Decimal, ROUND_HALF_UP
from bang import z, t, phi, lam_tron


def lam2(x):
    """Làm tròn 2 chữ số thập phân theo quy tắc thông thường (như tra bảng chuẩn)."""
    return float(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))


def tinh(bt):
    n, xb, mu0, s = bt['n'], bt['xb'], bt['mu0'], bt['s']
    d = xb - mu0
    return {
        'bac': n - 1,
        'se': lam_tron(s / sqrt(n)),
        'tqs': lam_tron(d / (s / sqrt(n))),
        'sai_s': lam_tron(d / s),                       # lỗi s-thay-se
        'sai_var': lam_tron(d / (s * s / sqrt(n))),     # dùng s^2 thay s
        'sai_n1': lam_tron(d / (s / sqrt(n - 1))),
        'sai_dau': lam_tron(-d / (s / sqrt(n))),
    }
