"""Phương sai của X rời rạc nhận x1..x3."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    x = [bt['x1'], bt['x2'], bt['x3']]
    p = [bt['p1'], bt['p2'], bt['p3']]
    E = sum(a * b for a, b in zip(x, p))
    E2 = sum(a * a * b for a, b in zip(x, p))
    V = E2 - E * E
    return {'dung': so(V), 'sai_e2': so(E2), 'sai_tru_e': so(E2 - E),
            'sai_sd': so(V ** 0.5), 'sai_khong_p': so(sum((a - E) ** 2 for a in x) / 3)}
