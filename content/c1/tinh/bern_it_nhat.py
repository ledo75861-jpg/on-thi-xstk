"""P(ít nhất một lần thành công) trong n phép thử Bernoulli."""
from bang import lam_tron


def tinh(bt):
    n, p = bt['n'], bt['p']
    q = 1 - p
    return {
        'dung': lam_tron(1 - q ** n),
        'sai_khong': lam_tron(q ** n),                 # xác suất không có lần nào
        'sai_pn': lam_tron(1 - p ** n),                # 1 - xác suất mọi lần thành công
        'sai_dung_mot': lam_tron(n * p * q ** (n - 1)),  # đúng một lần
        'sai_mot_lan': lam_tron(p),                    # chỉ xét một phép thử
    }
