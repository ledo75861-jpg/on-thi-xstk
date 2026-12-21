# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from decimal import Decimal, ROUND_HALF_UP
from bang import z, t, phi, lam_tron


def lam2(x):
    """Làm tròn 2 chữ số thập phân theo quy tắc thông thường (như tra bảng chuẩn)."""
    return float(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))


def tinh(bt):
    n, xb, mu0, sg = bt['n'], bt['xb'], bt['mu0'], bt['sigma']
    d = xb - mu0
    return {
        'se': lam_tron(sg / sqrt(n)),
        'zqs': lam_tron(d / (sg / sqrt(n))),
        'sai_s': lam_tron(d / sg),                      # lỗi s-thay-se (chia cho độ lệch chuẩn, không chia sqrt n)
        'sai_var': lam_tron(d / (sg * sg / sqrt(n))),   # lấy phương sai thay độ lệch chuẩn
        'sai_n1': lam_tron(d / (sg / sqrt(n - 1))),     # dùng sqrt(n-1)
        'sai_dau': lam_tron(-d / (sg / sqrt(n))),       # đảo hiệu
    }
