# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from statistics import mean, stdev
from bang import t, lam_tron


def tinh(bt):
    a = [float(v) for v in str(bt['truoc']).split(';')]
    b = [float(v) for v in str(bt['sau']).split(';')]
    d = [x - y for x, y in zip(a, b)]
    n = len(d)
    tqs = mean(d) / (stdev(d) / sqrt(n))
    tc = t(0.05, n - 1)
    assert 0.2 < tqs < 0.8
    return {'n': n, 'bac': n - 1, 'xd': lam_tron(mean(d)), 'sd': lam_tron(stdev(d)), 'xd6': lam_tron(mean(d), 6), 'sd6': lam_tron(stdev(d), 6), 'tqs': lam_tron(tqs), 'tc': tc}
