"""Tung hai xúc xắc, xác suất tổng bằng s."""
from bang import lam_tron


def tinh(bt):
    s = bt['s']
    m = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s)
    kt = sum(1 for a in range(1, 7) for b in range(a, 7) if a + b == s)
    return {
        'm': m,
        'dung': lam_tron(m / 36),
        'sai_11': lam_tron(1 / 11),                  # coi 11 tổng đồng khả năng
        'sai_21': lam_tron(kt / 21),                 # đếm cặp không phân biệt thứ tự, mẫu 21
        'sai_thieu': lam_tron((m - 1) / 36),         # đếm thiếu một cặp
        'sai_gap_doi': lam_tron(2 * m / 36),         # đếm hoán vị hai lần
    }
