# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from decimal import Decimal, ROUND_HALF_UP
from bang import z, t, phi, lam_tron


def lam2(x):
    """Làm tròn 2 chữ số thập phân theo quy tắc thông thường (như tra bảng chuẩn)."""
    return float(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))


def tinh(bt):
    n, xb, sg, mu0, c = bt['n'], bt['xb'], bt['sigma'], bt['mu0'], bt['conf']
    a = round(1 - c, 4)
    za2, za = z(round(a / 2, 4)), z(a)
    se = sg / sqrt(n)
    return {
        'za': za,
        'za2': za2,
        'can_tren': lam_tron(xb + za * se),
        'sai_a2': lam_tron(xb + za2 * se),       # lỗi alpha-2-mot-phia
        'sai_duoi': lam_tron(xb - za * se),      # nhầm cận dưới
        'sai_s': lam_tron(xb + za * sg),         # lỗi s-thay-se
        'sai_tam': lam_tron(mu0 + za * se),      # lỗi tam-p0
    }
