"""P(A|B) = P(AB)/P(B)."""
from bang import lam_tron


def tinh(bt):
    return {'dung': lam_tron(bt['pab'] / bt['pb'])}
