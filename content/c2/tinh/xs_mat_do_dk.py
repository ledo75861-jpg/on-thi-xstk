"""f(x) = 2x/a^2 trên [0; a]; P(X > c | X > b), b < c."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    a, b, c = bt['a'], bt['b'], bt['c']
    S = lambda x: 1 - (x / a) ** 2
    return {'dung': so(S(c) / S(b)), 'sai_khong_dk': so(S(c)), 'sai_bu': so(1 - S(c) / S(b)),
            'sai_deu': so((a - c) / (a - b)), 'sai_nhan': so(S(c) * S(b))}
