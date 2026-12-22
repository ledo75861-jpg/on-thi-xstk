"""f(x) = k x (a - x) trên [0; a]; tìm k = 6 / a^3."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    a = bt['a']
    return {'dung': so(6 / a ** 3), 'sai_dinh': so(4 / a ** 2), 'sai_bac2': so(2 / a ** 3),
            'sai_nguyen_ham': so(3 / (2 * a ** 3)), 'sai_dao': so(a ** 3 / 6)}
