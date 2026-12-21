# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, t, lam_tron


def tinh(bt):
    n, xb, mu0, sg = bt['n'], bt['xb'], bt['mu0'], bt['sigma']
    return {
        'zqs': lam_tron((xb - mu0) / (sg / sqrt(n))),
        'z1': z(0.05),
    }
