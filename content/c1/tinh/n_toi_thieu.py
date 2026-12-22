"""n nhỏ nhất để P(ít nhất một lỗi) >= m."""
from math import ceil, log


def tinh(bt):
    p, m = bt['p'], bt['m']
    n = ceil(log(1 - m) / log(1 - p))
    return {
        'dung': n,
        'sai_duoi': n - 1,               # làm tròn xuống
        'sai_tren': n + 1,               # cộng dư một
        'sai_tuyen_tinh': ceil(m / p),   # coi xác suất tăng đều theo n
        'sai_ky_vong': ceil(1 / p),      # số lần để kỳ vọng được một lỗi
    }
