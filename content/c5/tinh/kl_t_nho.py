# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from decimal import Decimal, ROUND_HALF_UP
from bang import z, t, phi, lam_tron


def lam2(x):
    """Làm tròn 2 chữ số thập phân theo quy tắc thông thường (như tra bảng chuẩn)."""
    return float(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))


def tinh(bt):
    n, xb, mu0, s = bt['n'], bt['xb'], bt['mu0'], bt['s']
    return {
        'bac': n - 1,
        'tqs': lam_tron((xb - mu0) / (s / sqrt(n))),
        'zc': z(0.05),           # lỗi z-khi-n-nho
        'tc': t(0.05, n - 1),
    }
