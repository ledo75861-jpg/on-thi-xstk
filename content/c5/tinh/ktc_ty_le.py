# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from decimal import Decimal, ROUND_HALF_UP
from bang import z, t, phi, lam_tron


def lam2(x):
    """Làm tròn 2 chữ số thập phân theo quy tắc thông thường (như tra bảng chuẩn)."""
    return float(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))


def tinh(bt):
    n, x, p0, c = bt['n'], bt['x'], bt['p0'], bt['conf']
    a = round(1 - c, 4)
    za2, za = z(round(a / 2, 4)), z(a)
    f = x / n
    se = sqrt(f * (1 - f) / n)
    return {
        'f': lam_tron(f),
        'za': za,
        'za2': za2,
        'eps': lam_tron(za2 * se),
        'can_duoi': lam_tron(f - za2 * se),
        'can_tren': lam_tron(f + za2 * se),
        'tam_tren': lam_tron(p0 + za2 * se), 'p0_tren': lam_tron(f + za2 * sqrt(p0 * (1 - p0) / n)), 'za_tren': lam_tron(f + za * se),
        'sai_tam': lam_tron(p0 - za2 * se),                       # lỗi tam-p0
        'sai_p0': lam_tron(f - za2 * sqrt(p0 * (1 - p0) / n)),    # dùng p0 trong căn
        'sai_za': lam_tron(f - za * se),                          # tra alpha thay alpha/2
    }
