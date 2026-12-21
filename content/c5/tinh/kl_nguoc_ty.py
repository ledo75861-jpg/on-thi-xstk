# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, t, lam_tron


def tinh(bt):
    n, x, p0 = bt['n'], bt['x'], bt['p0']
    f = x / n
    zq = (f - p0) / sqrt(p0 * (1 - p0) / n)
    return {
        'f': lam_tron(f),
        'zqs': lam_tron(zq),
        'zabs': lam_tron(abs(zq)),   # lỗi sai-chieu-h1: lấy |z| cho kiểm định một phía
        'z1': z(0.05),
    }
