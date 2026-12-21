"""F(x) = 1 / (1 + e^(-(x - mu)/s)): xác suất có điều kiện, phân vị, đếm trong n quan sát độc lập."""
from math import exp, log, log10, comb
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    mu, s = bt['mu'], bt['s']
    F = lambda x: 1 / (1 + exp(-(x - mu) / s))
    out = {}
    if 'b' in bt:  # P(X > b | X > a)
        a, b = bt['a'], bt['b']
        d = (1 - F(b)) / (1 - F(a))
        out.update({'dung': so(d), 'sai_khong_dk': so(1 - F(b)), 'sai_bu': so(1 - d),
                    'sai_hieu': so(F(b) - F(a)), 'sai_F': so(F(a) / F(b))})
    elif 'q' in bt:  # phân vị: F(x) = q
        q = bt['q']
        L = log(q / (1 - q))
        out.update({'dung': so(mu + s * L), 'sai_dau': so(mu - s * L), 'sai_log10': so(mu + s * log10(q / (1 - q))),
                    'sai_lnq': so(mu + s * log(q)), 'sai_mu': so(s * L)})
    else:  # đúng 1 trong n giá trị độc lập nhỏ hơn a
        a, n = bt['a'], bt['n']
        p = F(a)
        out.update({'p': so(p), 'dung': so(comb(n, 1) * p * (1 - p) ** (n - 1)), 'sai_he_so': so(p * (1 - p) ** (n - 1)),
                    'sai_it_nhat': so(1 - (1 - p) ** n), 'sai_dao': so(n * (1 - p) * p ** (n - 1)), 'sai_np': so(n * p * (1 - p))})
    return out
