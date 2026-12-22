"""P(A | không B) khi biết P(A), P(B), P(A + B)."""
from bang import lam_tron


def tinh(bt):
    pa, pb, hop = bt['pa'], bt['pb'], bt['hop']
    pab = pa + pb - hop
    return {
        'pab': lam_tron(pab),
        'tu': lam_tron(pa - pab),
        'bu': lam_tron(1 - pb),
        'dung': lam_tron((pa - pab) / (1 - pb)),
    }
