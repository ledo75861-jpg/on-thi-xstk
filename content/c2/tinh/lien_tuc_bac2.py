"""f(x) = 6x(a - x)/a^3 trên [0; a]; E(X) = a/2, E(X^2) = 3a^2/10, V(X) = a^2/20."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    a = bt['a']
    E, E2 = a / 2, 3 * a * a / 10
    V = E2 - E * E
    return {'E': so(E), 'dung': so(V), 'sai_e2': so(E2), 'sai_tru_e': so(E2 - E),
            'sai_deu': so(a * a / 12), 'sai_sd': so(V ** 0.5)}
