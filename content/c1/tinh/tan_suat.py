"""Tần suất f = k/n."""
from bang import lam_tron


def tinh(bt):
    return {'f': lam_tron(bt['k'] / bt['n'])}
