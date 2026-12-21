# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, lam_tron


def tinh(bt):
    """ca = ro: hai phía, |z| từ 3 trở lên; ca = nguoc: H1 phía phải mà mẫu lệch phía trái."""
    n1, n2, x1, x2, s1, s2 = (bt[k] for k in ('n1', 'n2', 'xb1', 'xb2', 's1', 's2'))
    zqs = (x1 - x2) / sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)
    z1, z2 = z(0.05), z(0.025)
    assert zqs < 0
    assert abs(zqs) >= 3 if bt['ca'] == 'ro' else abs(zqs) > z1
    return {'zqs': lam_tron(zqs), 'zabs': lam_tron(abs(zqs)), 'z1': z1, 'z2': z2}
