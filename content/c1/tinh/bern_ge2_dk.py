"""P(X >= 2 | X >= 1) với X nhị thức (n, p)."""
from math import comb
from bang import lam_tron


def tinh(bt):
    n, p = bt['n'], bt['p']
    q = 1 - p
    c = 1 - q ** n
    hai = 1 - q ** n - n * p * q ** (n - 1)
    return {
        'hai': lam_tron(hai),
        'c': lam_tron(c),
        'hai_6': round(hai, 6),  # đủ chữ số để bấm máy lại ra đúng 'dung'
        'c_6': round(c, 6),
        'dung': lam_tron(hai / c),
        'sai_khong_dk': lam_tron(hai),                                      # bỏ điều kiện
        'sai_dung_hai': lam_tron(comb(n, 2) * p ** 2 * q ** (n - 2) / c),   # đọc "ít nhất 2" thành "đúng 2"
        'sai_mot_chac': lam_tron(1 - q ** (n - 1)),                         # coi một cái cụ thể đã lỗi
        'sai_nhan': lam_tron(hai * c),                                      # nhân thay vì chia
    }
