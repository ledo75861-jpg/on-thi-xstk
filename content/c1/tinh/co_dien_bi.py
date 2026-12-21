"""Xác suất cổ điển: lấy k bi từ hộp a bi loại 1 và b bi loại 2, tính P(đúng j bi loại 1)."""
from math import comb
from bang import lam_tron


def tinh(bt):
    a, b, k, j = bt['a'], bt['b'], bt['k'], bt['j']
    N = a + b
    tong = comb(N, k)
    return {
        'N': N,
        'dung': lam_tron(comb(a, j) * comb(b, k - j) / tong),
        'sai_bo_nhom': lam_tron(comb(a, j) / tong),                                    # quên chọn phần còn lại
        'sai_bernoulli': lam_tron(comb(k, j) * (a / N) ** j * (b / N) ** (k - j)),      # coi như có hoàn lại
        'sai_cong': lam_tron((comb(a, j) + comb(b, k - j)) / tong),                     # cộng thay nhân
        'sai_it_nhat': lam_tron(sum(comb(a, i) * comb(b, k - i) for i in range(j, min(a, k) + 1)) / tong),  # đọc "đúng" thành "ít nhất"
    }
