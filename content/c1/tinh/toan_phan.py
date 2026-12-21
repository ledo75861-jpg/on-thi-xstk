"""Xác suất toàn phần với ba nhóm: p1..p3 (tỷ trọng), f1..f3 (tỷ lệ hỏng trong nhóm)."""
from bang import lam_tron


def tinh(bt):
    p = [bt['p1'], bt['p2'], bt['p3']]
    f = [bt['f1'], bt['f2'], bt['f3']]
    tp = sum(a * b for a, b in zip(p, f))
    return {
        'dung': lam_tron(tp),
        'sai_tb': lam_tron(sum(f) / 3),                 # trung bình cộng các tỷ lệ, bỏ trọng số
        'sai_tong': lam_tron(sum(f)),                   # cộng tỷ lệ, quên nhân trọng số
        'sai_mot': lam_tron(p[0] * f[0]),               # chỉ tính nhóm đầu
        'sai_chia3': lam_tron(tp / 3),                  # chia thêm cho 3
    }
