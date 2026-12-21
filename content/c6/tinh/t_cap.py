# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from statistics import mean, stdev, pstdev, variance
from bang import lam_tron


def tinh(bt):
    a = [float(v) for v in str(bt['truoc']).split(';')]
    b = [float(v) for v in str(bt['sau']).split(';')]
    n = len(a)
    d = [x - y for x, y in zip(a, b)]
    m, sd = mean(d), stdev(d)
    return {
        'n': n,
        'bac': n - 1,
        'xd': lam_tron(m),
        'sd': lam_tron(sd),
        'xd6': lam_tron(m, 6),
        'sd6': lam_tron(sd, 6),
        'tqs': lam_tron(m / (sd / sqrt(n))),
        'sai_dl': lam_tron(m / sqrt(variance(a) / n + variance(b) / n)),  # coi là độc lập
        'sai_s': lam_tron(m / sd),
        'sai_hc': lam_tron(m / (pstdev(d) / sqrt(n))),                     # s_D chia n
        'sai_dau': lam_tron(-m / (sd / sqrt(n))),
    }
