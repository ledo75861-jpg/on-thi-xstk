# Đã đo n0 quan sát (mẫu sơ bộ, s từ mẫu sơ bộ n0 >= 30); cần đo thêm bao nhiêu để độ chính xác không quá d.
from math import ceil
from bang import z, lam_tron


def tinh(bt):
    n0, s, d, c = bt['n0'], bt['s'], bt['d'], bt['conf']
    a = round(1 - c, 4)
    za2, za = z(round(a / 2, 4)), z(a)
    n = ceil((za2 * s / d) ** 2)
    assert n > n0
    return {
        'za2': za2, 'n': n, 'them': n - n0,
        'sai_za': ceil((za * s / d) ** 2) - n0,
        'sai_nua': ceil((za2 * s / (d / 2)) ** 2) - n0,
        'sai_tong': n + n0,
    }
