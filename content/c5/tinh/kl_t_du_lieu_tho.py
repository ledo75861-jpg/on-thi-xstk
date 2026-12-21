# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, t, lam_tron


def tinh(bt):
    xs = [float(v) for v in str(bt['du_lieu']).split(';')]
    n = len(xs)
    xb = sum(xs) / n
    s = sqrt(sum((x - xb) ** 2 for x in xs) / (n - 1))
    d = xb - bt['mu0']
    return {
        'n': n,
        'bac': n - 1,
        'xb': lam_tron(xb),
        's': lam_tron(s),
        'tqs': lam_tron(d / (s / sqrt(n))),
        'tc': t(0.05, n - 1),
        't_s': lam_tron(d / s),                   # lỗi s-thay-se
        't_dau': lam_tron(-d / (s / sqrt(n))),    # lỗi sai-chieu-h1
    }
