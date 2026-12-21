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
        'za2': za2,
        'za': za,
        'eps': lam_tron(za2 * se),
        'can_tren': lam_tron(xb + za2 * se),
        'can_duoi': lam_tron(xb - za2 * se),
        'tam_duoi': lam_tron(mu0 - za2 * se), 'za_duoi': lam_tron(xb - za * se), 's_duoi': lam_tron(xb - za2 * sg),
        'sai_tam': lam_tron(mu0 + za2 * se),     # lỗi tam-p0: tâm ở mu0
        'sai_za': lam_tron(xb + za * se),        # lỗi alpha-mot-phia-hai-phia: tra alpha thay alpha/2
        'sai_s': lam_tron(xb + za2 * sg),        # lỗi s-thay-se
    }
