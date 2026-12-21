# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, t, lam_tron


def tinh(bt):
    n, xb, mu0, sh = bt['n'], bt['xb'], bt['mu0'], bt['sh']
    d = xb - mu0
    s = sh * sqrt(n / (n - 1))                   # s² = n/(n−1) · ŝ²
    return {
        'bac': n - 1,
        's2': lam_tron(sh * sh * n / (n - 1)),
        's': lam_tron(s),
        'se': lam_tron(s / sqrt(n)),
        'tqs': lam_tron(d / (s / sqrt(n))),
        'sai_sh': lam_tron(d / (sh / sqrt(n))),                          # đưa ŝ thẳng vào công thức
        'sai_nguoc': lam_tron(d / (sh * sqrt((n - 1) / n) / sqrt(n))),   # nhân (n−1)/n thay vì n/(n−1)
        'sai_s': lam_tron(d / s),                                        # lỗi s-thay-se
        'sai_dau': lam_tron(-d / (s / sqrt(n))),                         # lỗi sai-chieu-h1
    }
