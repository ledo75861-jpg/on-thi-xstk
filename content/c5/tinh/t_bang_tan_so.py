# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, t, lam_tron


def tinh(bt):
    mu0 = bt['mu0']
    xs = [bt['x1'], bt['x2'], bt['x3'], bt['x4']]
    ns = [bt['n1'], bt['n2'], bt['n3'], bt['n4']]
    n = sum(ns)
    xb = sum(x * k for x, k in zip(xs, ns)) / n
    sxx = sum(k * (x - xb) ** 2 for x, k in zip(xs, ns))
    s = sqrt(sxx / (n - 1))
    d = xb - mu0
    xb_quen = sum(xs) / len(xs)                  # quên nhân tần số n_i
    return {
        'n': n,
        'xb': lam_tron(xb),
        's': lam_tron(s),
        'tqs': lam_tron(d / (s / sqrt(n))),
        'sai_tan_so': lam_tron((xb_quen - mu0) / (s / sqrt(n))),
        'sai_hc': lam_tron(d / (sqrt(sxx / n) / sqrt(n))),
        'sai_s': lam_tron(d / s),
        'sai_dau': lam_tron(-d / (s / sqrt(n))),
    }
