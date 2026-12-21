"""F(x) = x^2/a^2 trên [0; a]; P(b < X < c)."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    a, b, c = bt['a'], bt['b'], bt['c']
    return {'dung': so((c * c - b * b) / (a * a))}
