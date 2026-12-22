"""Đúng một trong ba môn, từ số đếm trong N phần tử."""
from bang import lam_tron


def tinh(bt):
    N = bt['N']
    t = bt['a'] + bt['b'] + bt['c'] - 2 * (bt['ab'] + bt['ac'] + bt['bc']) + 3 * bt['abc']
    return {'dem': t, 'dung': lam_tron(t / N)}
