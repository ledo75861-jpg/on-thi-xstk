"""X, Y độc lập, cho độ lệch chuẩn: độ lệch chuẩn của aX - bY + c."""
from math import sqrt
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    a, b, c, sx, sy = (bt[k] for k in ('a', 'b', 'c', 'sx', 'sy'))
    V = (a * sx) ** 2 + (b * sy) ** 2
    assert a * sx > b * sy
    return {'dung': so(sqrt(V)), 'sai_cong': so(a * sx + b * sy), 'sai_he_so': so(sqrt(a * sx ** 2 + b * sy ** 2)),
            'sai_tru': so(sqrt((a * sx) ** 2 - (b * sy) ** 2)), 'sai_c': so(sqrt(V + c))}
