"""Chọn hộp 1 với xác suất h (hộp 2 với 1 - h), rồi lấy 1 bi; hộp i có w_i bi trắng, b_i bi đen."""
from bang import lam_tron


def tinh(bt):
    h, w1, b1, w2, b2 = bt['h'], bt['w1'], bt['b1'], bt['w2'], bt['b2']
    t1, t2 = w1 / (w1 + b1), w2 / (w2 + b2)
    return {
        'dung': lam_tron(h * t1 + (1 - h) * t2),
        'sai_tb': lam_tron((t1 + t2) / 2),               # trung bình hai tỷ lệ, bỏ trọng số h
        'sai_gop': lam_tron((w1 + w2) / (w1 + b1 + w2 + b2)),  # gộp hai hộp thành một
        'sai_mot_hop': lam_tron(h * t1),                 # chỉ nhánh hộp 1
        'sai_dao': lam_tron((1 - h) * t1 + h * t2),      # đảo trọng số
    }
