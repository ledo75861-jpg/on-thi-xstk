# Miền bác bỏ phía trái của kiểm định T gộp phương sai; các ngưỡng tính sai.
from bang import z, t


def tinh(bt):
    n1, n2, a = (bt[k] for k in ('n1', 'n2', 'alpha'))
    bac = n1 + n2 - 2
    r = {'bac': bac, 'tc': t(a, bac), 'tc_a2': t(round(a / 2, 4), bac), 'zc': z(a), 'tc_min': t(a, min(n1, n2) - 1)}
    assert len({r['tc'], r['tc_a2'], r['zc'], r['tc_min']}) == 4
    return r
