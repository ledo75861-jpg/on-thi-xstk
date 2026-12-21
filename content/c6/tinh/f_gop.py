# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from bang import lam_tron


def tinh(bt):
    return {'fg': lam_tron((bt['m1'] + bt['m2']) / (bt['n1'] + bt['n2']))}
