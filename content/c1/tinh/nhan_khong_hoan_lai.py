"""Rút 2 bi không hoàn lại từ hộp a bi đỏ, b bi khác; P(cả hai đỏ)."""
from bang import lam_tron


def tinh(bt):
    a, b = bt['a'], bt['b']
    N = a + b
    return {
        'N': N,
        'dung': lam_tron(a / N * (a - 1) / (N - 1)),
        'sai_hoan': lam_tron((a / N) ** 2),                    # coi như có hoàn lại
        'sai_quen_tong': lam_tron(a / N * (a - 1) / N),        # lần hai vẫn chia N
        'sai_chi_dk': lam_tron((a - 1) / (N - 1)),             # mới lấy xác suất lần hai
        'sai_khac_mau': lam_tron(2 * a * b / (N * (N - 1))),   # đó là xác suất hai bi khác màu
    }
