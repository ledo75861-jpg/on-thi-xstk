# Đặc trưng mẫu từ dữ liệu thô.
from math import sqrt
from bang import lam_tron


def tinh(bt):
    xs = bt['xs']
    n = len(xs)
    xb = sum(xs) / n
    sxx = sum((x - xb) ** 2 for x in xs)
    s2 = sxx / (n - 1)
    return {
        'n': n,
        'xb': lam_tron(xb),
        'sxx': lam_tron(sxx),
        's2': lam_tron(s2),
        's': lam_tron(sqrt(s2)),
        'sh': lam_tron(sqrt(sxx / n)),          # lỗi sai-bac-tu-do: chia n thay vì n - 1
        'sai_se': lam_tron(sqrt(s2) / sqrt(n)),  # nhầm sai số chuẩn s/√n với s
    }
