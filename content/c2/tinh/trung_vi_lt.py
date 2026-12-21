"""F(x) = (x/a)^m trên [0; a]; trung vị giải F(x) = 0.5."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    a, m = bt['a'], bt['m']
    return {'dung': so(a * 0.5 ** (1 / m)), 'sai_nua': so(a / 2), 'sai_F': so(0.5 ** m),
            'sai_kv': so(a * m / (m + 1)), 'sai_nguoc': so(a * 0.5 ** m)}
