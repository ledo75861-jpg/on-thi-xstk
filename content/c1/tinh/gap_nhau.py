"""Hai người đến ngẫu nhiên trong L phút, chờ d phút; P(gặp nhau) = 1 - ((L - d)/L)^2."""
from bang import lam_tron


def tinh(bt):
    L, d = bt['L'], bt['d']
    r = (L - d) / L
    return {
        'dung': lam_tron(1 - r * r),
        'sai_bu': lam_tron(r * r),                  # xác suất không gặp
        'sai_dai': lam_tron(d / L),                 # tỷ số độ dài
        'sai_hai_dai': lam_tron(2 * d / L),         # tỷ số độ dài, tính hai chiều
        'sai_mot_chieu': lam_tron((1 - r * r) / 2),  # chỉ tính một thứ tự đến
    }
