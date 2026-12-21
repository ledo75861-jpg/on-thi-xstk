"""f(x) = 1/a trên [0; a], Y = X^2; F_Y(y0) = P(X <= sqrt(y0))."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    a, y0 = bt['a'], bt['y0']
    r = y0 ** 0.5
    return {'dung': so(r / a), 'sai_thay_y': so(min(y0 / a, 1)), 'sai_binh': so((r / a) ** 2),
            'sai_mat_do': so(1 / (2 * a * r)), 'sai_bu': so(1 - r / a)}
