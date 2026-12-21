# Trung bình mẫu từ bảng tần số.
from bang import lam_tron


def tinh(bt):
    xs, ns = bt['xs'], bt['ns']
    n = sum(ns)
    xb = sum(x * k for x, k in zip(xs, ns)) / n
    return {
        'n': n,
        'xb': lam_tron(xb),
    }
