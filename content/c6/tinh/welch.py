# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import lam_tron


def tinh(bt):
    n1, n2, s1, s2 = (bt[k] for k in ('n1', 'n2', 's1', 's2'))
    assert not 0.5 <= s1 / s2 <= 2
    a, b = s1 ** 2 / n1, s2 ** 2 / n2
    v = (a + b) ** 2 / (a * a / (n1 - 1) + b * b / (n2 - 1))
    assert 0.02 < v % 1 < 0.45   # làm tròn thường và lấy phần nguyên cho cùng kết quả
    return {'nu': int(round(v))}
