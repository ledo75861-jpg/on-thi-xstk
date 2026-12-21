# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import lam_tron


def tinh(bt):
    se = sqrt(bt['s1'] ** 2 / bt['n1'] + bt['s2'] ** 2 / bt['n2'])
    return {'zqs': lam_tron((bt['xb1'] - bt['xb2']) / se)}
