"""P_n(k) = C(n,k) p^k q^(n-k)."""
from math import comb
from bang import lam_tron


def tinh(bt):
    n, p, k = bt['n'], bt['p'], bt['k']
    q = 1 - p
    return {
        'dung': lam_tron(comb(n, k) * p ** k * q ** (n - k)),
        'sai_thieu_c': lam_tron(p ** k * q ** (n - k)),        # quên C(n,k)
        'sai_doi': lam_tron(comb(n, k) * q ** k * p ** (n - k)),  # đổi vai p và q
        'sai_qn': lam_tron(comb(n, k) * p ** k * q ** n),      # q^n thay q^(n-k)
        'sai_pp': lam_tron(comb(n, k) * p ** n),               # dùng p cho cả lần thất bại
    }
