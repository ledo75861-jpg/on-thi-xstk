"""Kiểm lần lượt không hoàn lại, a lỗi, b tốt; P(linh kiện lỗi đầu tiên ở lần thứ 3)."""
from bang import lam_tron


def tinh(bt):
    a, b = bt['a'], bt['b']
    N = a + b
    dung = b / N * (b - 1) / (N - 1) * a / (N - 2)
    return {
        'N': N,
        'dung': lam_tron(dung),
        'sai_hoan': lam_tron((b / N) ** 2 * a / N),                # coi như có hoàn lại
        'sai_quen_tong': lam_tron(b / N * (b - 1) / N * a / N),    # mẫu số không giảm
        'sai_chi_cuoi': lam_tron(a / (N - 2)),                     # mới lấy xác suất lần thứ ba
        'sai_vi_tri': lam_tron(3 * dung),                          # một lỗi ở vị trí bất kỳ
    }
