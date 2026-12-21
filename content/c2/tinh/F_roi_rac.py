"""Bảng X = 1..4; F(x0) với x0 nằm giữa hai giá trị."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    p = [bt['p1'], bt['p2'], bt['p3'], bt['p4']]
    k = int(bt['x0'])                      # số giá trị <= x0
    return {'dung': so(sum(p[:k])), 'sai_diem': so(p[k - 1]), 'sai_them': so(sum(p[:k + 1])),
            'sai_bu': so(1 - sum(p[:k])), 'sai_bo': so(sum(p[:k - 1]))}
