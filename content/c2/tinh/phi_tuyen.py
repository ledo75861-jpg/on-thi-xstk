"""f(x) = 2x/a^2 trên [0; a], chi phí C = c0 + c1 X; E(C)."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    a, c0, c1 = bt['a'], bt['c0'], bt['c1']
    E = 2 * a / 3
    return {'dung': so(c0 + c1 * E), 'sai_giua': so(c0 + c1 * a / 2), 'sai_quen_c0': so(c1 * E),
            'sai_e2': so(c0 + c1 * a * a / 2), 'sai_gop': so((c0 + c1) * E)}
