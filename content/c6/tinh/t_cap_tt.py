# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import lam_tron


def tinh(bt):
    n, xd, sd = bt['n'], bt['xd'], bt['sd']
    return {
        'tqs': lam_tron(xd / (sd / sqrt(n))),
        'sai_s': lam_tron(xd / sd),
        'sai_var': lam_tron(xd / (sd * sd / sqrt(n))),
        'sai_n1': lam_tron(xd / (sd / sqrt(n - 1))),
    }
