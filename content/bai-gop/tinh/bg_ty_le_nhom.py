# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from decimal import Decimal, ROUND_HALF_UP
from bang import z, t, phi, lam_tron


def lam2(x):
    """Làm tròn 2 chữ số thập phân theo quy tắc thông thường (như tra bảng chuẩn)."""
    return float(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))


def tinh(bt):
    nX, xX = bt['nX'], bt['xX']
    nY, xY = bt['nY'], bt['xY']
    nZ, xZ = bt['nZ'], bt['xZ']
    p0 = bt['p0']
    f = xY / nY
    se0 = sqrt(p0 * (1 - p0) / nY)
    zq = (f - p0) / se0
    a = lam2(abs(zq))
    return {
        'fX': lam_tron(xX / nX),
        'fY': lam_tron(f),
        'fZ': lam_tron(xZ / nZ),
        'np0': lam_tron(nY * p0),
        'n1p0': lam_tron(nY * (1 - p0)),
        'se0': lam_tron(se0),
        'zqs': lam_tron(zq),
        'sai_f': lam_tron((f - p0) / sqrt(f * (1 - f) / nY)),       # lỗi f-thay-p0
        'sai_dau': lam_tron(-zq),
        'sai_khong_can': lam_tron((f - p0) / sqrt(p0 * (1 - p0))),
        'z1': z(0.05),
        'z2': z(0.025),
        'p1': lam_tron(1 - phi(a)),
        'p2': lam_tron(2 * (1 - phi(a))),
    }
