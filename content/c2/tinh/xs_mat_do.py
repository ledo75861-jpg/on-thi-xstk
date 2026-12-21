"""f(x) = 2x/a^2 trên [0; a]; P(b < X < c)."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    a, b, c = bt['a'], bt['b'], bt['c']
    F = lambda x: (x / a) ** 2
    return {'dung': so(F(c) - F(b)), 'sai_deu': so((c - b) / a), 'sai_fc': so(F(c)),
            'sai_binh_hieu': so(((c - b) / a) ** 2), 'sai_thay_f': so(2 * c / a ** 2 - 2 * b / a ** 2)}
