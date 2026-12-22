"""P(X = k | X >= 1) với X nhị thức (n, p)."""
from math import comb
from bang import lam_tron


def tinh(bt):
    n, p, k = bt['n'], bt['p'], bt['k']
    q = 1 - p
    pk = comb(n, k) * p ** k * q ** (n - k)
    c = 1 - q ** n
    return {
        'pk': lam_tron(pk),
        'c': lam_tron(c),
        'dung': lam_tron(pk / c),
        'sai_khong_dk': lam_tron(pk),                                             # bỏ điều kiện
        'sai_nhan': lam_tron(pk * c),                                             # nhân thay vì chia
        'sai_mot_chac': lam_tron(comb(n - 1, k - 1) * p ** (k - 1) * q ** (n - k)),  # coi một cái chắc chắn lỗi
        'sai_hai': lam_tron(pk / (1 - q ** n - n * p * q ** (n - 1))),            # điều kiện "ít nhất 2"
    }
