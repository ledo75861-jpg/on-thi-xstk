"""Chọn một kho theo tỷ trọng, lấy hai món; P(kho k | cả hai lỗi)."""
from bang import lam_tron


def tinh(bt):
    p = [bt['p1'], bt['p2'], bt['p3']]
    f = [bt['f1'], bt['f2'], bt['f3']]
    k = bt['k'] - 1
    hai = sum(a * b * b for a, b in zip(p, f))
    mot = sum(a * b for a, b in zip(p, f))
    return {
        'hai': round(hai, 6),
        'dung': lam_tron(p[k] * f[k] ** 2 / hai),
        'sai_mot_mon': lam_tron(p[k] * f[k] / mot),               # chỉ dùng một món
        'sai_binh_phuong': lam_tron(p[k] * f[k] ** 2 / mot ** 2),  # mẫu số là P(F) bình phương
        'sai_bo_trong_so': lam_tron(f[k] ** 2 / sum(b * b for b in f)),
        'sai_pk': lam_tron(p[k]),                                  # bỏ qua thông tin
    }
