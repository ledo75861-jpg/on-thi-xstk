"""Số lần thành công có khả năng nhất k0: np - q <= k0 <= np - q + 1 (np - q không nguyên)."""
from math import floor, ceil


def tinh(bt):
    n, p = bt['n'], bt['p']
    q = 1 - p
    x = n * p - q
    assert abs(x - round(x)) > 1e-9, 'np - q nguyên: có hai giá trị'
    return {
        'x': round(x, 4),
        'k0': ceil(x),
        'sai_nguyen_duoi': floor(x),                    # lấy phần nguyên của np - q
        'sai_lam_tron_len': ceil(x) + 1,                # lấy cận trên np - q + 1 làm tròn lên
        'sai_nq': floor(n * q),                         # đổi vai p và q
        'sai_nua': n // 2,                              # chọn giữa dãy
    }
