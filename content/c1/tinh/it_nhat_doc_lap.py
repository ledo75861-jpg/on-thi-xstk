"""Hai máy độc lập cho sản phẩm tốt với xác suất p1, p2; P(ít nhất một sản phẩm tốt)."""
from bang import lam_tron


def tinh(bt):
    p1, p2 = bt['p1'], bt['p2']
    return {
        'dung': lam_tron(1 - (1 - p1) * (1 - p2)),
        'sai_ca_hai': lam_tron(p1 * p2),
        'sai_cong': lam_tron(p1 + p2),
        'sai_khong_co': lam_tron((1 - p1) * (1 - p2)),
        'sai_dung_mot': lam_tron(p1 * (1 - p2) + (1 - p1) * p2),
    }
