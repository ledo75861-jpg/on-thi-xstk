"""X, Y độc lập: V(aX - bY + c) = a^2 V(X) + b^2 V(Y)."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    a, b, c, vx, vy = bt['a'], bt['b'], bt['c'], bt['vx'], bt['vy']
    V = a * a * vx + b * b * vy
    return {'dung': so(V), 'sai_tru': so(a * a * vx - b * b * vy), 'sai_he_so': so(a * vx + b * vy),
            'sai_cong_c': so(V + c), 'sai_sd': so((a * vx ** 0.5 + b * vy ** 0.5) ** 2)}
