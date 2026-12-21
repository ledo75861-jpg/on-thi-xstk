# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from decimal import Decimal, ROUND_HALF_UP
from bang import z, t, phi, lam_tron


def lam2(x):
    """Làm tròn 2 chữ số thập phân theo quy tắc thông thường (như tra bảng chuẩn)."""
    return float(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))


def tinh(bt):
    a, n = bt['alpha'], bt['n']
    return {
        'bac': n - 1,
        't1': t(a, n - 1),
        'sai_z': z(a),                           # lỗi z-khi-n-nho
        'sai_n': t(a, n),                        # lỗi sai-bac-tu-do (n thay n - 1)
        'sai_a2': t(round(a / 2, 4), n - 1),     # lỗi alpha-2-mot-phia
    }
