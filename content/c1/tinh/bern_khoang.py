"""P(X >= 2) trong n phép thử Bernoulli."""
from math import comb
from bang import lam_tron


def tinh(bt):
    n, p = bt['n'], bt['p']
    q = 1 - p
    P0, P1 = q ** n, n * p * q ** (n - 1)
    P2 = comb(n, 2) * p ** 2 * q ** (n - 2)
    return {
        'dung': lam_tron(1 - P0 - P1),
        'sai_quen_p1': lam_tron(1 - P0),               # trừ P(0) nhưng quên P(1)
        'sai_quen_p0': lam_tron(1 - P1),               # trừ P(1) nhưng quên P(0)
        'sai_dung_hai': lam_tron(P2),                  # đúng 2 lần
        'sai_hon_hai': lam_tron(1 - P0 - P1 - P2),     # nhiều hơn 2 lần
    }
