# Cỡ mẫu tăng k lần: độ dài khoảng giảm sqrt(k) lần (sigma, độ tin cậy giữ nguyên).
from math import sqrt
from bang import lam_tron


def tinh(bt):
    L, k = bt['L'], bt['k']
    r = sqrt(k)
    return {
        'r': lam_tron(r),
        'L_moi': lam_tron(L / r),
        'sai_k': lam_tron(L / k),                              # quên căn
        'sai_nhan': lam_tron(L * r),                           # nhầm chiều
        'sai_kdoi': lam_tron(L / (k - 1)),                     # nhầm k thành k - 1
    }
