# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from decimal import Decimal, ROUND_HALF_UP
from bang import z, t, phi, lam_tron


def lam2(x):
    """Làm tròn 2 chữ số thập phân theo quy tắc thông thường (như tra bảng chuẩn)."""
    return float(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))


def tinh(bt):
    nX, xX = bt['nX'], bt['xX']
    nY, xY, xbY, sY = bt['nY'], bt['xY'], bt['xbY'], bt['sY']
    nZ, xZ = bt['nZ'], bt['xZ']
    mu0, c = bt['mu0'], bt['conf']
    a = round(1 - c, 4)
    za2, za = z(round(a / 2, 4)), z(a)
    se = sY / sqrt(nY)
    return {
        'fX': lam_tron(xX / nX),
        'fY': lam_tron(xY / nY),
        'fZ': lam_tron(xZ / nZ),
        'se': lam_tron(se),
        'za2': za2,
        'za': za,
        'ht': lam_tron(xbY + za2 * se),             # cận trên hai phía
        'ht_sai_tam': lam_tron(mu0 + za2 * se),     # tâm ở mu0
        'ht_sai_can': lam_tron(xbY + za2 * sY / nY),  # quên căn: chia s cho n
        'ht_sai_s': lam_tron(xbY + za2 * sY),       # dùng s thay s/sqrt n
        'mt': lam_tron(xbY + za * se),              # cận trên một phía
        'mt_sai_can': lam_tron(xbY + za * sY / nY),  # quên căn: chia s cho n
        'mt_sai_duoi': lam_tron(xbY - za * se),     # cận dưới
        'mt_sai_s': lam_tron(xbY + za * sY),
        'mt_sai_tam': lam_tron(mu0 + za * se),
    }
