"""Lấy k linh kiện từ a lỗi, b tốt; P(ít nhất j linh kiện lỗi)."""
from math import comb
from bang import lam_tron


def tinh(bt):
    a, b, k, j = bt['a'], bt['b'], bt['k'], bt['j']
    N = a + b
    tong = comb(N, k)
    dung = sum(comb(a, i) * comb(b, k - i) for i in range(j, min(a, k) + 1)) / tong
    return {
        'N': N,
        'dung': lam_tron(dung),
        'sai_dung_j': lam_tron(comb(a, j) * comb(b, k - j) / tong),                     # đọc "ít nhất" thành "đúng"
        'sai_dem_trung': lam_tron(comb(a, j) * comb(N - j, k - j) / tong),              # chọn trước j lỗi rồi chọn nốt bất kỳ
        'sai_hoan': lam_tron(sum(comb(k, i) * (a / N) ** i * (b / N) ** (k - i) for i in range(j, k + 1))),
        'sai_bu': lam_tron(1 - dung),
    }
