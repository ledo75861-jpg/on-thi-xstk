"""Chọn máy I (xác suất h) hoặc máy II, làm n sản phẩm; P(đúng k lỗi)."""
from math import comb
from bang import lam_tron


def tinh(bt):
    h, p1, p2, n, k = bt['h'], bt['p1'], bt['p2'], bt['n'], bt['k']

    def b(p, c=comb(n, k)):
        return c * p ** k * (1 - p) ** (n - k)

    pbar = h * p1 + (1 - h) * p2
    return {
        'm1': lam_tron(b(p1)),
        'm2': lam_tron(b(p2)),
        'dung': lam_tron(h * b(p1) + (1 - h) * b(p2)),
        'sai_gop_p': lam_tron(b(pbar)),                                      # lấy tỷ lệ trung bình rồi mới Bernoulli
        'sai_mot_may': lam_tron(b(p1)),                                      # chỉ tính máy I
        'sai_bo_trong_so': lam_tron((b(p1) + b(p2)) / 2),
        'sai_quen_to_hop': lam_tron(h * b(p1, 1) + (1 - h) * b(p2, 1)),
    }
