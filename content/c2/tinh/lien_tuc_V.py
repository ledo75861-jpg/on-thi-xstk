"""f(x) = 2x/a^2 trên [0; a]; E(X) = 2a/3, E(X^2) = a^2/2, V(X)."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    a = bt['a']
    E, E2 = 2 * a / 3, a * a / 2
    return {'E': so(E), 'dung': so(E2 - E * E), 'sai_e2': so(E2), 'sai_tru_e': so(E2 - E),
            'sai_deu': so(a * a / 12), 'sai_sd': so((E2 - E * E) ** 0.5)}
