"""R = cov / (sigma_X sigma_Y)."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    c, vx, vy = bt['c'], bt['vx'], bt['vy']
    return {'dung': so(c / (vx * vy) ** 0.5), 'sai_ps': so(c / (vx * vy)), 'sai_tong': so(c / (vx ** 0.5 + vy ** 0.5)),
            'sai_mot': so(c / vx), 'sai_nhan': so(c * (vx * vy) ** 0.5)}
