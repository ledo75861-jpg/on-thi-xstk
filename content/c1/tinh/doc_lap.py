"""Kiểm tra độc lập: so P(AB) với P(A)P(B)."""
from bang import lam_tron


def tinh(bt):
    return {'tich': lam_tron(bt['pa'] * bt['pb'])}
