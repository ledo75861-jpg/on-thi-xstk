# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from decimal import Decimal, ROUND_HALF_UP
from bang import z, t, phi, lam_tron


def lam2(x):
    """Làm tròn 2 chữ số thập phân theo quy tắc thông thường (như tra bảng chuẩn)."""
    return float(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))


def tinh(bt):
    n, x, p0 = bt['n'], bt['x'], bt['p0']
    f = x / n
    se0 = sqrt(p0 * (1 - p0) / n)
    zq = (f - p0) / se0
    return {
        'f': lam_tron(f),
        'zqs': lam_tron(zq),
        'zf': lam_tron((f - p0) / sqrt(f * (1 - f) / n)),    # lỗi f-thay-p0
        'z1': z(0.05),
        'z2': z(0.025),
        'pv': lam_tron(1 - phi(lam2(zq))),
    }
