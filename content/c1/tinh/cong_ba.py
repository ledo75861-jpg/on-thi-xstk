"""Công thức cộng ba biến cố từ số đếm trong N phần tử."""
from bang import lam_tron


def tinh(bt):
    N = bt['N']
    t = bt['a'] + bt['b'] + bt['c'] - bt['ab'] - bt['ac'] - bt['bc'] + bt['abc']
    return {'dem': t, 'dung': lam_tron(t / N)}
