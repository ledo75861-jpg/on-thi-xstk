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
    return {
        'f': lam_tron(f),
        'se0': lam_tron(se0),
        'zqs': lam_tron((f - p0) / se0),
        'sai_f': lam_tron((f - p0) / sqrt(f * (1 - f) / n)),              # lỗi f-thay-p0
        'sai_khong_can': lam_tron((f - p0) / sqrt(p0 * (1 - p0))),       # quên chia n trong căn
        'sai_dau': lam_tron((p0 - f) / se0),                              # đảo hiệu
        'sai_hieu': lam_tron(f - p0),                                     # chưa chia sai số chuẩn
    }
