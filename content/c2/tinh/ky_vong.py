"""Kỳ vọng của X rời rạc nhận x1..x4."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    x = [bt['x1'], bt['x2'], bt['x3'], bt['x4']]
    p = [bt['p1'], bt['p2'], bt['p3'], bt['p4']]
    E = sum(a * b for a, b in zip(x, p))
    return {'dung': so(E), 'sai_tb': so(sum(x) / 4), 'sai_mot': so(x[p.index(max(p))]),
            'sai_e2': so(sum(a * a * b for a, b in zip(x, p))), 'sai_chia': so(E / 4)}
