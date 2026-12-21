"""f(x) = (x + c)/d với x thuộc {1, 2, 3}; tìm c từ tổng xác suất bằng 1."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    d = bt['d']
    return {'dung': so((d - 6) / 3), 'sai_mot_c': so(d - 6), 'sai_quen_c': so(6 / d),
            'sai_tong_x': so((d - 3) / 3), 'sai_dau': so((6 - d) / 3)}
