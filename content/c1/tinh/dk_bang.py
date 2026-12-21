"""Bảng 2x2 [[a, b], [c, d]]: hàng A / không A, cột B / không B. P(A|B) = a/(a+c)."""
from bang import lam_tron


def tinh(bt):
    a, b, c, d = bt['a'], bt['b'], bt['c'], bt['d']
    N = a + b + c + d
    return {
        'N': N,
        'dung': lam_tron(a / (a + c)),
        'sai_dao': lam_tron(a / (a + b)),             # P(B|A)
        'sai_giao': lam_tron(a / N),                  # P(AB), chưa chia P(B)
        'sai_pa': lam_tron((a + b) / N),              # P(A), bỏ điều kiện
        'sai_bu': lam_tron(b / (b + d)),              # P(A| không B)
    }
