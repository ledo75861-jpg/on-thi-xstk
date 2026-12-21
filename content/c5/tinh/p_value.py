# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from decimal import Decimal, ROUND_HALF_UP
from bang import z, t, phi, lam_tron


def lam2(x):
    """Làm tròn 2 chữ số thập phân theo quy tắc thông thường (như tra bảng chuẩn)."""
    return float(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))


def tinh(bt):
    zz = bt['z']
    a = lam2(abs(zz))
    p1 = 1 - phi(a)
    return {
        'phi_z': phi(a),
        'p_mot': lam_tron(p1),
        'p_hai': lam_tron(2 * p1),
        'sai_phi': phi(a),                       # lấy diện tích bên trái
        'sai_nua': lam_tron(p1 / 2),             # chia đôi thay vì nhân đôi
    }
