# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import lam_tron


def tinh(bt):
    n, xd, sh = bt['n'], bt['xd'], bt['sh']
    sd = sh * sqrt(n / (n - 1))
    return {'bac': n - 1, 'sd': lam_tron(sd), 'sd6': lam_tron(sd, 6), 'tqs': lam_tron(xd / (sd / sqrt(n)))}
