# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from decimal import Decimal, ROUND_HALF_UP
from bang import z, t, phi, lam_tron


def lam2(x):
    """Làm tròn 2 chữ số thập phân theo quy tắc thông thường (như tra bảng chuẩn)."""
    return float(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))


def tinh(bt):
    a = bt['alpha']
    return {
        'z1': z(a),
        'sai_a2': z(round(a / 2, 4)),      # lỗi alpha-2-mot-phia
        'sai_am': -z(a),                   # đảo phía
        'sai_tin': round(1 - a, 4),        # lấy độ tin cậy làm giá trị tới hạn
    }
