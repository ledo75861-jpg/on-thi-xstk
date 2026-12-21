# Dạng 2b: tổng thể chuẩn, chưa biết sigma: tra t với n - 1 bậc.
from bang import t


def tinh(bt):
    n = bt['n']
    return {
        'bac': n - 1,
        'tq': t(0.025, n - 1),
        'tq_n': t(0.025, n),
        'tq_a': t(0.05, n - 1),
    }
